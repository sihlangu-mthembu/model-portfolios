"""Download every price and rate series named in configs/prereg.yaml.

Writes to data/raw/ (git-ignored; raw market data is never committed):
  prices.csv     daily adjusted closes, one column per ticker
  rates.csv      month-end rates in percent a year (sa_10y, sa_3m_tbill, us_3m_tbill)
  manifest.json  sources used, coverage, every bad-print correction, file hashes

Data-cleaning rules (fixed before any download, 2026-12-03):
  * Bad print: a daily move beyond +-25% in anything but Bitcoin that is at least 80% reversed
    within 5 trading days. The prices in between are replaced by the last good close.
  * Unit break: a daily move by a factor near 100 or 1/100 (cents vs rand) that does not reverse.
    The earlier segment is rescaled to the later units.
  * Rates: sources are tried in the listed order; gaps in the first are filled from the next.
    A rate missing at the very end is carried forward for at most 3 months.
Every correction is listed in the manifest.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CFG = yaml.safe_load((ROOT / "configs" / "prereg.yaml").read_text())
# Round 1 starts in 2009; round 2 passes --start 2002-01-01 for the untouched 2005-2009 global history.
START = sys.argv[sys.argv.index("--start") + 1] if "--start" in sys.argv else str(CFG["periods"]["data_start"])
NEED_FROM, NEED_TO = pd.Period(START[:7], "M") - 1, pd.Period(CFG["periods"]["holdout"][1], "M")
if "--live" in sys.argv:            # live paper trading needs rates up to the current month
    NEED_TO = pd.Timestamp.now("UTC").to_period("M")


def tickers() -> list[str]:
    out = {CFG["fx"]["usdzar"]}
    for s in CFG["sleeves"].values():
        out.update(s.get("tickers", {}))
        for t, *_ in s.get("splice", []):
            out.add(t)
        if "ticker" in s:
            out.add(s["ticker"])
    for srcs in CFG["rates"].values():
        out.update(v for src in srcs for k, v in src.items() if k == "yahoo")
    return sorted(out)


def clean(close: pd.Series, name: str, log: list) -> pd.Series:
    s = close.dropna().astype(float)
    s = s[s > 0]
    if name == "BTC-USD" or len(s) < 10:
        return s
    v = s.values.copy()
    i = 1
    while i < len(v):
        ratio = v[i] / v[i - 1]
        if 70 < ratio < 140 or 1 / 140 < ratio < 1 / 70:
            # unit break unless it reverses within 5 days
            back = v[i:i + 6] / v[i - 1]
            if not np.any((back > 0.5) & (back < 2)):
                v[:i] = v[:i] * ratio
                log.append({"ticker": name, "date": str(s.index[i].date()), "fix": "unit break", "factor": round(float(ratio), 3)})
                i += 1
                continue
        if abs(ratio - 1) > 0.25:
            jump = v[i] - v[i - 1]
            for j in range(i + 1, min(i + 6, len(v))):
                if abs(v[j] - v[i - 1]) <= 0.2 * abs(jump):
                    log.append({"ticker": name, "date": str(s.index[i].date()), "fix": "bad print",
                                "days": j - i})
                    v[i:j] = v[i - 1]
                    break
        i += 1
    return pd.Series(v, index=s.index, name=name)


def yahoo(ts: list[str], log: list) -> pd.DataFrame:
    import yfinance as yf
    cols = {}
    for t in ts:
        for attempt in range(3):
            try:
                start = str(NEED_FROM.start_time.date()) if t == "^IRX" else START  # rates need the month before
                h = yf.download(t, start=start, progress=False, auto_adjust=True)
                c = h["Close"].squeeze() if len(h) else pd.Series(dtype=float)
                if isinstance(c, pd.DataFrame):
                    c = c.iloc[:, 0]
                break
            except Exception as e:  # noqa: BLE001
                print(f"{t}: retry after {e}", file=sys.stderr)
                time.sleep(5 * (attempt + 1))
                c = pd.Series(dtype=float)
        if c.empty:
            raise SystemExit(f"No data for {t}")
        c.index = pd.to_datetime(c.index).tz_localize(None).normalize()
        cols[t] = c if t == "^IRX" else clean(c, t, log)
    return pd.DataFrame(cols).sort_index()


def dbnomics(code: str) -> pd.Series:
    r = requests.get(f"https://api.db.nomics.world/v22/series/{code}",
                     params={"observations": 1, "format": "json"}, timeout=60)
    r.raise_for_status()
    doc = r.json()["series"]["docs"][0]
    s = pd.Series(pd.to_numeric(pd.Series(doc["value"]), errors="coerce").values,
                  index=pd.PeriodIndex(doc["period"], freq="M"))
    return s.dropna()


def fred(code: str) -> pd.Series:
    r = requests.get("https://fred.stlouisfed.org/graph/fredgraph.csv", params={"id": code}, timeout=60)
    r.raise_for_status()
    from io import StringIO
    df = pd.read_csv(StringIO(r.text))
    s = pd.to_numeric(df.iloc[:, 1], errors="coerce")
    s.index = pd.PeriodIndex(pd.to_datetime(df.iloc[:, 0]), freq="M")
    return s.dropna().groupby(level=0).last()


# The 10-year yield is only needed while SA bond returns are synthetic.
NEED_UNTIL = {"sa_10y": pd.Period(str(CFG["sleeves"]["sa_govt_bonds"]["synthetic_until"])[:7], "M")}


def rate(name: str, sources: list[dict], prices: pd.DataFrame, info: dict) -> pd.Series:
    months = pd.period_range(NEED_FROM, NEED_UNTIL.get(name, NEED_TO), freq="M")
    out = pd.Series(np.nan, index=months)
    used = []
    for src in sources:
        (kind, code), = src.items()
        try:
            if kind == "yahoo":
                s = prices[code].dropna()
                s = s.groupby(s.index.to_period("M")).last()
            elif kind == "dbnomics":
                s = dbnomics(code)
            else:
                s = fred(code)
        except Exception as e:  # noqa: BLE001
            used.append({"source": f"{kind}:{code}", "error": str(e)[:120]})
            continue
        fill = out.isna() & out.index.isin(s.index)
        if fill.any():
            out[fill] = s.reindex(out.index)[fill]
            used.append({"source": f"{kind}:{code}", "months_used": int(fill.sum()),
                         "first": str(s.index.min()), "last": str(s.index.max())})
        else:
            used.append({"source": f"{kind}:{code}", "months_used": 0,
                         "first": str(s.index.min()) if len(s) else None, "last": str(s.index.max()) if len(s) else None})
        if out.notna().all():
            break
    # carry forward at the end, at most 3 months
    last = out.last_valid_index()
    carried = 0
    if last is not None:
        for p in out.index[out.index > last]:
            if carried < 3:
                out[p] = out[last]
                carried += 1
    info[name] = {"sources": used, "carried_forward_months": carried,
                  "missing_months": [str(p) for p in out.index[out.isna()]]}
    return out


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    log: list = []
    prices = yahoo(tickers(), log)
    prices.index.name = "date"
    rates_info: dict = {}
    rates = pd.DataFrame({n: rate(n, srcs, prices, rates_info) for n, srcs in CFG["rates"].items()})
    rates = rates.reindex(pd.period_range(NEED_FROM, NEED_TO, freq="M"))
    rates.index = rates.index.astype(str)
    rates.index.name = "month"
    prices.drop(columns=["^IRX"], errors="ignore").to_csv(RAW / "prices.csv")
    rates.to_csv(RAW / "rates.csv")
    manifest = {
        "start": START,
        "downloaded_utc": pd.Timestamp.now("UTC").isoformat(),
        "coverage": {t: {"first": str(prices[t].first_valid_index().date()), "last": str(prices[t].last_valid_index().date())}
                     for t in prices.columns},
        "corrections": log,
        "rates": rates_info,
        "sha256": {f.name: sha(f) for f in (RAW / "prices.csv", RAW / "rates.csv")},
    }
    (RAW / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(json.dumps({k: manifest[k] for k in ("coverage", "rates")}, indent=1))
    print(f"{len(log)} corrections")
    bad = [n for n, i in rates_info.items() if i["missing_months"]]
    if bad:
        raise SystemExit(f"Rates with missing months: {bad}")


if __name__ == "__main__":
    main()
