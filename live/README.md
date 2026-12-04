# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-04**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio       | Book                                                  | Value    | Return since start   | Worst drawdown   |
|:----------------|:------------------------------------------------------|:---------|:---------------------|:-----------------|
| SA Conservative | Official (benchmark)                                  | R997,200 | -0.28%               | -0.28%           |
| SA Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | R997,325 | -0.27%               | -0.27%           |
| SA Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | R997,200 | -0.28%               | -0.28%           |
| SA Conservative | Shadow T3: Core and satellite                         | R997,590 | -0.24%               | -0.24%           |
| SA Conservative | Shadow T4a: Low-cost risk parity                      | R996,948 | -0.31%               | -0.31%           |
| SA Conservative | Shadow T4b: Low-cost dual momentum                    | R998,555 | -0.14%               | -0.14%           |
| SA Balanced     | Official (benchmark)                                  | R996,475 | -0.35%               | -0.35%           |
| SA Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | R996,750 | -0.32%               | -0.32%           |
| SA Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | R996,475 | -0.35%               | -0.35%           |
| SA Balanced     | Shadow T3: Core and satellite                         | R996,853 | -0.31%               | -0.31%           |
| SA Balanced     | Shadow T4a: Low-cost risk parity                      | R996,332 | -0.37%               | -0.37%           |
| SA Balanced     | Shadow T4b: Low-cost dual momentum                    | R998,385 | -0.16%               | -0.16%           |
| SA Growth       | Official (benchmark)                                  | R996,275 | -0.37%               | -0.37%           |
| SA Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | R996,650 | -0.33%               | -0.33%           |
| SA Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | R996,275 | -0.37%               | -0.37%           |
| SA Growth       | Shadow T3: Core and satellite                         | R996,635 | -0.34%               | -0.34%           |
| SA Growth       | Shadow T4a: Low-cost risk parity                      | R996,106 | -0.39%               | -0.39%           |
| SA Growth       | Shadow T4b: Low-cost dual momentum                    | R998,955 | -0.10%               | -0.10%           |

## Official holdings now

- **SA Conservative:** sa_equity 22.0%, sa_property 5.0%, sa_govt_bonds 33.0%, sa_ilb 10.0%, sa_cash 15.0%, sa_gold 5.0%, gl_equity 10.0%
- **SA Balanced:** sa_equity 35.0%, sa_property 5.0%, sa_govt_bonds 18.0%, sa_ilb 5.0%, sa_cash 5.0%, sa_gold 5.0%, gl_equity 22.0%, ust_mid 5.0%
- **SA Growth:** sa_equity 42.0%, sa_property 5.0%, sa_govt_bonds 8.0%, sa_cash 5.0%, sa_gold 5.0%, gl_equity 30.0%, ust_mid 5.0%

## Latest official trades

| date       | book               | sleeve        |   from |   to | reason    |
|:-----------|:-------------------|:--------------|-------:|-----:|:----------|
| 2026-12-04 | sa_cons:official   | sa_equity     |      0 | 0.22 | inception |
| 2026-12-04 | sa_cons:official   | sa_property   |      0 | 0.05 | inception |
| 2026-12-04 | sa_cons:official   | sa_govt_bonds |      0 | 0.33 | inception |
| 2026-12-04 | sa_cons:official   | sa_ilb        |      0 | 0.1  | inception |
| 2026-12-04 | sa_cons:official   | sa_cash       |      0 | 0.15 | inception |
| 2026-12-04 | sa_cons:official   | sa_gold       |      0 | 0.05 | inception |
| 2026-12-04 | sa_cons:official   | gl_equity     |      0 | 0.1  | inception |
| 2026-12-04 | sa_bal:official    | sa_equity     |      0 | 0.35 | inception |
| 2026-12-04 | sa_bal:official    | sa_property   |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | sa_govt_bonds |      0 | 0.18 | inception |
| 2026-12-04 | sa_bal:official    | sa_ilb        |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | sa_cash       |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | sa_gold       |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | gl_equity     |      0 | 0.22 | inception |
| 2026-12-04 | sa_bal:official    | ust_mid       |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | sa_equity     |      0 | 0.42 | inception |
| 2026-12-04 | sa_growth:official | sa_property   |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | sa_govt_bonds |      0 | 0.08 | inception |
| 2026-12-04 | sa_growth:official | sa_cash       |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | sa_gold       |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | gl_equity     |      0 | 0.3  | inception |
| 2026-12-04 | sa_growth:official | ust_mid       |      0 | 0.05 | inception |

Shadow settings: T1 = T1[threshold_pp=2.5,destination=bonds]; T2 = T2[buffer_pct=0]; T3 = T3[satellite=trend10]; T4a = T4a[band_pp=3]; T4b = T4b[band_pp=3].

Built with AI assistance (Claude).
