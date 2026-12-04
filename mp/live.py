"""Live paper trading: the six model portfolios and their shadow books.

Each run appends every new trading day since the last recorded one, like a real book:
  * a day's return is earned on the weights held at the previous close;
  * on the first trading day of a month, after that day's return, the book trades to the target its
    engine set at the previous month-end (same rule and costs as the backtests);
  * nothing already recorded is recomputed.
Books: "official" (the live engine, the benchmark per round 1) and one shadow book per round-2 strategy.
Research model portfolios, not financial advice. Paper trading only; no real money.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .config import CFG, CFG2, ROOT
from .engine import STRATEGIES, View, limits, portfolio
from .panel import build

LIVE = ROOT / "live"
RAW = ROOT / "data" / "raw"
INCEPTION = "2026-12-04"          # first trading day after go-live (3 December 2026)
START_VALUE = CFG["live"]["start_capital"]


def books() -> dict[str, dict]:
    """book id -> {portfolio, engine code, params, kind}."""
    live_cfg = json.loads((ROOT / "results" / "live_config.json").read_text())
    choice = json.loads((ROOT / "results" / "round2" / "choice.json").read_text())["choice"]
    out = {}
    for pn in CFG["portfolios"]:
        engines = live_cfg["engines"]
        assert engines == ["B"], "a blend of round-1 survivors is not implemented; round 1 had none"
        out[f"{pn}:official"] = {"portfolio": pn, "code": "B", "params": {}, "kind": "official"}
        for code, x in choice.items():
            out[f"{pn}:{code}"] = {"portfolio": pn, "code": code, "params": x["params"], "kind": "shadow"}
        out[f"{pn}:S8"] = {"portfolio": pn, "code": "S8", "params": {}, "kind": "ai"}
    return out


# ---------------------------------------------------------------- strategy 8 (docs/S8_AI_NEWS.md)

AI_GROUPS = {"sa_equity": ["sa_equity"], "global_equity": ["gl_equity"],
             "bonds": ["sa_govt_bonds", "sa_ilb", "ust_short", "ust_mid", "ust_long", "us_tips", "us_ig"],
             "gold": ["sa_gold", "gl_gold"]}
AI_TILT, AI_BAND, AI_MAX_AGE_DAYS = 0.05, 0.01, 4


def ai_target(p, score: dict | None) -> np.ndarray:
    w = p.strat.copy()
    if score is None:
        return w
    names = np.array(p.sleeves)
    in_group = np.zeros(len(w), bool)
    net = 0.0
    for g, members in AI_GROUPS.items():
        m = np.isin(names, members) & (p.strat > 0)
        if not m.any():
            continue
        delta = AI_TILT * max(-1.0, min(1.0, float(score[g])))
        w[m] += delta * p.strat[m] / p.strat[m].sum()
        in_group |= m
        net += delta
    rest = ~in_group & (p.strat > 0)
    if rest.any():
        w[rest] -= net * p.strat[rest] / p.strat[rest].sum()
    w = np.clip(w, 0, None)
    return limits(p, w / w.sum())


def ai_scores(out: Path) -> pd.DataFrame:
    f = out / "ai_news" / "scores.csv"
    if not f.exists():
        return pd.DataFrame(columns=["close_date"])
    s = pd.read_csv(f, parse_dates=["close_date"])
    return s.sort_values("close_date").drop_duplicates("close_date", keep="first")


def ai_score_for(scores: pd.DataFrame, t: pd.Timestamp) -> dict | None:
    """Latest score labelled before day t, if it is less than AI_MAX_AGE_DAYS old."""
    s = scores[scores.close_date < t]
    if s.empty or (t - s.close_date.iloc[-1]).days >= AI_MAX_AGE_DAYS:
        return None
    return s.iloc[-1].to_dict()


# ---------------------------------------------------------------- daily sleeve levels

def daily_levels(prices: pd.DataFrame, rates: pd.DataFrame, ccy: str, sleeves: list[str]) -> pd.DataFrame:
    """Daily total-return level of each sleeve in the portfolio's currency, on exchange days."""
    fx = prices[CFG["fx"]["usdzar"]].dropna()
    cols = {}
    for name in sleeves:
        s = CFG["sleeves"][name]
        if "rate" in s:
            continue
        if "splice" in s:
            weights = {s["splice"][-1][0]: 1.0}
        elif "synthetic" in s:
            weights = {s["ticker"]: 1.0}
        else:
            weights = s["tickers"]
        daily, lasts = 0.0, []
        for t, w in weights.items():
            px = prices[t].dropna()
            if ccy == "ZAR" and s["venue"] == "us":
                px = (px * fx.reindex(px.index.union(fx.index)).ffill().reindex(px.index)).dropna()
            lasts.append(px.index.max())
            daily = daily + w * px.pct_change().fillna(0)
        daily = daily.fillna(0) if isinstance(daily, pd.Series) else daily
        cols[name] = (1 + daily).cumprod()[:min(lasts)]
    lv = pd.DataFrame(cols)
    # a day counts only once every sleeve has a close for it (checked before any filling)
    complete = min(lv[c].last_valid_index() for c in lv.columns)
    # exchange days only (Bitcoin's weekend prices fold into Monday)
    non_btc = [c for c in lv.columns if c != "bitcoin"]
    days = lv[non_btc].dropna(how="all").index
    lv = lv.reindex(lv.index.union(days)).ffill().reindex(days)
    lv = lv[:complete]
    for name in sleeves:
        s = CFG["sleeves"][name]
        if "rate" in s:
            y = rates[s["rate"]].dropna()
            need = pd.Period(lv.index.max(), "M")
            y = y.reindex(pd.period_range(y.index.min(), max(need, y.index.max()), freq="M")).ffill() / 100
            ann = pd.Series([y[pd.Period(d, "M") - 1] for d in lv.index], index=lv.index)
            gap = pd.Series(lv.index, index=lv.index).diff().dt.days.fillna(0)
            lv[name] = (1 + ann * gap / 365).cumprod()
    return lv[sleeves]


# ---------------------------------------------------------------- the book

def run(raw: Path = RAW, out: Path = LIVE, today: str | None = None) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    prices = pd.read_csv(raw / "prices.csv", index_col=0, parse_dates=True).sort_index()
    rates = pd.read_csv(raw / "rates.csv", index_col=0)
    rates.index = pd.PeriodIndex(rates.index, freq="M")
    if today is None:
        # Only finished sessions: before 22:00 UTC today's JSE or US bar may still be intraday.
        now = pd.Timestamp.now("UTC")
        today = str((now if now.hour >= 22 else now - pd.Timedelta(days=1)).date())
    prices = prices[:today]
    state_path = out / "state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    ledger, trades = [], []
    panel_cache: dict = {}
    scores = ai_scores(out)

    def panel_for(ccy: str, month: pd.Period):
        if str(month) not in panel_cache:
            panel_cache[str(month)] = build(raw, str(CFG2["periods"]["data_start"])[:7], str(month))
        return panel_cache[str(month)][ccy]

    for bid, b in books().items():
        p = portfolio(b["portfolio"])
        lv = daily_levels(prices, rates, p.ccy, p.sleeves)
        days = lv.index[lv.index >= pd.Timestamp(INCEPTION)]
        st = state.get(bid)
        if b["kind"] == "ai" and st is None:
            usable = [t for t in days if ai_score_for(scores, t) is not None]
            days = days[days >= usable[0]] if usable else days[:0]
        if st is None:
            if not len(days):
                continue
            t0 = days[0]
            month = pd.Period(t0, "M") - 1
            pan = panel_for(p.ccy, month)
            v = View(pan, p)
            d = len(pan.months) - 1
            if b["kind"] == "ai":
                target = ai_target(p, ai_score_for(scores, t0))
            else:
                target, _ = STRATEGIES[b["code"]](v, d, p.strat, pan.months, **b["params"])
                target = limits(p, v.base(d) if target is None else target)
            value = START_VALUE[p.ccy] * (1 - float(target @ p.cost))
            trades += _trades(bid, t0, np.zeros_like(target), target, p, "inception")
            st = {"value": value, "weights": target.tolist(), "sleeves": p.sleeves, "last_date": str(t0.date())}
            ledger.append({"date": str(t0.date()), "book": bid, "value": value})
            days = days[1:]
        prev = pd.Timestamp(st["last_date"])
        h = np.array(st["weights"])
        value = st["value"]
        for t in days[days > prev]:
            decision = None
            if b["kind"] == "ai":
                pass
            elif t.to_period("M") != prev.to_period("M"):
                pan = panel_for(p.ccy, t.to_period("M") - 1)
                d = len(pan.months) - 1
                decision = STRATEGIES[b["code"]](View(pan, p), d, h, pan.months, **b["params"])
            r = (lv.loc[t] / lv.loc[prev]).to_numpy() - 1
            v1 = float(h @ (1 + r))
            h = h * (1 + r) / v1
            value *= v1
            if b["kind"] == "ai":
                tgt = ai_target(p, ai_score_for(scores, t))
                if np.abs(tgt - h).max() > AI_BAND:
                    decision = (tgt, True)
            if decision is not None and decision[1] and decision[0] is not None:
                target = limits(p, decision[0])
                value *= 1 - float(np.abs(target - h) @ p.cost)
                why = "AI news tilt" if b["kind"] == "ai" else f"month-end decision {t.to_period('M') - 1}"
                trades += _trades(bid, t, h, target, p, why)
                h = target
            ledger.append({"date": str(t.date()), "book": bid, "value": value})
            prev = t
        st = {"value": value, "weights": h.tolist(), "sleeves": p.sleeves, "last_date": str(prev.date())}
        state[bid] = st

    _append(out / "ledger.csv", ledger, ["date", "book", "value"])
    _append(out / "trades.csv", trades, ["date", "book", "sleeve", "from", "to", "reason"])
    state_path.write_text(json.dumps(state, indent=1))
    return {"days": len(ledger), "trades": len(trades)}


def _append(path: Path, rows: list[dict], cols: list[str]) -> None:
    if not rows:
        if not path.exists():
            pd.DataFrame(columns=cols).to_csv(path, index=False)
        return
    df = pd.DataFrame(rows, columns=cols)
    df.to_csv(path, mode="a", header=not path.exists(), index=False, float_format="%.6f")


def _trades(bid, t, old, new, p, reason):
    return [{"date": str(t.date()), "book": bid, "sleeve": s, "from": round(float(o), 6), "to": round(float(n), 6),
             "reason": reason} for s, o, n in zip(p.sleeves, old, new) if abs(n - o) > 1e-6]


# ---------------------------------------------------------------- public page

NAMES = {"sa_cons": "SA Conservative", "sa_bal": "SA Balanced", "sa_growth": "SA Growth",
         "gl_cons": "Global Conservative", "gl_bal": "Global Balanced", "gl_growth": "Global Growth"}


def report(out: Path = LIVE) -> None:
    led = pd.read_csv(out / "ledger.csv", parse_dates=["date"])
    if led.empty:
        (out / "README.md").write_text("# Live model portfolios\n\nPaper trading starts at the close on " + INCEPTION + ".\n")
        return
    state = json.loads((out / "state.json").read_text())
    trades = pd.read_csv(out / "trades.csv")
    choice = json.loads((ROOT / "results" / "round2" / "choice.json").read_text())["choice"]
    last = led.date.max().date()
    lines = ["# Live model portfolios", "",
             "**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;",
             "no real money. Managing other people's money in South Africa requires an FSCA licence.", "",
             f"Started at the close on {INCEPTION}. Last close recorded: **{last}**. Updated automatically every weekday.", "",
             "The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.",
             "Shadow books run the five round-2 strategies with the same costs; see the "
             "[review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of",
             "market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).", ""]
    rows = []
    for bid, g in led.groupby("book"):
        pn, eng = bid.split(":")
        ccy = CFG["portfolios"][pn]["currency"]
        v = g.set_index("date").value
        start = START_VALUE[ccy]
        dd = float((v / np.maximum.accumulate(np.r_[start, v.values])[1:] - 1).min())
        rows.append({"Portfolio": NAMES[pn], "Book": "Official (benchmark)" if eng == "official" else
                     "Shadow S8: AI news signal" if eng == "S8" else f"Shadow {eng}: {CFG2['strategies'][eng]['name']}", "Value": f"{'R' if ccy == 'ZAR' else 'US$'}{v.iloc[-1]:,.0f}",
                     "Return since start": f"{v.iloc[-1] / start - 1:+.2%}", "Worst drawdown": f"{dd:.2%}",
                     "_o": (list(NAMES).index(pn), eng != "official", eng)})
    tab = pd.DataFrame(rows).sort_values("_o").drop(columns="_o")
    lines += ["## Performance", "", tab.to_markdown(index=False), ""]
    lines += ["## Official holdings now", ""]
    for pn, nm in NAMES.items():
        st = state.get(f"{pn}:official")
        if st:
            w = ", ".join(f"{s} {x:.1%}" for s, x in zip(st["sleeves"], st["weights"]) if x > 0.0005)
            lines.append(f"- **{nm}:** {w}")
    recent = trades[trades.book.str.endswith(":official")].tail(30)
    if len(recent):
        lines += ["", "## Latest official trades", "", recent.to_markdown(index=False)]
    lines += ["", "Shadow settings: " + "; ".join(f"{c} = {x['label']}" for c, x in choice.items()) + ".",
              "", "Built with AI assistance (Claude)."]
    (out / "README.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    from .config import assert_frozen
    assert_frozen()
    if "--dry-run-from" in sys.argv:     # rehearsal on real data into a scratch folder; never committed
        INCEPTION = sys.argv[sys.argv.index("--dry-run-from") + 1]
        scratch = Path("/tmp/live-dry-run")
        print(run(out=scratch))
        report(scratch)
        print((scratch / "README.md").read_text())
    else:
        print(run())
        report()
