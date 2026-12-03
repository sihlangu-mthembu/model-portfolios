# Round 2 findings

Research only, not financial advice. Rules frozen on 3 December 2026 at commit `f2ee83a`
([PREREGISTRATION_ROUND2.md](../../PREREGISTRATION_ROUND2.md)) before any round-2 strategy was run.
Tables: [INSAMPLE.md](INSAMPLE.md), [HISTORY.md](HISTORY.md); data: [history.json](history.json), [choice.json](choice.json).

## 1. Settings, chosen in-sample (2010 to November 2026)

| Strategy | Setting chosen | In-sample Sharpe vs benchmark (all six portfolios) |
|---|---|---|
| T1 Demon rebalancer with crash brake | 2.5 pp threshold, brake moves equity to bonds | −0.12 |
| T2 Growth-asset trend overlay | no buffer | −0.09 |
| T3 Core and satellite | trend satellite | −0.03 |
| T4a Low-cost risk parity | 3 pp band | −0.11 |
| T4b Low-cost dual momentum | 3 pp band | −0.07 |

In-sample, none beat the benchmark either. That period is not evidence; it only fixed the settings.

## 2. Untouched global history, January 2005 to December 2009 (run once)

**All five pass the pre-registered test** (higher average Sharpe than the benchmark across the three
global portfolios, and no drawdown more than 5 points deeper in any of them).

| Strategy | Sharpe vs benchmark (average) | Worst-case max drawdown vs benchmark | Deflated Sharpe (34 trials) | Ledoit–Wolf p |
|---|---|---|---|---|
| T2 Growth-asset trend overlay | +0.73 | 10.0 pp shallower | 0.75–0.88 | 0.10–0.13 |
| T4b Low-cost dual momentum | +0.39 | 5.7 pp shallower | 0.44–0.69 | 0.34–0.48 |
| T1 Demon rebalancer with crash brake | +0.27 | 4.9 pp shallower | 0.32–0.66 | 0.05–0.13 |
| T4a Low-cost risk parity | +0.23 | 6.2 pp shallower | 0.32–0.54 | 0.21–0.64 |
| T3 Core and satellite | +0.11 | 2.8 pp shallower | 0.19–0.53 | <0.01 |

In Global Growth, for example, the benchmark fell 45% peak to trough. With T2 the fall was 8%, T4b 14%,
T1 27%.

## 3. How much this proves

- **One crash dominates these five years**, as the pre-registration warned. A pass shows that these
  strategies protect in a 2008-style crash; round 1 showed that the same kind of protection costs
  return in calmer years (2010–2026). Both are true.
- **No strategy clears the deflated Sharpe bar** (0.95) once all 34 tests across both rounds are
  counted. T3's Ledoit–Wolf p-value is tiny because it is 80% benchmark, so even a small difference is
  measured precisely; the difference itself is small.
- **Round 1's plain trend filter (S4) also did very well here** (Sharpe 0.86–0.92) but it failed
  round 1, so it is not a candidate. Its round-2 successor T2 is.
- **SA versions have no untouched history**; they are judged only live, after 24 months.

## 4. What happens next

As pre-registered, the six live portfolios keep running the benchmark. All five round-2 strategies
paper-trade as shadow portfolios on all six portfolios from go-live. After 12 months live, any that
beat the benchmark's average Sharpe in the global group without a drawdown more than 5 points deeper
take over the global portfolios (an equal blend if several qualify). The SA review is after 24 months.

Built with AI assistance (Claude).
