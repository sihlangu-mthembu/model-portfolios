# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-10**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio           | Book                                                  | Value      | Return since start   | Worst drawdown   |
|:--------------------|:------------------------------------------------------|:-----------|:---------------------|:-----------------|
| SA Conservative     | Official (benchmark)                                  | R1,003,460 | +0.35%               | -0.31%           |
| SA Conservative     | Shadow S8: AI news signal                             | R1,003,127 | +0.31%               | -0.30%           |
| SA Conservative     | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,003,433 | +0.34%               | -0.27%           |
| SA Conservative     | Shadow T2: Growth-asset trend overlay with a buffer   | R1,003,460 | +0.35%               | -0.31%           |
| SA Conservative     | Shadow T3: Core and satellite                         | R1,002,739 | +0.27%               | -0.27%           |
| SA Conservative     | Shadow T4a: Low-cost risk parity                      | R1,001,214 | +0.12%               | -0.31%           |
| SA Conservative     | Shadow T4b: Low-cost dual momentum                    | R999,059   | -0.09%               | -0.23%           |
| SA Balanced         | Official (benchmark)                                  | R1,003,669 | +0.37%               | -0.45%           |
| SA Balanced         | Shadow S8: AI news signal                             | R1,003,289 | +0.33%               | -0.44%           |
| SA Balanced         | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,003,890 | +0.39%               | -0.35%           |
| SA Balanced         | Shadow T2: Growth-asset trend overlay with a buffer   | R1,003,669 | +0.37%               | -0.45%           |
| SA Balanced         | Shadow T3: Core and satellite                         | R1,002,855 | +0.29%               | -0.41%           |
| SA Balanced         | Shadow T4a: Low-cost risk parity                      | R1,001,366 | +0.14%               | -0.37%           |
| SA Balanced         | Shadow T4b: Low-cost dual momentum                    | R998,834   | -0.12%               | -0.26%           |
| SA Growth           | Official (benchmark)                                  | R1,003,744 | +0.37%               | -0.51%           |
| SA Growth           | Shadow S8: AI news signal                             | R1,003,341 | +0.33%               | -0.50%           |
| SA Growth           | Shadow T1: Hybrid demon rebalancer with a crash brake | R1,004,164 | +0.42%               | -0.39%           |
| SA Growth           | Shadow T2: Growth-asset trend overlay with a buffer   | R1,003,744 | +0.37%               | -0.51%           |
| SA Growth           | Shadow T3: Core and satellite                         | R1,002,892 | +0.29%               | -0.47%           |
| SA Growth           | Shadow T4a: Low-cost risk parity                      | R1,003,063 | +0.31%               | -0.39%           |
| SA Growth           | Shadow T4b: Low-cost dual momentum                    | R999,985   | -0.00%               | -0.17%           |
| Global Conservative | Official (benchmark)                                  | US$99,402  | -0.60%               | -1.01%           |
| Global Conservative | Shadow S8: AI news signal                             | US$99,384  | -0.62%               | -0.97%           |
| Global Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,900  | -0.10%               | -0.59%           |
| Global Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,277 | +0.28%               | -0.03%           |
| Global Conservative | Shadow T3: Core and satellite                         | US$99,534  | -0.47%               | -0.80%           |
| Global Conservative | Shadow T4a: Low-cost risk parity                      | US$100,082 | +0.08%               | -0.29%           |
| Global Conservative | Shadow T4b: Low-cost dual momentum                    | US$99,408  | -0.59%               | -0.59%           |
| Global Balanced     | Official (benchmark)                                  | US$98,544  | -1.46%               | -1.89%           |
| Global Balanced     | Shadow S8: AI news signal                             | US$98,514  | -1.49%               | -1.87%           |
| Global Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,501  | -0.50%               | -1.08%           |
| Global Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,298 | +0.30%               | -0.03%           |
| Global Balanced     | Shadow T3: Core and satellite                         | US$98,848  | -1.15%               | -1.51%           |
| Global Balanced     | Shadow T4a: Low-cost risk parity                      | US$99,829  | -0.17%               | -0.65%           |
| Global Balanced     | Shadow T4b: Low-cost dual momentum                    | US$99,061  | -0.94%               | -0.94%           |
| Global Growth       | Official (benchmark)                                  | US$97,858  | -2.14%               | -2.65%           |
| Global Growth       | Shadow S8: AI news signal                             | US$97,825  | -2.18%               | -2.62%           |
| Global Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,194  | -0.81%               | -1.53%           |
| Global Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | US$100,174 | +0.17%               | -0.01%           |
| Global Growth       | Shadow T3: Core and satellite                         | US$98,299  | -1.70%               | -2.12%           |
| Global Growth       | Shadow T4a: Low-cost risk parity                      | US$99,447  | -0.55%               | -1.06%           |
| Global Growth       | Shadow T4b: Low-cost dual momentum                    | US$99,061  | -0.94%               | -0.94%           |

## Official holdings now

- **SA Conservative:** sa_equity 22.1%, sa_property 5.0%, sa_govt_bonds 33.0%, sa_ilb 9.9%, sa_cash 14.9%, sa_gold 5.1%, gl_equity 10.0%
- **SA Balanced:** sa_equity 35.2%, sa_property 5.0%, sa_govt_bonds 18.0%, sa_ilb 5.0%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 21.9%, ust_mid 5.0%
- **SA Growth:** sa_equity 42.2%, sa_property 5.0%, sa_govt_bonds 8.0%, sa_cash 5.0%, sa_gold 5.1%, gl_equity 29.8%, ust_mid 5.0%
- **Global Conservative:** gl_equity 24.3%, ust_short 25.2%, ust_mid 20.3%, us_tips 10.1%, us_ig 10.1%, gl_gold 4.9%, bitcoin 2.1%, us_cash 3.0%
- **Global Balanced:** gl_equity 47.1%, ust_mid 15.3%, ust_long 7.2%, us_tips 5.1%, us_ig 8.2%, us_hy 3.0%, gl_property 5.0%, gl_gold 4.0%, gl_commodities 2.0%, bitcoin 3.2%
- **Global Growth:** gl_equity 66.2%, ust_mid 8.2%, ust_long 5.2%, us_hy 3.0%, gl_property 7.0%, gl_gold 3.0%, gl_commodities 2.0%, bitcoin 5.4%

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
