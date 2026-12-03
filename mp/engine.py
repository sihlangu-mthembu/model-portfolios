"""Portfolios, strategies and the monthly simulator, exactly as configs/prereg.yaml declares them."""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from .config import CFG, CFG2
from .panel import Panel

COST = CFG["mechanics"]["costs_pct_of_traded_value"]
LIM = CFG["limits"]


# ---------------------------------------------------------------- portfolios

@dataclass
class Portfolio:
    name: str
    ccy: str
    sleeves: list[str]
    strat: np.ndarray
    cash: int
    bonds: int
    main_equity: int
    vol_target: float
    cls: np.ndarray
    offshore: np.ndarray
    cost: np.ndarray
    btc: int | None = None
    btc_cap: float = 0.0

    @property
    def is_sa(self) -> bool:
        return self.ccy == "ZAR"

    @property
    def risky(self) -> np.ndarray:
        m = np.ones(len(self.sleeves), bool)
        m[self.cash] = False
        return m


def portfolio(name: str) -> Portfolio:
    p = CFG["portfolios"][name]
    names = list(p["weights"])
    for extra in (p["cash"], p["bonds"]):
        if extra not in names:
            names.append(extra)
    strat = np.array([p["weights"].get(s, 0) / 100 for s in names], float)
    sl = CFG["sleeves"]
    venue = [sl[s]["venue"] for s in names]
    sa = p["currency"] == "ZAR"
    offshore = np.array([sa and v == "us" for v in venue])
    cost = np.array([COST[v] / 100 + (COST["fx_on_offshore_in_sa"] / 100 if off else 0)
                     for v, off in zip(venue, offshore)])
    btc = names.index("bitcoin") if "bitcoin" in names else None
    return Portfolio(name, p["currency"], names, strat, names.index(p["cash"]), names.index(p["bonds"]),
                     names.index(p["main_equity"]), p["vol_target"], np.array([sl[s]["cls"] for s in names]),
                     offshore, cost, btc, strat[btc] if btc is not None else 0.0)


def limits(p: Portfolio, w: np.ndarray) -> np.ndarray:
    """Scale any group above its cap back to the cap; the excess goes to cash."""
    w = w.copy()
    if p.is_sa:
        groups = [(p.cls == "equity", LIM["sa"]["equity_max"]), (p.offshore, LIM["sa"]["offshore_max"]),
                  (p.cls == "property", LIM["sa"]["property_max"]), (p.cls == "commodity", LIM["sa"]["commodity_max"])]
        for _ in range(10):
            changed = False
            for g, cap in groups:
                tot = w[g].sum()
                if tot > cap / 100 + 1e-12:
                    excess = tot - cap / 100
                    w[g] *= (cap / 100) / tot
                    w[p.cash] += excess
                    changed = True
            if not changed:
                break
    elif p.btc is not None and w[p.btc] > p.btc_cap + 1e-12:
        w[p.cash] += w[p.btc] - p.btc_cap
        w[p.btc] = p.btc_cap
    return w


# ---------------------------------------------------------------- data views

@dataclass
class View:
    """What a strategy may see at decision month index d (data up to that month-end only)."""
    panel: Panel
    p: Portfolio
    R: np.ndarray = field(init=False)
    L: np.ndarray = field(init=False)

    def __post_init__(self):
        self.R = self.panel.R[self.p.sleeves].to_numpy(float)
        self.F = self.panel.F[self.p.sleeves].to_numpy(float)
        self.L = self.panel.L[self.p.sleeves].to_numpy(float)
        self.fx = self.panel.usdzar.to_numpy(float)

    def avail(self, d: int, window: int = 0) -> np.ndarray:
        ok = ~np.isnan(self.L[d])
        if window:
            need = min(window, 6)
            obs = (~np.isnan(self.R[max(0, d - window + 1):d + 1])).sum(axis=0)
            ok &= obs >= need
        ok[self.p.cash] = True
        return ok

    def base(self, d: int, window: int = 0) -> np.ndarray:
        """Strategic weights with unavailable sleeves shared out pro rata."""
        w = self.p.strat * self.avail(d, window)
        return w / w.sum()

    def vol(self, d: int, window: int) -> np.ndarray:
        x = self.R[max(0, d - window + 1):d + 1]
        out = np.full(x.shape[1], np.nan)
        for j in range(x.shape[1]):
            c = x[~np.isnan(x[:, j]), j]
            if len(c) >= max(2, min(window, 6)):
                out[j] = c.std(ddof=1) * np.sqrt(12)
        return out

    def mix_vol(self, d: int, window: int, w: np.ndarray) -> float:
        on = w > 0
        x = self.R[max(0, d - window + 1):d + 1][:, on]
        x = x[~np.isnan(x).any(axis=1)]
        if len(x) < 3:
            return np.nan
        return float((x @ w[on]).std(ddof=1) * np.sqrt(12))

    def lookback_return(self, d: int, months: int) -> np.ndarray:
        x = self.R[max(0, d - months + 1):d + 1]
        out = np.full(x.shape[1], np.nan)
        for j in range(x.shape[1]):
            c = x[~np.isnan(x[:, j]), j]
            if len(c) >= min(months, 6):
                out[j] = np.prod(1 + c) - 1
        return out


# ---------------------------------------------------------------- strategies
# Each returns (target weights, trade?) given the view, decision index d and holdings h.

def s_benchmark(v: View, d: int, h, months: pd.PeriodIndex, **_):
    return v.base(d), months[d].month in (3, 6, 9, 12)


def s_never(v: View, d: int, h, months, **_):
    return None, False


def s_demon(v: View, d: int, h, months, threshold_pp: float, calendar: str):
    t = v.base(d)
    drift = np.abs(h - t).max() > threshold_pp / 100
    cal = calendar == "quarterly" and months[d].month in (3, 6, 9, 12)
    return t, bool(drift or cal)


def _to_cash(v: View, w: np.ndarray) -> np.ndarray:
    w = np.clip(w, 0, None)
    w[v.p.cash] = 0
    w[v.p.cash] = max(0.0, 1 - w.sum())
    return w


def s_risk_parity(v: View, d: int, h, months, window_m: int):
    b = v.base(d, window_m)
    risky = v.p.risky & (b > 0)
    share = b[risky].sum()
    vol = v.vol(d, window_m)
    w = np.zeros_like(b)
    ok = risky & np.isfinite(vol) & (vol > 0)
    if ok.any():
        w[ok] = 1 / vol[ok]
        w[ok] *= share / w[ok].sum()
    mv = v.mix_vol(d, window_m, w)
    if np.isfinite(mv) and mv > 0:
        w[v.p.risky] *= min(1.0, v.p.vol_target / mv)
    return _to_cash(v, w), True


def s_vol_target(v: View, d: int, h, months, window_m: int):
    b = v.base(d, window_m)
    mv = v.mix_vol(d, window_m, b)
    w = b.copy()
    if np.isfinite(mv) and mv > 0:
        w[v.p.risky] *= min(1.0, v.p.vol_target / mv)
    return _to_cash(v, w), True


def _above_average(v: View, d: int, window: int) -> np.ndarray:
    x = v.L[max(0, d - window + 1):d + 1]
    out = np.zeros(x.shape[1], bool)
    for j in range(x.shape[1]):
        c = x[~np.isnan(x[:, j]), j]
        if len(c) >= min(window, 6) and not np.isnan(v.L[d, j]):
            out[j] = v.L[d, j] > c.mean()
    return out


def s_trend(v: View, d: int, h, months, window_m: int):
    b = v.base(d, window_m)
    keep = _above_average(v, d, window_m) | ~v.p.risky
    return _to_cash(v, b * keep), True


def s_dual_momentum(v: View, d: int, h, months, lookback_m: int, top_n: int):
    b = v.base(d, lookback_m)
    risky = v.p.risky & (b > 0)
    share = b[risky].sum()
    ret = v.lookback_return(d, lookback_m)
    cash_ret = ret[v.p.cash]
    idx = [j for j in np.argsort(-np.nan_to_num(ret, nan=-np.inf)) if risky[j] and np.isfinite(ret[j])][:top_n]
    w = np.zeros_like(b)
    for j in idx:
        if not np.isfinite(cash_ret) or ret[j] > cash_ret:
            w[j] = share / top_n
    return _to_cash(v, w), True


def s_vol_trend_bear(v: View, d: int, h, months, equity_lookback_m: int):
    b = v.base(d, 12)
    surv = v.p.risky & (b > 0) & _above_average(v, d, 10)
    vol = v.vol(d, 12)
    w = np.zeros_like(b)
    ok = surv & np.isfinite(vol) & (vol > 0)
    if ok.any():
        w[ok] = b[ok] / vol[ok]
        w[ok] *= b[surv].sum() / w[ok].sum()
    eq_ret = v.lookback_return(d, equity_lookback_m)[v.p.main_equity]
    if np.isfinite(eq_ret) and eq_ret < 0:
        eq = v.p.cls == "equity"
        w[v.p.bonds] += w[eq].sum()
        w[eq] = 0
    return _to_cash(v, w), True


def s_rand_hedge(v: View, d: int, h, months, window_m: int):
    b = v.base(d, 0)
    off = v.p.offshore
    o = b[off].sum()
    fx = v.fx[max(0, d - window_m + 1):d + 1]
    fx = fx[~np.isnan(fx)]
    if o <= 0 or len(fx) < min(window_m, 6) or np.isnan(v.fx[d]):
        return b, True
    o2 = min(LIM["sa"]["offshore_max"] / 100, max(0.0, o + (0.10 if v.fx[d] > fx.mean() else -0.10)))
    w = b.copy()
    w[off] *= o2 / o
    w[~off] *= (1 - o2) / (1 - o)
    return w, True


# ---------------------------------------------------------------- round 2

def _quarter_end(months, d) -> bool:
    return months[d].month in (3, 6, 9, 12)


def _brake(v: View, d: int) -> bool:
    j = v.p.main_equity
    x = v.L[max(0, d - 9):d + 1, j]
    x = x[~np.isnan(x)]
    return bool(len(x) >= 6 and not np.isnan(v.L[d, j]) and v.L[d, j] < x.mean())


def t_demon_brake(v: View, d: int, h, months, threshold_pp: float, destination: str):
    t = v.base(d)
    on = _brake(v, d)
    if on:
        eq = v.p.cls == "equity"
        moved = t[eq].sum() / 2
        t[eq] /= 2
        t[v.p.bonds if destination == "bonds" else v.p.cash] += moved
    changed = d > 0 and on != _brake(v, d - 1)
    drift = np.abs(h - limits(v.p, t)).max() > threshold_pp / 100
    return t, bool(drift or changed or _quarter_end(months, d))


def _growth_mask(v: View) -> np.ndarray:
    names = set(CFG2["growth_sleeves"]["sa" if v.p.is_sa else "global"])
    return np.array([s in names for s in v.p.sleeves])


def _overlay_states(v: View, buffer_pct: float) -> np.ndarray:
    """In/out state of every sleeve at every month-end, from the first month (path-dependent buffer)."""
    key = ("states", buffer_pct)
    cache = v.__dict__.setdefault("_cache", {})
    if key in cache:
        return cache[key]
    n, k = v.L.shape
    state = np.ones((n, k), bool)
    cur = np.ones(k, bool)
    b = buffer_pct / 100
    for t in range(n):
        x = v.L[max(0, t - 9):t + 1]
        for j in range(k):
            c = x[~np.isnan(x[:, j]), j]
            if len(c) >= 6 and not np.isnan(v.L[t, j]):
                ratio = v.L[t, j] / c.mean() - 1
                if cur[j] and ratio < -b:
                    cur[j] = False
                elif not cur[j] and ratio > b:
                    cur[j] = True
        state[t] = cur
    cache[key] = state
    return state


def t_trend_overlay(v: View, d: int, h, months, buffer_pct: float):
    g = _growth_mask(v)
    st = _overlay_states(v, buffer_pct)
    out = g & ~st[d]
    t = v.base(d)
    t[v.p.cash] += t[out].sum()
    t[out] = 0
    changed = d > 0 and bool((st[d][g] != st[d - 1][g]).any())
    return t, bool(changed or _quarter_end(months, d))


def t_core_satellite(v: View, d: int, h, months, satellite: str):
    sat = s_trend(v, d, h, months, window_m=10)[0] if satellite == "trend10" else \
        s_dual_momentum(v, d, h, months, lookback_m=12, top_n=3)[0]
    t = limits(v.p, 0.8 * v.base(d) + 0.2 * limits(v.p, sat))
    return t, bool(np.abs(h - t).max() > 0.025 or _quarter_end(months, d))


def t_low_cost_rp(v: View, d: int, h, months, band_pp: float):
    t = limits(v.p, s_risk_parity(v, d, h, months, window_m=24)[0])
    return t, bool(np.abs(h - t).max() > band_pp / 100)


def t_low_cost_dm(v: View, d: int, h, months, band_pp: float):
    t = limits(v.p, s_dual_momentum(v, d, h, months, lookback_m=12, top_n=5)[0])
    return t, bool(np.abs(h - t).max() > band_pp / 100)


STRATEGIES = {"T1": t_demon_brake, "T2": t_trend_overlay, "T3": t_core_satellite,
              "T4a": t_low_cost_rp, "T4b": t_low_cost_dm,
              "B": s_benchmark, "R": s_never, "S1": s_demon, "S2": s_risk_parity, "S3": s_vol_target,
              "S4": s_trend, "S5": s_dual_momentum, "S6": s_vol_trend_bear, "S7": s_rand_hedge}


def spec(code: str) -> dict:
    return CFG["strategies"].get(code) or CFG2["strategies"][code]


def variants(code: str) -> list[dict]:
    grid = spec(code).get("grid")
    if not grid:
        return [{}]
    keys = list(grid)
    return [dict(zip(keys, combo)) for combo in itertools.product(*(grid[k] for k in keys))]


def applies(code: str, pname: str) -> bool:
    only = spec(code).get("applies_to")
    return not spec(code).get("live_only") and (only is None or pname in only)


# ---------------------------------------------------------------- simulator

@dataclass
class Run:
    returns: pd.Series       # monthly net returns
    cash: pd.Series          # cash sleeve returns, same months
    turnover: float          # average one-way turnover a year
    costs: float             # average cost a year
    weights: pd.DataFrame    # target or held weights after each month's trade
    traded: pd.Series = None # whether the strategy traded in that month


def simulate(panel: Panel, p: Portfolio, code: str, params: dict, start: str, end: str) -> Run:
    v = View(panel, p)
    months = panel.months
    i0, i1 = months.get_loc(pd.Period(start, "M")), months.get_loc(pd.Period(end, "M"))
    fn = STRATEGIES[code]
    h = limits(p, v.base(i0 - 1))
    rets, held, did, turn, cost_sum = [], [], [], 0.0, 0.0
    for m in range(i0, i1 + 1):
        d = m - 1
        target, trade = fn(v, d, h, months, **params)
        f = np.nan_to_num(v.F[m])
        r = np.nan_to_num(v.R[m])
        g = (1 + r) / (1 + f) - 1
        v1 = float(h @ (1 + f))
        h1 = h * (1 + f) / v1
        did.append(bool(trade and target is not None))
        if trade and target is not None:
            target = limits(p, target)
            bad = (target > 1e-12) & np.isnan(v.R[m])
            if bad.any():
                raise RuntimeError(f"{p.name} {code} holds a sleeve with no return in {months[m]}: "
                                   f"{[p.sleeves[j] for j in np.where(bad)[0]]}")
            traded = np.abs(target - h1)
            c = float(traded @ p.cost)
            turn += traded.sum() / 2
            cost_sum += c
            v1 *= 1 - c
            h1 = target
        v2 = float(h1 @ (1 + g))
        h = h1 * (1 + g) / v2
        rets.append(v1 * v2 - 1)
        held.append(h1)
    idx = months[i0:i1 + 1]
    years = len(idx) / 12
    return Run(pd.Series(rets, idx), pd.Series(v.R[i0:i1 + 1, p.cash], idx), turn / years, cost_sum / years,
               pd.DataFrame(held, idx, p.sleeves), pd.Series(did, idx))


# ---------------------------------------------------------------- metrics

def sharpe(run: Run) -> float:
    x = run.returns - run.cash
    return float(x.mean() / x.std(ddof=1) * np.sqrt(12))


def max_drawdown(r: pd.Series) -> float:
    w = (1 + r).cumprod()
    return float((w / np.maximum.accumulate(np.r_[1.0, w.values])[1:] - 1).min())


def summary(run: Run) -> dict:
    r = run.returns
    n = len(r) / 12
    return {"cagr": float((1 + r).prod() ** (1 / n) - 1), "vol": float(r.std(ddof=1) * np.sqrt(12)),
            "sharpe": sharpe(run), "max_dd": max_drawdown(r), "turnover": run.turnover, "costs": run.costs}
