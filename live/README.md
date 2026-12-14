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
| SA Conservative     | Official (benchmark)                                  | R996,050   | -0.40%               | -0.74%           |
| SA Conservative     | Shadow S8: AI news signal                             | R994,766   | -0.52%               | -0.83%           |
| SA Conservative     | Shadow T1: Hybrid demon rebalancer with a crash brake | R998,727   | -0.13%               | -0.47%           |
| SA Conservative     | Shadow T2: Growth-asset trend overlay with a buffer   | R996,050   | -0.40%               | -0.74%           |
| SA Conservative     | Shadow T3: Core and satellite                         | R996,467   | -0.35%               | -0.63%           |
| SA Conservative     | Shadow T4a: Low-cost risk parity                      | R993,427   | -0.66%               | -1.05%           |
| SA Conservative     | Shadow T4b: Low-cost dual momentum                    | R995,884   | -0.41%               | -0.76%           |
| SA Balanced         | Official (benchmark)                                  | R992,982   | -0.70%               | -1.25%           |
| SA Balanced         | Shadow S8: AI news signal                             | R991,621   | -0.84%               | -1.31%           |
| SA Balanced         | Shadow T1: Hybrid demon rebalancer with a crash brake | R997,988   | -0.20%               | -0.68%           |
| SA Balanced         | Shadow T2: Growth-asset trend overlay with a buffer   | R992,982   | -0.70%               | -1.25%           |
| SA Balanced         | Shadow T3: Core and satellite                         | R993,749   | -0.63%               | -1.16%           |
| SA Balanced         | Shadow T4a: Low-cost risk parity                      | R996,216   | -0.38%               | -1.04%           |
| SA Balanced         | Shadow T4b: Low-cost dual momentum                    | R995,240   | -0.48%               | -0.86%           |
| SA Growth           | Official (benchmark)                                  | R990,673   | -0.93%               | -1.58%           |
| SA Growth           | Shadow S8: AI news signal                             | R989,313   | -1.07%               | -1.65%           |
| SA Growth           | Shadow T1: Hybrid demon rebalancer with a crash brake | R997,121   | -0.29%               | -0.83%           |
| SA Growth           | Shadow T2: Growth-asset trend overlay with a buffer   | R990,673   | -0.93%               | -1.58%           |
| SA Growth           | Shadow T3: Core and satellite                         | R991,635   | -0.84%               | -1.48%           |
| SA Growth           | Shadow T4a: Low-cost risk parity                      | R997,305   | -0.27%               | -1.21%           |
| SA Growth           | Shadow T4b: Low-cost dual momentum                    | R997,057   | -0.29%               | -0.66%           |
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

- **SA Conservative:** sa_equity 21.9%, sa_property 5.0%, sa_govt_bonds 33.2%, sa_ilb 10.0%, sa_cash 15.0%, sa_gold 5.0%, gl_equity 9.9%
- **SA Balanced:** sa_equity 34.9%, sa_property 5.0%, sa_govt_bonds 18.2%, sa_ilb 5.0%, sa_cash 5.0%, sa_gold 5.0%, gl_equity 21.7%, ust_mid 5.1%
- **SA Growth:** sa_equity 41.9%, sa_property 5.0%, sa_govt_bonds 8.1%, sa_cash 5.0%, sa_gold 5.0%, gl_equity 29.7%, ust_mid 5.2%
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
