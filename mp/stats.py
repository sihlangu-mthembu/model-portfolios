"""Tests reused from the Quantpedia project (github.com/sihlangu-mthembu/state-dependent-rebalancing)."""
from __future__ import annotations

import numpy as np
from scipy import stats


def sharpe_diff_test(a: np.ndarray, b: np.ndarray) -> tuple[float, float]:
    """HAC test of equal Sharpe ratios on monthly excess returns, the delta
    method of Ledoit & Wolf (2008) with a Newey-West long-run covariance.
    Returns (annualised difference, two-sided p-value)."""
    T = len(a)
    y = np.column_stack([a, b, a ** 2, b ** 2])
    mu = y.mean(axis=0)
    ma, mb, ga, gb = mu
    sa, sb = np.sqrt(ga - ma ** 2), np.sqrt(gb - mb ** 2)
    diff = ma / sa - mb / sb
    grad = np.array([ga / (ga - ma ** 2) ** 1.5, -gb / (gb - mb ** 2) ** 1.5,
                     -0.5 * ma / (ga - ma ** 2) ** 1.5, 0.5 * mb / (gb - mb ** 2) ** 1.5])
    u = y - mu
    lags = int(np.floor(4 * (T / 100) ** (2 / 9)))
    psi = u.T @ u / T
    for L in range(1, lags + 1):
        g = u[L:].T @ u[:-L] / T
        psi += (1 - L / (lags + 1)) * (g + g.T)
    se = np.sqrt(grad @ psi @ grad / T)
    p = 2 * (1 - stats.norm.cdf(abs(diff) / se)) if se > 0 else np.nan
    return diff * np.sqrt(12), p


def deflated_sharpe(best: np.ndarray, all_sharpes: np.ndarray) -> float:
    """Bailey & Lopez de Prado (2014) deflated Sharpe ratio of the selected
    version, on monthly excess returns, given every version's monthly Sharpe."""
    T = len(best)
    sr = best.mean() / best.std(ddof=1)
    N = len(all_sharpes)
    V = np.var(all_sharpes, ddof=1)
    g = 0.5772156649
    sr0 = np.sqrt(V) * ((1 - g) * stats.norm.ppf(1 - 1 / N) + g * stats.norm.ppf(1 - 1 / (N * np.e)))
    sk = stats.skew(best); ku = stats.kurtosis(best, fisher=False)
    z = (sr - sr0) * np.sqrt(T - 1) / np.sqrt(1 - sk * sr + (ku - 1) / 4 * sr ** 2)
    return float(stats.norm.cdf(z))
