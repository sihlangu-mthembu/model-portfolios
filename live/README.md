# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-09**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio           | Book                                                  | Value      | Return since start   | Worst drawdown   |
|:--------------------|:------------------------------------------------------|:-----------|:---------------------|:-----------------|
| SA Conservative     | Official (benchmark)                                  | R1,000,656 | +0.07%               | -0.31%           |
| SA Conservative     | Shadow S8: AI news signal                             | R1,000,673 | +0.07%               | -0.30%           |
| SA Conservative     | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,001,688 | +0.17%               | -0.27%           |
| SA Conservative     | Shadow T2: Growth-asset trend overlay with a buffer   | R1,000,656 | +0.07%               | -0.31%           |
| SA Conservative     | Shadow T3: Core and satellite                         | R1,000,392 | +0.04%               | -0.27%           |
| SA Conservative     | Shadow T4a: Low-cost risk parity                      | R999,242   | -0.08%               | -0.31%           |
| SA Conservative     | Shadow T4b: Low-cost dual momentum                    | R998,314   | -0.17%               | -0.23%           |
| SA Balanced         | Official (benchmark)                                  | R998,913   | -0.11%               | -0.45%           |
| SA Balanced         | Shadow S8: AI news signal                             | R998,891   | -0.11%               | -0.44%           |
| SA Balanced         | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,000,927 | +0.09%               | -0.35%           |
| SA Balanced         | Shadow T2: Growth-asset trend overlay with a buffer   | R998,913   | -0.11%               | -0.45%           |
| SA Balanced         | Shadow T3: Core and satellite                         | R998,758   | -0.12%               | -0.41%           |
| SA Balanced         | Shadow T4a: Low-cost risk parity                      | R998,563   | -0.14%               | -0.37%           |
| SA Balanced         | Shadow T4b: Low-cost dual momentum                    | R998,025   | -0.20%               | -0.26%           |
| SA Growth           | Official (benchmark)                                  | R998,037   | -0.20%               | -0.51%           |
| SA Growth           | Shadow S8: AI news signal                             | R998,002   | -0.20%               | -0.50%           |
| SA Growth           | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,000,673 | +0.07%               | -0.39%           |
| SA Growth           | Shadow T2: Growth-asset trend overlay with a buffer   | R998,037   | -0.20%               | -0.51%           |
| SA Growth           | Shadow T3: Core and satellite                         | R997,951   | -0.20%               | -0.47%           |
| SA Growth           | Shadow T4a: Low-cost risk parity                      | R999,215   | -0.08%               | -0.39%           |
| SA Growth           | Shadow T4b: Low-cost dual momentum                    | R998,940   | -0.11%               | -0.17%           |
| Global Conservative | Official (benchmark)                                  | US$100,412 | +0.41%               | -0.11%           |
| Global Conservative | Shadow S8: AI news signal                             | US$100,355 | +0.35%               | -0.10%           |
| Global Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | US$100,492 | +0.49%               | -0.05%           |
| Global Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,175 | +0.17%               | -0.03%           |
| Global Conservative | Shadow T3: Core and satellite                         | US$100,338 | +0.34%               | -0.08%           |
| Global Conservative | Shadow T4a: Low-cost risk parity                      | US$100,369 | +0.37%               | -0.05%           |
| Global Conservative | Shadow T4b: Low-cost dual momentum                    | US$99,993  | -0.01%               | -0.13%           |
| Global Balanced     | Official (benchmark)                                  | US$100,437 | +0.44%               | -0.28%           |
| Global Balanced     | Shadow S8: AI news signal                             | US$100,387 | +0.39%               | -0.27%           |
| Global Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | US$100,591 | +0.59%               | -0.07%           |
| Global Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,189 | +0.19%               | -0.03%           |
| Global Balanced     | Shadow T3: Core and satellite                         | US$100,361 | +0.36%               | -0.22%           |
| Global Balanced     | Shadow T4a: Low-cost risk parity                      | US$100,478 | +0.48%               | -0.09%           |
| Global Balanced     | Shadow T4b: Low-cost dual momentum                    | US$99,949  | -0.05%               | -0.38%           |
| Global Growth       | Official (benchmark)                                  | US$100,518 | +0.52%               | -0.34%           |
| Global Growth       | Shadow S8: AI news signal                             | US$100,459 | +0.46%               | -0.33%           |
| Global Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | US$100,733 | +0.73%               | -0.06%           |
| Global Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,111 | +0.11%               | -0.01%           |
| Global Growth       | Shadow T3: Core and satellite                         | US$100,426 | +0.43%               | -0.26%           |
| Global Growth       | Shadow T4a: Low-cost risk parity                      | US$100,511 | +0.51%               | -0.15%           |
| Global Growth       | Shadow T4b: Low-cost dual momentum                    | US$99,949  | -0.05%               | -0.38%           |

## Official holdings now

- **SA Conservative:** sa_equity 22.0%, sa_property 5.0%, sa_govt_bonds 33.1%, sa_ilb 10.0%, sa_cash 15.0%, sa_gold 5.1%, gl_equity 9.9%
- **SA Balanced:** sa_equity 35.0%, sa_property 5.0%, sa_govt_bonds 18.1%, sa_ilb 5.0%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 21.9%, ust_mid 5.0%
- **SA Growth:** sa_equity 42.0%, sa_property 5.0%, sa_govt_bonds 8.0%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 29.8%, ust_mid 5.0%
- **Global Conservative:** gl_equity 24.8%, ust_short 24.9%, ust_mid 20.0%, us_tips 10.0%, us_ig 10.0%, gl_gold 5.1%, bitcoin 2.2%, us_cash 3.0%
- **Global Balanced:** gl_equity 47.7%, ust_mid 15.0%, ust_long 7.0%, us_tips 5.0%, us_ig 8.0%, us_hy 3.0%, gl_property 5.0%, gl_gold 4.0%, gl_commodities 2.0%, bitcoin 3.4%
- **Global Growth:** gl_equity 66.5%, ust_mid 8.0%, ust_long 5.0%, us_hy 3.0%, gl_property 7.0%, gl_gold 3.0%, gl_commodities 2.0%, bitcoin 5.6%

## Latest official trades

| date       | book               | sleeve         |   from |   to | reason    |
|:-----------|:-------------------|:---------------|-------:|-----:|:----------|
| 2026-12-04 | gl_growth:official | gl_equity      |      0 | 0.67 | inception |
| 2026-12-04 | gl_growth:official | ust_mid        |      0 | 0.08 | inception |
| 2026-12-04 | gl_growth:official | ust_long       |      0 | 0.05 | inception |
| 2026-12-04 | gl_growth:official | us_hy          |      0 | 0.03 | inception |
| 2026-12-04 | gl_growth:official | gl_property    |      0 | 0.07 | inception |
| 2026-12-04 | gl_growth:official | gl_gold        |      0 | 0.03 | inception |
| 2026-12-04 | gl_growth:official | gl_commodities |      0 | 0.02 | inception |
| 2026-12-04 | gl_growth:official | bitcoin        |      0 | 0.05 | inception |
| 2026-12-04 | sa_cons:official   | sa_equity      |      0 | 0.22 | inception |
| 2026-12-04 | sa_cons:official   | sa_property    |      0 | 0.05 | inception |
| 2026-12-04 | sa_cons:official   | sa_govt_bonds  |      0 | 0.33 | inception |
| 2026-12-04 | sa_cons:official   | sa_ilb         |      0 | 0.1  | inception |
| 2026-12-04 | sa_cons:official   | sa_cash        |      0 | 0.15 | inception |
| 2026-12-04 | sa_cons:official   | sa_gold        |      0 | 0.05 | inception |
| 2026-12-04 | sa_cons:official   | gl_equity      |      0 | 0.1  | inception |
| 2026-12-04 | sa_bal:official    | sa_equity      |      0 | 0.35 | inception |
| 2026-12-04 | sa_bal:official    | sa_property    |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | sa_govt_bonds  |      0 | 0.18 | inception |
| 2026-12-04 | sa_bal:official    | sa_ilb         |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | sa_cash        |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | sa_gold        |      0 | 0.05 | inception |
| 2026-12-04 | sa_bal:official    | gl_equity      |      0 | 0.22 | inception |
| 2026-12-04 | sa_bal:official    | ust_mid        |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | sa_equity      |      0 | 0.42 | inception |
| 2026-12-04 | sa_growth:official | sa_property    |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | sa_govt_bonds  |      0 | 0.08 | inception |
| 2026-12-04 | sa_growth:official | sa_cash        |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | sa_gold        |      0 | 0.05 | inception |
| 2026-12-04 | sa_growth:official | gl_equity      |      0 | 0.3  | inception |
| 2026-12-04 | sa_growth:official | ust_mid        |      0 | 0.05 | inception |

Shadow settings: T1 = T1[threshold_pp=2.5,destination=bonds]; T2 = T2[buffer_pct=0]; T3 = T3[satellite=trend10]; T4a = T4a[band_pp=3]; T4b = T4b[band_pp=3].

Built with AI assistance (Claude).
