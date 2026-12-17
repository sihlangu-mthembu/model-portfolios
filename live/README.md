# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-17**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio           | Book                                                  | Value      | Return since start   | Worst drawdown   |
|:--------------------|:------------------------------------------------------|:-----------|:---------------------|:-----------------|
| SA Conservative     | Official (benchmark)                                  | R1,000,271 | +0.03%               | -0.74%           |
| SA Conservative     | Shadow S8: AI news signal                             | R997,943   | -0.21%               | -0.83%           |
| SA Conservative     | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,007,077 | +0.71%               | -0.47%           |
| SA Conservative     | Shadow T2: Growth-asset trend overlay with a buffer   | R1,000,271 | +0.03%               | -0.74%           |
| SA Conservative     | Shadow T3: Core and satellite                         | R1,000,416 | +0.04%               | -0.64%           |
| SA Conservative     | Shadow T4a: Low-cost risk parity                      | R998,904   | -0.11%               | -1.08%           |
| SA Conservative     | Shadow T4b: Low-cost dual momentum                    | R999,918   | -0.01%               | -0.76%           |
| SA Balanced         | Official (benchmark)                                  | R993,463   | -0.65%               | -1.78%           |
| SA Balanced         | Shadow S8: AI news signal                             | R991,108   | -0.89%               | -1.80%           |
| SA Balanced         | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,005,123 | +0.51%               | -0.68%           |
| SA Balanced         | Shadow T2: Growth-asset trend overlay with a buffer   | R993,463   | -0.65%               | -1.78%           |
| SA Balanced         | Shadow T3: Core and satellite                         | R994,963   | -0.50%               | -1.57%           |
| SA Balanced         | Shadow T4a: Low-cost risk parity                      | R1,000,949 | +0.09%               | -1.04%           |
| SA Balanced         | Shadow T4b: Low-cost dual momentum                    | R999,610   | -0.04%               | -0.86%           |
| SA Growth           | Official (benchmark)                                  | R989,075   | -1.09%               | -2.50%           |
| SA Growth           | Shadow S8: AI news signal                             | R986,753   | -1.32%               | -2.51%           |
| SA Growth           | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,003,561 | +0.36%               | -0.83%           |
| SA Growth           | Shadow T2: Growth-asset trend overlay with a buffer   | R989,075   | -1.09%               | -2.50%           |
| SA Growth           | Shadow T3: Core and satellite                         | R991,376   | -0.86%               | -2.21%           |
| SA Growth           | Shadow T4a: Low-cost risk parity                      | R1,002,236 | +0.22%               | -1.21%           |
| SA Growth           | Shadow T4b: Low-cost dual momentum                    | R1,000,860 | +0.09%               | -0.70%           |
| Global Conservative | Official (benchmark)                                  | US$99,494  | -0.51%               | -1.48%           |
| Global Conservative | Shadow S8: AI news signal                             | US$99,475  | -0.53%               | -1.35%           |
| Global Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,815  | -0.18%               | -0.82%           |
| Global Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,173 | +0.17%               | -0.36%           |
| Global Conservative | Shadow T3: Core and satellite                         | US$99,622  | -0.38%               | -1.16%           |
| Global Conservative | Shadow T4a: Low-cost risk parity                      | US$99,997  | -0.00%               | -0.37%           |
| Global Conservative | Shadow T4b: Low-cost dual momentum                    | US$99,672  | -0.33%               | -1.01%           |
| Global Balanced     | Official (benchmark)                                  | US$98,878  | -1.12%               | -3.01%           |
| Global Balanced     | Shadow S8: AI news signal                             | US$98,877  | -1.12%               | -2.92%           |
| Global Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,495  | -0.50%               | -1.60%           |
| Global Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,165 | +0.17%               | -0.37%           |
| Global Balanced     | Shadow T3: Core and satellite                         | US$99,132  | -0.87%               | -2.39%           |
| Global Balanced     | Shadow T4a: Low-cost risk parity                      | US$99,780  | -0.22%               | -0.89%           |
| Global Balanced     | Shadow T4b: Low-cost dual momentum                    | US$99,235  | -0.77%               | -2.00%           |
| Global Growth       | Official (benchmark)                                  | US$98,461  | -1.54%               | -4.43%           |
| Global Growth       | Shadow S8: AI news signal                             | US$98,451  | -1.55%               | -4.32%           |
| Global Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,322  | -0.68%               | -2.29%           |
| Global Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,152 | +0.15%               | -0.18%           |
| Global Growth       | Shadow T3: Core and satellite                         | US$98,798  | -1.20%               | -3.53%           |
| Global Growth       | Shadow T4a: Low-cost risk parity                      | US$99,551  | -0.45%               | -1.40%           |
| Global Growth       | Shadow T4b: Low-cost dual momentum                    | US$99,235  | -0.77%               | -2.00%           |

## Official holdings now

- **SA Conservative:** sa_equity 21.4%, sa_property 5.0%, sa_govt_bonds 33.7%, sa_ilb 10.0%, sa_cash 15.0%, sa_gold 5.0%, gl_equity 10.0%
- **SA Balanced:** sa_equity 34.2%, sa_property 5.0%, sa_govt_bonds 18.5%, sa_ilb 5.0%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 22.0%, ust_mid 5.1%
- **SA Growth:** sa_equity 41.2%, sa_property 5.0%, sa_govt_bonds 8.3%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 30.2%, ust_mid 5.1%
- **Global Conservative:** gl_equity 24.5%, ust_short 25.2%, ust_mid 20.2%, us_tips 10.1%, us_ig 10.1%, gl_gold 4.9%, bitcoin 2.1%, us_cash 3.0%
- **Global Balanced:** gl_equity 47.4%, ust_mid 15.2%, ust_long 7.1%, us_tips 5.1%, us_ig 8.1%, us_hy 3.0%, gl_property 5.0%, gl_gold 4.0%, gl_commodities 2.0%, bitcoin 3.1%
- **Global Growth:** gl_equity 66.5%, ust_mid 8.1%, ust_long 5.1%, us_hy 3.0%, gl_property 7.1%, gl_gold 3.0%, gl_commodities 2.0%, bitcoin 5.2%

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
