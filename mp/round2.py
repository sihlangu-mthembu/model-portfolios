"""Round 2 (PREREGISTRATION_ROUND2.md).

  python -m mp.round2 insample   # choose each strategy's setting on 2010-01..2026-11 (in-sample)
  python -m mp.round2 history    # once, after results/round2/choice.json is committed: 2005-2009, global only
"""
from __future__ import annotations

import json
import sys

import numpy as np
import pandas as pd

from .config import CFG2, assert_frozen
from .engine import applies, portfolio, simulate, summary, variants
from .panel import build
from .stats import deflated_sharpe, sharpe_diff_test
from .tournament import OUT, PORTFOLIOS, RAW, data_hash, git_clean, margins, neighbours, returns_frame, vlabel

R2 = OUT / "round2"
NEW = ["T1", "T2", "T3", "T4a", "T4b"]
ROUND1 = ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]
START = str(CFG2["periods"]["data_start"])[:7]


def run(codes: list[str], portfolios: list[str], a: str, b: str):
    panels = build(RAW, START)
    rows, rets = [], {}
    for pn in portfolios:
        p = portfolio(pn)
        for code in codes:
            if not applies(code, pn):
                continue
            for k, params in enumerate(variants(code)):
                r = simulate(panels[p.ccy], p, code, params, a, b)
                rows.append({"portfolio": pn, "strategy": code, "variant": k, "label": vlabel(code, params), **summary(r)})
                rets[(pn, code, k)] = r
    return pd.DataFrame(rows), rets


def table(df: pd.DataFrame, cols: list[str], title: str) -> str:
    out = [f"# {title}", "", "Research only, not financial advice.", ""]
    for v, name, scale, nd in (("sharpe", "Sharpe ratio", 1, 2), ("max_dd", "Maximum drawdown (%)", 100, 1),
                                ("cagr", "Annual return (%)", 100, 1)):
        piv = df.pivot_table(index="label", columns="portfolio", values=v).reindex(columns=cols) * scale
        out += [f"## {name}", "", piv.round(nd).to_markdown(), ""]
    return "\n".join(out)


def insample() -> None:
    a, b = CFG2["periods"]["in_sample"]
    df, rets = run(["B", "R", *NEW], PORTFOLIOS, a, b)
    R2.mkdir(parents=True, exist_ok=True)
    df.to_csv(R2 / "insample_metrics.csv", index=False, float_format="%.6f")
    choice = {}
    for code in NEW:
        sub = df[df.strategy == code]
        best, best_k = -np.inf, None
        for k in sorted(sub.variant.unique()):
            med = float(sub[sub.variant.isin(neighbours(code, k))].sharpe.median())
            if med > best + 1e-12:
                best, best_k = med, int(k)
        choice[code] = {"variant": best_k, "params": variants(code)[best_k],
                        "label": sub[sub.variant == best_k].label.iloc[0],
                        "neighbourhood_median_sharpe": best, "in_sample_vs_benchmark": margins(df, code, best_k)}
    out = {"period": [a, b], "note": "in-sample: used only to choose settings, not as evidence",
           "choice": choice, "data_manifest_sha256": data_hash()}
    (R2 / "choice.json").write_text(json.dumps(out, indent=1))
    (R2 / "INSAMPLE.md").write_text(table(df, PORTFOLIOS, f"Round 2, in-sample {a} to {b} (setting choice only)"))
    print(json.dumps({c: (x["label"], round(x["in_sample_vs_benchmark"]["sharpe_margin"], 3)) for c, x in choice.items()}, indent=1))


def history() -> None:
    cp = R2 / "choice.json"
    if not cp.exists() or not git_clean(cp):
        raise SystemExit("The round-2 setting choice must be committed before the history test.")
    if (R2 / "history.json").exists():
        raise SystemExit("The 2005-2009 history test has already been run once.")
    choice = json.loads(cp.read_text())["choice"]
    a, b = CFG2["periods"]["history_test"]
    gl = CFG2["history_test_portfolios"]
    df, rets = run(["B", "R", *ROUND1, *NEW], gl, a, b)
    df.to_csv(R2 / "history_metrics.csv", index=False, float_format="%.6f")
    returns_frame(rets).to_csv(R2 / "history_monthly_returns.csv", float_format="%.6f")
    sel = CFG2["selection"]
    results = {}
    for code, x in choice.items():
        k = x["variant"]
        m = margins(df, code, k)
        tests = {}
        for pn in gl:
            r, bench = rets[(pn, code, k)], rets[(pn, "B", 0)]
            ex, exb = (r.returns - r.cash).to_numpy(), (bench.returns - bench.cash).to_numpy()
            trials = [((t.returns - t.cash).mean() / (t.returns - t.cash).std(ddof=1))
                      for (q, c, _), t in rets.items() if q == pn and c in ROUND1 + NEW]
            diff, pval = sharpe_diff_test(ex, exb)
            tests[pn] = {"deflated_sharpe": deflated_sharpe(ex, np.array(trials)), "n_trials": len(trials),
                         "lw_sharpe_diff": float(diff), "lw_p": float(pval)}
        results[code] = {"label": x["label"], "passes": m["sharpe_margin"] > 0 and m["dd_ok"], **m, "tests": tests}
    out = {"period": [a, b], "portfolios": gl, "rule": sel["history_test_pass"], "results": results,
           "passed": [c for c, r in results.items() if r["passes"]], "data_manifest_sha256": data_hash()}
    (R2 / "history.json").write_text(json.dumps(out, indent=1))
    (R2 / "HISTORY.md").write_text(table(df, gl, f"Round 2, untouched global history {a} to {b} (run once)"))
    print(json.dumps({c: (r["label"], round(r["sharpe_margin"], 3), round(r["worst_dd_gap_pp"], 1), r["passes"])
                      for c, r in results.items()}, indent=1))


if __name__ == "__main__":
    assert_frozen()
    {"insample": insample, "history": history}[sys.argv[1]]()
