# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-16**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio           | Book                                                  | Value      | Return since start   | Worst drawdown   |
|:--------------------|:------------------------------------------------------|:-----------|:---------------------|:-----------------|
| SA Conservative     | Official (benchmark)                                  | R996,304   | -0.37%               | -0.74%           |
| SA Conservative     | Shadow S8: AI news signal                             | R995,896   | -0.41%               | -0.83%           |
| SA Conservative     | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,004,521 | +0.45%               | -0.47%           |
| SA Conservative     | Shadow T2: Growth-asset trend overlay with a buffer   | R996,304   | -0.37%               | -0.74%           |
| SA Conservative     | Shadow T3: Core and satellite                         | R996,367   | -0.36%               | -0.64%           |
| SA Conservative     | Shadow T4a: Low-cost risk parity                      | R990,419   | -0.96%               | -1.08%           |
| SA Conservative     | Shadow T4b: Low-cost dual momentum                    | R992,753   | -0.72%               | -0.76%           |
| SA Balanced         | Official (benchmark)                                  | R985,791   | -1.42%               | -1.78%           |
| SA Balanced         | Shadow S8: AI news signal                             | R985,261   | -1.47%               | -1.80%           |
| SA Balanced         | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,000,864 | +0.09%               | -0.68%           |
| SA Balanced         | Shadow T2: Growth-asset trend overlay with a buffer   | R985,791   | -1.42%               | -1.78%           |
| SA Balanced         | Shadow T3: Core and satellite                         | R987,084   | -1.29%               | -1.57%           |
| SA Balanced         | Shadow T4a: Low-cost risk parity                      | R993,697   | -0.63%               | -1.04%           |
| SA Balanced         | Shadow T4b: Low-cost dual momentum                    | R991,649   | -0.84%               | -0.86%           |
| SA Growth           | Official (benchmark)                                  | R978,656   | -2.13%               | -2.50%           |
| SA Growth           | Shadow S8: AI news signal                             | R978,159   | -2.18%               | -2.51%           |
| SA Growth           | Shadow T1: Hybrid demon rebalancer with a crash brake | R997,927   | -0.21%               | -0.83%           |
| SA Growth           | Shadow T2: Growth-asset trend overlay with a buffer   | R978,656   | -2.13%               | -2.50%           |
| SA Growth           | Shadow T3: Core and satellite                         | R980,679   | -1.93%               | -2.21%           |
| SA Growth           | Shadow T4a: Low-cost risk parity                      | R993,260   | -0.67%               | -1.21%           |
| SA Growth           | Shadow T4b: Low-cost dual momentum                    | R993,018   | -0.70%               | -0.70%           |
| Global Conservative | Official (benchmark)                                  | US$98,923  | -1.08%               | -1.48%           |
| Global Conservative | Shadow S8: AI news signal                             | US$99,001  | -1.00%               | -1.35%           |
| Global Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,663  | -0.34%               | -0.82%           |
| Global Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,403 | +0.40%               | -0.13%           |
| Global Conservative | Shadow T3: Core and satellite                         | US$99,173  | -0.83%               | -1.16%           |
| Global Conservative | Shadow T4a: Low-cost risk parity                      | US$99,996  | -0.00%               | -0.37%           |
| Global Conservative | Shadow T4b: Low-cost dual momentum                    | US$99,145  | -0.85%               | -1.01%           |
| Global Balanced     | Official (benchmark)                                  | US$97,561  | -2.44%               | -3.01%           |
| Global Balanced     | Shadow S8: AI news signal                             | US$97,620  | -2.38%               | -2.92%           |
| Global Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | US$98,981  | -1.02%               | -1.60%           |
| Global Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,385 | +0.39%               | -0.15%           |
| Global Balanced     | Shadow T3: Core and satellite                         | US$98,075  | -1.92%               | -2.39%           |
| Global Balanced     | Shadow T4a: Low-cost risk parity                      | US$99,580  | -0.42%               | -0.89%           |
| Global Balanced     | Shadow T4b: Low-cost dual momentum                    | US$98,305  | -1.70%               | -2.00%           |
| Global Growth       | Official (benchmark)                                  | US$96,441  | -3.56%               | -4.43%           |
| Global Growth       | Shadow S8: AI news signal                             | US$96,509  | -3.49%               | -4.32%           |
| Global Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | US$98,424  | -1.58%               | -2.29%           |
| Global Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,262 | +0.26%               | -0.07%           |
| Global Growth       | Shadow T3: Core and satellite                         | US$97,180  | -2.82%               | -3.53%           |
| Global Growth       | Shadow T4a: Low-cost risk parity                      | US$99,099  | -0.90%               | -1.40%           |
| Global Growth       | Shadow T4b: Low-cost dual momentum                    | US$98,305  | -1.70%               | -2.00%           |

## Official holdings now

- **SA Conservative:** sa_equity 21.5%, sa_property 5.0%, sa_govt_bonds 33.8%, sa_ilb 10.0%, sa_cash 15.0%, sa_gold 5.0%, gl_equity 9.6%
- **SA Balanced:** sa_equity 34.6%, sa_property 5.0%, sa_govt_bonds 18.6%, sa_ilb 5.0%, sa_cash 5.1%, sa_gold 5.1%, gl_equity 21.3%, ust_mid 5.2%
- **SA Growth:** sa_equity 41.8%, sa_property 5.1%, sa_govt_bonds 8.3%, sa_cash 5.1%, sa_gold 5.1%, gl_equity 29.3%, ust_mid 5.2%
- **Global Conservative:** gl_equity 24.0%, ust_short 25.3%, ust_mid 20.4%, us_tips 10.2%, us_ig 10.1%, gl_gold 4.9%, bitcoin 2.0%, us_cash 3.0%
- **Global Balanced:** gl_equity 46.8%, ust_mid 15.5%, ust_long 7.3%, us_tips 5.2%, us_ig 8.2%, us_hy 3.1%, gl_property 5.0%, gl_gold 4.0%, gl_commodities 2.0%, bitcoin 3.1%
- **Global Growth:** gl_equity 66.0%, ust_mid 8.4%, ust_long 5.3%, us_hy 3.1%, gl_property 7.1%, gl_gold 3.0%, gl_commodities 2.0%, bitcoin 5.1%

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
