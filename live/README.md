# Live model portfolios

**Research model portfolios, not financial advice.** Paper trading at closing prices with modelled costs;
no real money. Managing other people's money in South Africa requires an FSCA licence.

Started at the close on 2026-12-04. Last close recorded: **2026-12-04**. Updated automatically every weekday.

The official portfolios run the quarterly-rebalanced benchmark, because no strategy survived round 1.
Shadow books run the five round-2 strategies with the same costs; see the [review rule](../PREREGISTRATION_ROUND2.md). Shadow S8 tilts by a Gemini model's daily reading of
market headlines ([how](../docs/S8_AI_NEWS.md), [every score](ai_news/scores.csv)).

## Performance

| Portfolio           | Book                                                  | Value     | Return since start   | Worst drawdown   |
|:--------------------|:------------------------------------------------------|:----------|:---------------------|:-----------------|
| Global Conservative | Official (benchmark)                                  | US$99,946 | -0.05%               | -0.05%           |
| Global Conservative | Shadow S8: AI news signal                             | US$99,946 | -0.05%               | -0.05%           |
| Global Conservative | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,946 | -0.05%               | -0.05%           |
| Global Conservative | Shadow T2: Growth-asset trend overlay with a buffer   | US$99,968 | -0.03%               | -0.03%           |
| Global Conservative | Shadow T3: Core and satellite                         | US$99,955 | -0.05%               | -0.05%           |
| Global Conservative | Shadow T4a: Low-cost risk parity                      | US$99,948 | -0.05%               | -0.05%           |
| Global Conservative | Shadow T4b: Low-cost dual momentum                    | US$99,990 | -0.01%               | -0.01%           |
| Global Balanced     | Official (benchmark)                                  | US$99,942 | -0.06%               | -0.06%           |
| Global Balanced     | Shadow S8: AI news signal                             | US$99,942 | -0.06%               | -0.06%           |
| Global Balanced     | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,942 | -0.06%               | -0.06%           |
| Global Balanced     | Shadow T2: Growth-asset trend overlay with a buffer   | US$99,982 | -0.02%               | -0.02%           |
| Global Balanced     | Shadow T3: Core and satellite                         | US$99,954 | -0.05%               | -0.05%           |
| Global Balanced     | Shadow T4a: Low-cost risk parity                      | US$99,945 | -0.05%               | -0.05%           |
| Global Balanced     | Shadow T4b: Low-cost dual momentum                    | US$99,980 | -0.02%               | -0.02%           |
| Global Growth       | Official (benchmark)                                  | US$99,938 | -0.06%               | -0.06%           |
| Global Growth       | Shadow S8: AI news signal                             | US$99,938 | -0.06%               | -0.06%           |
| Global Growth       | Shadow T1: Hybrid demon rebalancer with a crash brake | US$99,938 | -0.06%               | -0.06%           |
| Global Growth       | Shadow T2: Growth-asset trend overlay with a buffer   | US$99,994 | -0.01%               | -0.01%           |
| Global Growth       | Shadow T3: Core and satellite                         | US$99,950 | -0.05%               | -0.05%           |
| Global Growth       | Shadow T4a: Low-cost risk parity                      | US$99,943 | -0.06%               | -0.06%           |
| Global Growth       | Shadow T4b: Low-cost dual momentum                    | US$99,980 | -0.02%               | -0.02%           |

## Official holdings now

- **Global Conservative:** gl_equity 25.0%, ust_short 25.0%, ust_mid 20.0%, us_tips 10.0%, us_ig 10.0%, gl_gold 5.0%, bitcoin 2.0%, us_cash 3.0%
- **Global Balanced:** gl_equity 48.0%, ust_mid 15.0%, ust_long 7.0%, us_tips 5.0%, us_ig 8.0%, us_hy 3.0%, gl_property 5.0%, gl_gold 4.0%, gl_commodities 2.0%, bitcoin 3.0%
- **Global Growth:** gl_equity 67.0%, ust_mid 8.0%, ust_long 5.0%, us_hy 3.0%, gl_property 7.0%, gl_gold 3.0%, gl_commodities 2.0%, bitcoin 5.0%

## Latest official trades

| date       | book               | sleeve         |   from |   to | reason    |
|:-----------|:-------------------|:---------------|-------:|-----:|:----------|
| 2026-12-04 | gl_cons:official   | gl_equity      |      0 | 0.25 | inception |
| 2026-12-04 | gl_cons:official   | ust_short      |      0 | 0.25 | inception |
| 2026-12-04 | gl_cons:official   | ust_mid        |      0 | 0.2  | inception |
| 2026-12-04 | gl_cons:official   | us_tips        |      0 | 0.1  | inception |
| 2026-12-04 | gl_cons:official   | us_ig          |      0 | 0.1  | inception |
| 2026-12-04 | gl_cons:official   | gl_gold        |      0 | 0.05 | inception |
| 2026-12-04 | gl_cons:official   | bitcoin        |      0 | 0.02 | inception |
| 2026-12-04 | gl_cons:official   | us_cash        |      0 | 0.03 | inception |
| 2026-12-04 | gl_bal:official    | gl_equity      |      0 | 0.48 | inception |
| 2026-12-04 | gl_bal:official    | ust_mid        |      0 | 0.15 | inception |
| 2026-12-04 | gl_bal:official    | ust_long       |      0 | 0.07 | inception |
| 2026-12-04 | gl_bal:official    | us_tips        |      0 | 0.05 | inception |
| 2026-12-04 | gl_bal:official    | us_ig          |      0 | 0.08 | inception |
| 2026-12-04 | gl_bal:official    | us_hy          |      0 | 0.03 | inception |
| 2026-12-04 | gl_bal:official    | gl_property    |      0 | 0.05 | inception |
| 2026-12-04 | gl_bal:official    | gl_gold        |      0 | 0.04 | inception |
| 2026-12-04 | gl_bal:official    | gl_commodities |      0 | 0.02 | inception |
| 2026-12-04 | gl_bal:official    | bitcoin        |      0 | 0.03 | inception |
| 2026-12-04 | gl_growth:official | gl_equity      |      0 | 0.67 | inception |
| 2026-12-04 | gl_growth:official | ust_mid        |      0 | 0.08 | inception |
| 2026-12-04 | gl_growth:official | ust_long       |      0 | 0.05 | inception |
| 2026-12-04 | gl_growth:official | us_hy          |      0 | 0.03 | inception |
| 2026-12-04 | gl_growth:official | gl_property    |      0 | 0.07 | inception |
| 2026-12-04 | gl_growth:official | gl_gold        |      0 | 0.03 | inception |
| 2026-12-04 | gl_growth:official | gl_commodities |      0 | 0.02 | inception |
| 2026-12-04 | gl_growth:official | bitcoin        |      0 | 0.05 | inception |

Shadow settings: T1 = T1[threshold_pp=2.5,destination=bonds]; T2 = T2[buffer_pct=0]; T3 = T3[satellite=trend10]; T4a = T4a[band_pp=3]; T4b = T4b[band_pp=3].

Built with AI assistance (Claude).
