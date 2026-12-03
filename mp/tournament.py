"""Run the pre-registered tournament.

  python -m mp.tournament training   # every variant on 2010-01..2018-12, choose variants, shortlist
  python -m mp.tournament holdout    # once, only after results/shortlist.json is committed

Results (metrics and monthly strategy returns, never raw prices) go to results/.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .config import CFG, ROOT, assert_frozen
from .engine import applies, portfolio, simulate, summary, variants
from .panel import build
from .stats import deflated_sharpe, sharpe_diff_test

RAW = ROOT / "data" / "raw"
OUT = ROOT / "results"
CONTENDERS = ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]
PORTFOLIOS = list(CFG["portfolios"])
SEL = CFG["selection"]["shortlist"]


def vlabel(code: str, params: dict) -> str:
    return code + ("" if not params else "[" + ",".join(f"{k}={v}" for k, v in params.items()) + "]")


def run_all(start: str, end: str):
    panels = build(RAW)
    rows, rets = [], {}
    for pn in PORTFOLIOS:
        p = portfolio(pn)
        panel = panels[p.ccy]
        for code in ["B", "R", *CONTENDERS]:
            if not applies(code, pn):
                continue
            for k, params in enumerate(variants(code)):
                run = simulate(panel, p, code, params, start, end)
                rows.append({"portfolio": pn, "strategy": code, "variant": k, "label": vlabel(code, params),
                             **summary(run)})
                rets[(pn, code, k)] = run
    return pd.DataFrame(rows), rets


def neighbours(code: str, k: int) -> list[int]:
    grid = CFG["strategies"][code].get("grid") or {}
    vs = variants(code)
    me = vs[k]
    out = [k]
    for j, other in enumerate(vs):
        diff = [key for key in grid if other[key] != me[key]]
        if len(diff) == 1:
            key = diff[0]
            if abs(grid[key].index(other[key]) - grid[key].index(me[key])) == 1:
                out.append(j)
    return out


def margins(df: pd.DataFrame, code: str, k: int) -> dict:
    bench = df[df.strategy == "B"].set_index("portfolio")
    me = df[(df.strategy == code) & (df.variant == k)].set_index("portfolio")
    d_sh = me.sharpe - bench.sharpe.reindex(me.index)
    d_dd = me.max_dd - bench.max_dd.reindex(me.index)       # negative = deeper drawdown
    return {"sharpe_margin": float(d_sh.mean()), "worst_dd_gap_pp": float(d_dd.min() * 100),
            "dd_ok": bool((d_dd >= -SEL["max_drawdown_worse_pp"] / 100 - 1e-12).all()),
            "by_portfolio": {pn: {"sharpe_margin": float(d_sh[pn]), "dd_gap_pp": float(d_dd[pn] * 100)} for pn in me.index}}


def returns_frame(rets: dict) -> pd.DataFrame:
    return pd.DataFrame({f"{pn}|{code}|{k}": r.returns for (pn, code, k), r in rets.items()})


def training() -> None:
    a, b = CFG["periods"]["training"]
    df, rets = run_all(a, b)
    (OUT / "training").mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "training" / "metrics.csv", index=False, float_format="%.6f")
    returns_frame(rets).to_csv(OUT / "training" / "monthly_returns.csv", float_format="%.6f")

    chosen = {}
    for code in CONTENDERS:
        sub = df[df.strategy == code]
        best, best_k = -np.inf, None
        for k in sorted(sub.variant.unique()):
            med = float(sub[sub.variant.isin(neighbours(code, k))].sharpe.median())
            if med > best + 1e-12:
                best, best_k = med, int(k)
        chosen[code] = {"variant": best_k, "label": sub[sub.variant == best_k].label.iloc[0],
                        "neighbourhood_median_sharpe": best, **margins(df, code, best_k)}
    eligible = [c for c, x in chosen.items() if x["sharpe_margin"] >= SEL["sharpe_margin"] and x["dd_ok"]]
    shortlist = sorted(eligible, key=lambda c: -chosen[c]["sharpe_margin"])[:SEL["max_strategies"]]

    # Strategy 1's own hypothesis: higher Sharpe and smaller drawdown than never rebalancing.
    k1 = chosen["S1"]["variant"]
    s1 = df[(df.strategy == "S1") & (df.variant == k1)].set_index("portfolio")
    never = df[df.strategy == "R"].set_index("portfolio")
    s1_vs_never = {pn: {"sharpe_gain": float(s1.sharpe[pn] - never.sharpe[pn]),
                        "dd_gain_pp": float((s1.max_dd[pn] - never.max_dd[pn]) * 100),
                        "cagr_gap_pp": float((s1.cagr[pn] - never.cagr[pn]) * 100)} for pn in s1.index}

    out = {"period": [a, b], "chosen": chosen, "eligible": eligible, "shortlist": shortlist,
           "s1_vs_never_rebalance": s1_vs_never, "data_manifest_sha256": data_hash()}
    (OUT / "shortlist.json").write_text(json.dumps(out, indent=1))
    report(df, out, "training")
    print(json.dumps({"shortlist": shortlist, "chosen": {c: (x["label"], round(x["sharpe_margin"], 3), x["dd_ok"])
                                                        for c, x in chosen.items()}}, indent=1))


def data_hash() -> dict:
    m = json.loads((RAW / "manifest.json").read_text())
    return m["sha256"]


def git_clean(path: Path) -> bool:
    rel = str(path.relative_to(ROOT))
    tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch", rel], capture_output=True)
    dirty = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", rel])
    return tracked.returncode == 0 and dirty.returncode == 0


def holdout() -> None:
    sl_path = OUT / "shortlist.json"
    if not sl_path.exists() or not git_clean(sl_path):
        raise SystemExit("The shortlist must be committed before the holdout runs.")
    if (OUT / "holdout").exists():
        raise SystemExit("The holdout has already been run once; it is not run again.")
    sl = json.loads(sl_path.read_text())
    a, b = CFG["periods"]["holdout"]
    df, rets = run_all(a, b)
    (OUT / "holdout").mkdir(parents=True)
    df.to_csv(OUT / "holdout" / "metrics.csv", index=False, float_format="%.6f")
    returns_frame(rets).to_csv(OUT / "holdout" / "monthly_returns.csv", float_format="%.6f")

    results = {}
    for code, x in sl["chosen"].items():
        k = x["variant"]
        m = margins(df, code, k)
        tests = {}
        for pn in PORTFOLIOS:
            if (pn, code, k) not in rets:
                continue
            run, bench = rets[(pn, code, k)], rets[(pn, "B", 0)]
            ex, exb = (run.returns - run.cash).to_numpy(), (bench.returns - bench.cash).to_numpy()
            trials = [((r.returns - r.cash).mean() / (r.returns - r.cash).std(ddof=1))
                      for (q, c, _), r in rets.items() if q == pn and c in CONTENDERS]
            diff, pval = sharpe_diff_test(ex, exb)
            tests[pn] = {"deflated_sharpe": deflated_sharpe(ex, np.array(trials)), "n_trials": len(trials),
                         "lw_sharpe_diff": float(diff), "lw_p": float(pval)}
        results[code] = {"label": x["label"], "shortlisted": code in sl["shortlist"],
                         "survives": code in sl["shortlist"] and m["sharpe_margin"] > 0 and m["dd_ok"],
                         **m, "tests": tests}
    survivors = [c for c in sl["shortlist"] if results[c]["survives"]]
    k1 = sl["chosen"]["S1"]["variant"]
    s1_vs_never = {}
    for pn in PORTFOLIOS:
        s1, nv = rets[(pn, "S1", k1)], rets[(pn, "R", 0)]
        s1s, nvs = summary(s1), summary(nv)
        s1_vs_never[pn] = {"sharpe_gain": s1s["sharpe"] - nvs["sharpe"], "dd_gain_pp": (s1s["max_dd"] - nvs["max_dd"]) * 100,
                           "cagr_gap_pp": (s1s["cagr"] - nvs["cagr"]) * 100}
    live = {"engines": survivors or ["B"],
            "variants": {c: sl["chosen"][c] ["variant"] for c in survivors},
            "rule": "equal blend of the engines' target weights, then limits" if survivors else "benchmark"}
    out = {"period": [a, b], "results": results, "survivors": survivors, "live": live,
           "s1_vs_never_rebalance": s1_vs_never, "data_manifest_sha256": data_hash()}
    (OUT / "holdout.json").write_text(json.dumps(out, indent=1))
    (OUT / "live_config.json").write_text(json.dumps(live, indent=1))
    report(df, out, "holdout")
    print(json.dumps({"survivors": survivors, "results": {c: (r["label"], round(r["sharpe_margin"], 3), r["dd_ok"], r["survives"])
                                                         for c, r in results.items()}}, indent=1))


def report(df: pd.DataFrame, out: dict, stage: str) -> None:
    lines = [f"# {stage.title()} results ({out['period'][0]} to {out['period'][1]})", "",
             "Generated by `python -m mp.tournament " + stage + "`. Research only, not financial advice.", ""]
    piv = df.pivot_table(index="label", columns="portfolio", values="sharpe").reindex(columns=PORTFOLIOS)
    lines += ["## Sharpe ratio of every variant", "", piv.round(2).to_markdown(), ""]
    dd = df.pivot_table(index="label", columns="portfolio", values="max_dd").reindex(columns=PORTFOLIOS) * 100
    lines += ["## Maximum drawdown (%)", "", dd.round(1).to_markdown(), ""]
    cagr = df.pivot_table(index="label", columns="portfolio", values="cagr").reindex(columns=PORTFOLIOS) * 100
    lines += ["## Annual return (%)", "", cagr.round(1).to_markdown(), ""]
    (OUT / f"{stage.upper()}.md").write_text("\n".join(lines))


if __name__ == "__main__":
    assert_frozen()
    {"training": training, "holdout": holdout}[sys.argv[1]]()
