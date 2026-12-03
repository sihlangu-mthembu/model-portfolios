"""Turn the raw daily prices and monthly rates into monthly sleeve panels.

For each currency (ZAR for the SA portfolios, USD for the global ones) and each sleeve:
  R[m]  return over month m (previous month-end close to this month-end close)
  F[m]  return on the first trading day of month m (previous month-end to first close)
  L[m]  month-end level (total-return index), NaN while the sleeve has no price
US-listed sleeves are converted to rand at the daily USD/ZAR close for the ZAR panel.
Series with no daily data (synthetic SA bonds, cash) get F = (1 + R) ** (1 / 21) - 1.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from .config import CFG

DAYS_A_MONTH = 21


@dataclass
class Panel:
    R: pd.DataFrame
    F: pd.DataFrame
    L: pd.DataFrame
    usdzar: pd.Series            # month-end rand per dollar

    @property
    def months(self) -> pd.PeriodIndex:
        return self.R.index


def _monthly(daily: pd.Series, months: pd.PeriodIndex) -> tuple[pd.Series, pd.Series, pd.Series]:
    """Month-end level, monthly return and first-day return from a daily price series."""
    d = daily.dropna()
    per = d.index.to_period("M")
    end = d.groupby(per).last().reindex(months)
    first = d.groupby(per).first().reindex(months)
    R = end / end.shift(1) - 1
    F = first / end.shift(1) - 1
    return end, R, F


def _spread(R: pd.Series) -> pd.Series:
    return (1 + R) ** (1 / DAYS_A_MONTH) - 1


def _spliced(prices: pd.DataFrame, legs: list) -> pd.Series:
    """Chain daily returns: each later leg takes over from its first day with a previous close."""
    ret = pd.Series(np.nan, index=prices.index)
    for ticker, start, _ in legs:
        r = prices[ticker].dropna().pct_change().dropna()
        if start is not None:
            r = r[r.index >= pd.Timestamp(start)]
        ret.loc[r.index] = r
    ret = ret.dropna()
    first_leg = prices[legs[0][0]].dropna()
    base = first_leg.iloc[0]
    out = base * (1 + ret).cumprod()
    out.loc[first_leg.index[0]] = base
    return out.sort_index()


def build(raw: Path, start: str | None = None, end: str | None = None) -> dict[str, Panel]:
    prices = pd.read_csv(raw / "prices.csv", index_col=0, parse_dates=True).sort_index()
    rates = pd.read_csv(raw / "rates.csv", index_col=0)
    rates.index = pd.PeriodIndex(rates.index, freq="M")
    months = pd.period_range((start or str(CFG["periods"]["data_start"]))[:7], end or CFG["periods"]["holdout"][1], freq="M")
    fx_daily = prices[CFG["fx"]["usdzar"]].dropna()
    usdzar = fx_daily.groupby(fx_daily.index.to_period("M")).last().reindex(months)

    out = {}
    for ccy in ("ZAR", "USD"):
        R, F, L = {}, {}, {}
        for name, s in CFG["sleeves"].items():
            venue = s["venue"]
            if ccy == "USD" and venue == "jse":
                continue
            if ccy == "ZAR" and venue == "btc":
                continue
            if "rate" in s:
                key = s["rate"]
                if (ccy == "ZAR") != key.startswith("sa_"):
                    continue
                y = rates[key].reindex(months) / 100
                r = y.shift(1) / 12
                f = _spread(r)
            elif "synthetic" in s:
                cut = pd.Period(str(s["synthetic_until"])[:7], "M")
                y = rates[s["synthetic"]["yield"]].reindex(months) / 100
                syn = y.shift(1) / 12 - s["synthetic"]["duration"] * (y - y.shift(1))
                _, r_etf, f_etf = _monthly(prices[s["ticker"]], months)
                synthetic = pd.Series(months <= cut, index=months)
                r = syn.where(synthetic, r_etf)
                f = _spread(syn).where(synthetic, f_etf)
            else:
                if "splice" in s:
                    daily, weights = {"_": _spliced(prices, s["splice"])}, {"_": 1.0}
                else:
                    weights = s["tickers"]
                    daily = {t: prices[t] for t in weights}
                r = f = 0.0
                ok = pd.Series(True, index=months)
                for t, w in weights.items():
                    p = daily[t].dropna()
                    if ccy == "ZAR" and venue == "us":
                        fx = fx_daily.reindex(p.index.union(fx_daily.index)).ffill().reindex(p.index)
                        p = (p * fx).dropna()
                    _, rt, ft = _monthly(p, months)
                    ok &= rt.notna() & ft.notna()
                    r = r + w * rt
                    f = f + w * ft
                r, f = r.where(ok), f.where(ok)
            R[name], F[name] = r, f.where(r.notna())
            has_price = r.notna() | r.shift(-1).notna()
            L[name] = (1 + r.fillna(0)).cumprod().where(has_price)
        out[ccy] = Panel(pd.DataFrame(R), pd.DataFrame(F), pd.DataFrame(L), usdzar)
    return out
