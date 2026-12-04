"""Mechanics checks on synthetic data only (no market data is used in tests)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from mp.config import CFG, assert_frozen
from mp.engine import STRATEGIES, View, applies, limits, portfolio, simulate, summary, variants
from mp.panel import build
from mp.tournament import CONTENDERS, PORTFOLIOS, neighbours
from mp.round2 import NEW

STARTS = {"STXILB.JO": "2017-02-01", "STXGOV.JO": "2020-05-07", "CSPROP.JO": "2011-05-02",
          "STXPRO.JO": "2017-02-01", "BTC-USD": "2014-09-17"}


def fake_raw(tmp_path, flat=False, seed=1, start="2009-01-02", end="2026-11-30"):
    rng = np.random.default_rng(seed)
    days = pd.bdate_range(start, end)
    from data.download import tickers
    cols = {}
    for t in tickers():
        if t == "^IRX":
            continue
        r = np.zeros(len(days)) if flat else rng.normal(0.0003, 0.012 if t != "BTC-USD" else 0.04, len(days))
        p = pd.Series(100 * np.exp(np.cumsum(r)), index=days)
        if t == "ZAR=X":
            p = p / 100 * 14
        first = STARTS.get(t) or ("2009-01-02" if t.endswith(".JO") else None)
        if first:
            p[p.index < first] = np.nan
        cols[t] = p
    prices = pd.DataFrame(cols)
    prices.index.name = "date"
    prices.to_csv(tmp_path / "prices.csv")
    months = pd.period_range(pd.Period(start[:7], "M") - 1, end[:7], freq="M")
    lvl = 0.0 if flat else 1.0
    rates = pd.DataFrame({"sa_10y": 9.0 * lvl + (0 if flat else rng.normal(0, 0.2, len(months)).cumsum() * 0.1),
                          "sa_3m_tbill": 6.0 * lvl, "us_3m_tbill": 2.0 * lvl}, index=months.astype(str))
    rates.index.name = "month"
    rates.to_csv(tmp_path / "rates.csv")
    return tmp_path


@pytest.fixture(scope="module")
def panels(tmp_path_factory):
    return build(fake_raw(tmp_path_factory.mktemp("raw")))


def test_frozen():
    assert_frozen()


def test_weights_sum_and_trial_counts():
    for pn in PORTFOLIOS:
        assert abs(portfolio(pn).strat.sum() - 1) < 1e-12
    for side, pn in (("sa", "sa_bal"), ("global", "gl_bal")):
        n = sum(len(variants(c)) for c in CONTENDERS if applies(c, pn))
        assert n == CFG["trials"][side]


def test_panel_matches_prices(tmp_path):
    raw = fake_raw(tmp_path)
    pan = build(raw)["USD"]
    px = pd.read_csv(raw / "prices.csv", index_col=0, parse_dates=True)["IEF"]
    me = px.groupby(px.index.to_period("M")).last()
    assert np.isclose(pan.R["ust_mid"]["2015-06"], me["2015-06"] / me["2015-05"] - 1)
    assert pan.R["bitcoin"][:"2014-09"].isna().all() and pan.R["bitcoin"]["2014-11"] == pan.R["bitcoin"]["2014-11"]


def test_flat_world_only_costs(tmp_path):
    pan = build(fake_raw(tmp_path, flat=True))
    for pn in PORTFOLIOS:
        p = portfolio(pn)
        for code in ("B", "R", "S1"):
            run = simulate(pan[p.ccy], p, code, variants(code)[0], "2010-01", "2018-12")
            assert np.allclose(run.returns, 0, atol=2e-3)   # only entry-time availability trades cost


def test_limits_and_bitcoin_cap(panels):
    for pn in PORTFOLIOS:
        p = portfolio(pn)
        for code in STRATEGIES:
            if not applies(code, pn):
                continue
            for params in variants(code):
                run = simulate(panels[p.ccy], p, code, params, "2010-01", "2026-11")
                w = run.weights[run.traded]
                assert np.allclose(run.weights.sum(axis=1), 1, atol=1e-9)
                assert (w.values >= -1e-12).all()
                if p.is_sa:
                    eq = w[[s for s, c in zip(p.sleeves, p.cls) if c == "equity"]].sum(axis=1)
                    off = w[[s for s, o in zip(p.sleeves, p.offshore) if o]].sum(axis=1)
                    assert (eq <= 0.75 + 1e-9).all() and (off <= 0.45 + 1e-9).all()
                if p.btc is not None:
                    assert (w["bitcoin"] <= p.btc_cap + 1e-9).all()
                assert np.isfinite(summary(run)["sharpe"])


def test_no_look_ahead(tmp_path):
    raw = fake_raw(tmp_path, seed=3)
    a = build(raw)
    px = pd.read_csv(raw / "prices.csv", index_col=0, parse_dates=True)
    px.loc[px.index >= "2016-01-01"] *= np.exp(np.linspace(0, 1, (px.index >= "2016-01-01").sum()))[:, None]
    px.to_csv(raw / "prices.csv")
    b = build(raw)
    months = a["USD"].months
    d = months.get_loc(pd.Period("2015-12", "M"))
    for pn in PORTFOLIOS:
        p = portfolio(pn)
        for code in CONTENDERS + NEW:
            if not applies(code, pn):
                continue
            for params in variants(code):
                va, vb = View(a[p.ccy], p), View(b[p.ccy], p)
                h = p.strat.copy()
                ta, _ = STRATEGIES[code](va, d, h, months, **params)
                tb, _ = STRATEGIES[code](vb, d, h, months, **params)
                assert np.allclose(limits(p, ta), limits(p, tb))


def test_neighbours():
    assert sorted(neighbours("S1", 0)) == [0, 1, 2]       # threshold 2.5 quarterly: itself, 2.5 none, 5 quarterly
    assert sorted(neighbours("S2", 1)) == [0, 1, 2]
    assert sorted(neighbours("S5", 3)) == [1, 2, 3]


def test_round2_trials():
    from mp.config import CFG2
    for side, pn in (("sa", "sa_bal"), ("global", "gl_bal")):
        n = sum(len(variants(c)) for c in CONTENDERS + NEW if applies(c, pn))
        assert n == CFG2["trials"][side]


def test_round2_history_window(tmp_path):
    pan = build(fake_raw(tmp_path, start="2002-01-02"), "2002-01")
    assert pan["ZAR"].R["sa_equity"][:"2008-12"].isna().all()
    for pn in ("gl_cons", "gl_bal", "gl_growth"):
        p = portfolio(pn)
        for code in ["B", *CONTENDERS, *NEW]:
            if applies(code, pn):
                for params in variants(code):
                    run = simulate(pan["USD"], p, code, params, "2005-01", "2009-12")
                    assert len(run.returns) == 60 and np.isfinite(summary(run)["sharpe"])
                    assert run.weights["bitcoin"].max() == 0


def test_brake_halves_equity(panels):
    from mp.engine import t_demon_brake, _brake
    p = portfolio("gl_bal")
    v = View(panels["USD"], p)
    months = panels["USD"].months
    d = next(i for i in range(12, len(months)) if _brake(v, i))
    t, _ = t_demon_brake(v, d, p.strat, months, threshold_pp=5, destination="bonds")
    eq = p.cls == "equity"
    assert np.isclose(t[eq].sum(), v.base(d)[eq].sum() / 2)
    assert np.isclose(t.sum(), 1)


def test_live_book_is_append_only_and_trades_monthly(tmp_path):
    from mp.live import report, run
    raw = fake_raw(tmp_path, start="2002-01-02", end="2027-03-31")
    a, b = tmp_path / "a", tmp_path / "b"
    run(raw, a, today="2027-01-20")
    run(raw, a, today="2027-02-15")
    run(raw, a, today="2027-03-31")
    run(raw, b, today="2027-03-31")
    la, lb = pd.read_csv(a / "ledger.csv"), pd.read_csv(b / "ledger.csv")
    pd.testing.assert_frame_equal(la.sort_values(["book", "date"]).reset_index(drop=True),
                                  lb.sort_values(["book", "date"]).reset_index(drop=True))
    tr = pd.read_csv(a / "trades.csv")
    off = tr[tr.book == "gl_bal:official"]
    assert set(off.date) == {"2026-12-04", "2027-01-01"}          # inception, then after the December quarter-end
    assert len(la.book.unique()) == 36 and la.date.min() == "2026-12-04"      # no AI scores here, so no S8 books
    report(a)
    assert "Global Balanced" in (a / "README.md").read_text()


def test_ai_target_tilts_and_stays_valid():
    from mp.live import ai_target
    for pn in PORTFOLIOS:
        p = portfolio(pn)
        assert np.allclose(ai_target(p, None), p.strat)
        for sc in ({"sa_equity": 1, "global_equity": 1, "bonds": -1, "gold": 1},
                   {"sa_equity": -1, "global_equity": -1, "bonds": 1, "gold": -1}):
            w = ai_target(p, sc)
            assert np.isclose(w.sum(), 1) and (w >= 0).all()
            assert np.abs(w - p.strat).max() <= 0.05 + 1e-9 + 0.05   # group tilt plus funding never exceeds 10 pp
        w = ai_target(p, {"sa_equity": 0, "global_equity": 1, "bonds": 0, "gold": 0})
        eq = p.sleeves.index("gl_equity")
        assert w[eq] > p.strat[eq]


def test_ai_book_starts_after_first_usable_score(tmp_path):
    from mp.live import run
    raw = fake_raw(tmp_path, start="2002-01-02", end="2027-01-29")
    out = tmp_path / "out"
    (out / "ai_news").mkdir(parents=True)
    pd.DataFrame({"close_date": ["2026-12-08", "2026-12-09"], "sa_equity": [0.5, -0.5], "global_equity": [0.2, 0.2],
                  "bonds": [0, 0], "gold": [-1, -1]}).to_csv(out / "ai_news" / "scores.csv", index=False)
    run(raw, out, today="2027-01-29")
    led = pd.read_csv(out / "ledger.csv")
    s8 = led[led.book == "sa_bal:S8"]
    assert s8.date.min() == "2026-12-09"
    tr = pd.read_csv(out / "trades.csv")
    s8t = tr[tr.book == "sa_bal:S8"]
    assert set(s8t[s8t.reason == "AI news tilt"].date) >= {"2026-12-10", "2026-12-14"}   # new score, then neutral once 4 days old
