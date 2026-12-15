# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-14**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio           | Book                                                  | Value      | Return since start   | Worst drawdown   |
|:--------------------|:------------------------------------------------------|:-----------|:---------------------|:-----------------|
| SA Conservative     | Official (benchmark)                                  | R998,954   | -0.10%               | -0.74%           |
| SA Conservative     | Shadow S8: AI news signal                             | R998,567   | -0.14%               | -0.83%           |
| SA Conservative     | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,006,112 | +0.61%               | -0.47%           |
| SA Conservative     | Shadow T2: Growth-asset trend overlay with a buffer   | R998,954   | -0.10%               | -0.74%           |
| SA Conservative     | Shadow T3: Core and satellite                         | R998,546   | -0.15%               | -0.63%           |
| SA Conservative     | Shadow T4a: Low-cost risk parity                      | R992,933   | -0.71%               | -1.05%           |
| SA Conservative     | Shadow T4b: Low-cost dual momentum                    | R993,384   | -0.66%               | -0.76%           |
| SA Balanced         | Official (benchmark)                                  | R989,324   | -1.07%               | -1.43%           |
| SA Balanced         | Shadow S8: AI news signal                             | R988,868   | -1.11%               | -1.44%           |
| SA Balanced         | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,002,609 | +0.26%               | -0.68%           |
| SA Balanced         | Shadow T2: Growth-asset trend overlay with a buffer   | R989,324   | -1.07%               | -1.43%           |
| SA Balanced         | Shadow T3: Core and satellite                         | R989,937   | -1.01%               | -1.29%           |
| SA Balanced         | Shadow T4a: Low-cost risk parity                      | R994,661   | -0.53%               | -1.04%           |
| SA Balanced         | Shadow T4b: Low-cost dual momentum                    | R992,378   | -0.76%               | -0.86%           |
| SA Growth           | Official (benchmark)                                  | R982,974   | -1.70%               | -2.07%           |
| SA Growth           | Shadow S8: AI news signal                             | R982,514   | -1.75%               | -2.08%           |
| SA Growth           | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,000,039 | +0.00%               | -0.83%           |
| SA Growth           | Shadow T2: Growth-asset trend overlay with a buffer   | R982,974   | -1.70%               | -2.07%           |
| SA Growth           | Shadow T3: Core and satellite                         | R984,207   | -1.58%               | -1.86%           |
| SA Growth           | Shadow T4a: Low-cost risk parity                      | R994,220   | -0.58%               | -1.21%           |
| SA Growth           | Shadow T4b: Low-cost dual momentum                    | R993,512   | -0.65%               | -0.66%           |
| Global Conservative | Official (benchmark)                                  | US$99,253  | -0.75%               | -1.15%           |
| Global Conservative | Shadow S8: AI news signal                             | US$99,308  | -0.69%               | -1.04%           |
| Global Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,931  | -0.07%               | -0.59%           |
| Global Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,489 | +0.49%               | -0.03%           |
| Global Conservative | Shadow T3: Core and satellite                         | US$99,430  | -0.57%               | -0.91%           |
| Global Conservative | Shadow T4a: Low-cost risk parity                      | US$100,148 | +0.15%               | -0.29%           |
| Global Conservative | Shadow T4b: Low-cost dual momentum                    | US$99,274  | -0.73%               | -0.73%           |
| Global Balanced     | Official (benchmark)                                  | US$98,160  | -1.84%               | -2.27%           |
| Global Balanced     | Shadow S8: AI news signal                             | US$98,199  | -1.80%               | -2.18%           |
| Global Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,463  | -0.54%               | -1.12%           |
| Global Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,509 | +0.51%               | -0.03%           |
| Global Balanced     | Shadow T3: Core and satellite                         | US$98,551  | -1.45%               | -1.80%           |
| Global Balanced     | Shadow T4a: Low-cost risk parity                      | US$99,905  | -0.10%               | -0.65%           |
| Global Balanced     | Shadow T4b: Low-cost dual momentum                    | US$98,369  | -1.63%               | -1.63%           |
| Global Growth       | Official (benchmark)                                  | US$97,167  | -2.83%               | -3.33%           |
| Global Growth       | Shadow S8: AI news signal                             | US$97,216  | -2.78%               | -3.23%           |
| Global Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | US$98,986  | -1.01%               | -1.74%           |
| Global Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,307 | +0.31%               | -0.01%           |
| Global Growth       | Shadow T3: Core and satellite                         | US$97,756  | -2.24%               | -2.66%           |
| Global Growth       | Shadow T4a: Low-cost risk parity                      | US$99,451  | -0.55%               | -1.06%           |
| Global Growth       | Shadow T4b: Low-cost dual momentum                    | US$98,369  | -1.63%               | -1.63%           |

## Official holdings now

- **SA Conservative:** sa_equity 21.7%, sa_property 5.0%, sa_govt_bonds 33.7%, sa_ilb 10.0%, sa_cash 15.0%, sa_gold 5.0%, gl_equity 9.6%
- **SA Balanced:** sa_equity 34.8%, sa_property 5.1%, sa_govt_bonds 18.6%, sa_ilb 5.0%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 21.3%, ust_mid 5.1%
- **SA Growth:** sa_equity 42.0%, sa_property 5.1%, sa_govt_bonds 8.3%, sa_cash 5.1%, sa_gold 5.1%, gl_equity 29.3%, ust_mid 5.2%
- **Global Conservative:** gl_equity 24.1%, ust_short 25.2%, ust_mid 20.4%, us_tips 10.2%, us_ig 10.1%, gl_gold 4.9%, bitcoin 2.0%, us_cash 3.0%
- **Global Balanced:** gl_equity 46.8%, ust_mid 15.5%, ust_long 7.3%, us_tips 5.1%, us_ig 8.2%, us_hy 3.0%, gl_property 5.0%, gl_gold 3.9%, gl_commodities 2.0%, bitcoin 3.1%
- **Global Growth:** gl_equity 66.0%, ust_mid 8.3%, ust_long 5.3%, us_hy 3.1%, gl_property 7.1%, gl_gold 3.0%, gl_commodities 2.0%, bitcoin 5.2%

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
