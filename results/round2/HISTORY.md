# Round 2, untouched global history 2005-01 to 2009-12 (run once)

Research only, not financial advice.

## Sharpe ratio

| label                                   |   gl_cons |   gl_bal |   gl_growth |
|:----------------------------------------|----------:|---------:|------------:|
| B                                       |      0.4  |     0.22 |        0.15 |
| R                                       |      0.38 |     0.22 |        0.15 |
| S1[threshold_pp=2.5,calendar=none]      |      0.43 |     0.22 |        0.17 |
| S1[threshold_pp=2.5,calendar=quarterly] |      0.42 |     0.24 |        0.16 |
| S1[threshold_pp=5,calendar=none]        |      0.48 |     0.26 |        0.15 |
| S1[threshold_pp=5,calendar=quarterly]   |      0.42 |     0.24 |        0.15 |
| S1[threshold_pp=7.5,calendar=none]      |      0.45 |     0.23 |        0.22 |
| S1[threshold_pp=7.5,calendar=quarterly] |      0.4  |     0.22 |        0.15 |
| S2[window_m=12]                         |      0.38 |     0.32 |        0.52 |
| S2[window_m=24]                         |      0.51 |     0.39 |        0.56 |
| S2[window_m=36]                         |      0.54 |     0.41 |        0.56 |
| S3[window_m=12]                         |      0.27 |     0.04 |        0    |
| S3[window_m=3]                          |      0.39 |     0.21 |        0.12 |
| S3[window_m=6]                          |      0.32 |     0.18 |        0.13 |
| S4[window_m=10]                         |      0.96 |     0.97 |        0.95 |
| S4[window_m=12]                         |      1.01 |     0.97 |        0.92 |
| S4[window_m=6]                          |      0.92 |     0.88 |        0.86 |
| S5[lookback_m=12,top_n=3]               |      0.81 |     0.61 |        0.61 |
| S5[lookback_m=12,top_n=5]               |      0.73 |     0.56 |        0.67 |
| S5[lookback_m=6,top_n=3]                |      0.99 |     0.97 |        0.89 |
| S5[lookback_m=6,top_n=5]                |      0.89 |     0.94 |        0.98 |
| S6[equity_lookback_m=12]                |      0.48 |     0.78 |        0.88 |
| S6[equity_lookback_m=24]                |      0.44 |     0.61 |        0.68 |
| T1[threshold_pp=2.5,destination=bonds]  |      0.66 |     0.48 |        0.44 |
| T1[threshold_pp=2.5,destination=cash]   |      0.68 |     0.47 |        0.42 |
| T1[threshold_pp=5,destination=bonds]    |      0.64 |     0.5  |        0.47 |
| T1[threshold_pp=5,destination=cash]     |      0.66 |     0.47 |        0.41 |
| T2[buffer_pct=0]                        |      0.97 |     1    |        0.97 |
| T2[buffer_pct=2]                        |      0.95 |     1.01 |        0.99 |
| T2[buffer_pct=4]                        |      1.03 |     1.08 |        1.07 |
| T3[satellite=dualmom12_top3]            |      0.54 |     0.34 |        0.26 |
| T3[satellite=trend10]                   |      0.52 |     0.33 |        0.27 |
| T4a[band_pp=3]                          |      0.52 |     0.42 |        0.51 |
| T4a[band_pp=5]                          |      0.57 |     0.41 |        0.59 |
| T4b[band_pp=3]                          |      0.71 |     0.56 |        0.67 |
| T4b[band_pp=5]                          |      0.71 |     0.62 |        0.69 |

## Maximum drawdown (%)

| label                                   |   gl_cons |   gl_bal |   gl_growth |
|:----------------------------------------|----------:|---------:|------------:|
| B                                       |     -12.9 |    -31.9 |       -44.6 |
| R                                       |     -12.7 |    -28.5 |       -42   |
| S1[threshold_pp=2.5,calendar=none]      |     -12.9 |    -32.2 |       -44.2 |
| S1[threshold_pp=2.5,calendar=quarterly] |     -13   |    -31.8 |       -44.1 |
| S1[threshold_pp=5,calendar=none]        |     -12   |    -31.1 |       -44   |
| S1[threshold_pp=5,calendar=quarterly]   |     -12.2 |    -31.1 |       -44.6 |
| S1[threshold_pp=7.5,calendar=none]      |     -12.7 |    -30.8 |       -42.7 |
| S1[threshold_pp=7.5,calendar=quarterly] |     -12.9 |    -31.9 |       -44.6 |
| S2[window_m=12]                         |      -7.4 |    -15.5 |       -15.9 |
| S2[window_m=24]                         |      -6.7 |    -15.2 |       -15.8 |
| S2[window_m=36]                         |      -6.4 |    -15.1 |       -15.9 |
| S3[window_m=12]                         |     -12.2 |    -28.6 |       -40.9 |
| S3[window_m=3]                          |     -11.2 |    -24.4 |       -36.6 |
| S3[window_m=6]                          |     -12.2 |    -25.5 |       -37.2 |
| S4[window_m=10]                         |      -1.9 |     -3.6 |        -7.7 |
| S4[window_m=12]                         |      -1.8 |     -3.6 |        -7.7 |
| S4[window_m=6]                          |      -3.7 |     -6.4 |       -10.3 |
| S5[lookback_m=12,top_n=3]               |     -12.1 |    -24.5 |       -23.3 |
| S5[lookback_m=12,top_n=5]               |      -7.1 |    -15.8 |       -13.6 |
| S5[lookback_m=6,top_n=3]                |      -4.2 |    -10.1 |        -9.9 |
| S5[lookback_m=6,top_n=5]                |      -3   |     -5.9 |        -7.1 |
| S6[equity_lookback_m=12]                |      -1.2 |     -2.2 |        -6.8 |
| S6[equity_lookback_m=24]                |      -1.4 |     -3.7 |        -6.8 |
| T1[threshold_pp=2.5,destination=bonds]  |      -8   |    -18.9 |       -27.4 |
| T1[threshold_pp=2.5,destination=cash]   |      -7.8 |    -20.2 |       -29.8 |
| T1[threshold_pp=5,destination=bonds]    |      -8   |    -17.3 |       -26.3 |
| T1[threshold_pp=5,destination=cash]     |      -7.8 |    -19.9 |       -29.5 |
| T2[buffer_pct=0]                        |      -2.9 |     -4.3 |        -7.7 |
| T2[buffer_pct=2]                        |      -2.9 |     -3.9 |        -7.2 |
| T2[buffer_pct=4]                        |      -2.9 |     -4   |        -7.2 |
| T3[satellite=dualmom12_top3]            |     -12.2 |    -26.6 |       -36.7 |
| T3[satellite=trend10]                   |     -10.1 |    -26.6 |       -37.9 |
| T4a[band_pp=3]                          |      -6.7 |    -14.7 |       -16.5 |
| T4a[band_pp=5]                          |      -6.6 |    -14.9 |       -14.9 |
| T4b[band_pp=3]                          |      -7.2 |    -15.9 |       -13.8 |
| T4b[band_pp=5]                          |      -7.2 |    -14.5 |       -13.4 |

## Annual return (%)

| label                                   |   gl_cons |   gl_bal |   gl_growth |
|:----------------------------------------|----------:|---------:|------------:|
| B                                       |       5.1 |      4.7 |         4   |
| R                                       |       5   |      4.6 |         4   |
| S1[threshold_pp=2.5,calendar=none]      |       5.3 |      4.7 |         4.2 |
| S1[threshold_pp=2.5,calendar=quarterly] |       5.3 |      5   |         4.1 |
| S1[threshold_pp=5,calendar=none]        |       5.7 |      5.2 |         4   |
| S1[threshold_pp=5,calendar=quarterly]   |       5.3 |      5   |         4   |
| S1[threshold_pp=7.5,calendar=none]      |       5.5 |      4.8 |         5   |
| S1[threshold_pp=7.5,calendar=quarterly] |       5.1 |      4.7 |         4   |
| S2[window_m=12]                         |       4.2 |      5.2 |         7.4 |
| S2[window_m=24]                         |       4.8 |      5.8 |         7.9 |
| S2[window_m=36]                         |       4.9 |      6   |         7.8 |
| S3[window_m=12]                         |       4.1 |      2.7 |         1.9 |
| S3[window_m=3]                          |       4.6 |      4.3 |         3.5 |
| S3[window_m=6]                          |       4.3 |      4   |         3.6 |
| S4[window_m=10]                         |       6.1 |      8.3 |        10   |
| S4[window_m=12]                         |       6.1 |      7.7 |         9   |
| S4[window_m=6]                          |       6.2 |      8.3 |         9.9 |
| S5[lookback_m=12,top_n=3]               |       9.5 |     10.1 |        10.1 |
| S5[lookback_m=12,top_n=5]               |       6.6 |      7.4 |         7.9 |
| S5[lookback_m=6,top_n=3]                |       9.9 |     12.7 |        11.9 |
| S5[lookback_m=6,top_n=5]                |       7.2 |      9.3 |         9.4 |
| S6[equity_lookback_m=12]                |       3.7 |      6.1 |         8   |
| S6[equity_lookback_m=24]                |       3.6 |      5.4 |         6.9 |
| T1[threshold_pp=2.5,destination=bonds]  |       6.3 |      6.9 |         7.4 |
| T1[threshold_pp=2.5,destination=cash]   |       6.1 |      6.7 |         7   |
| T1[threshold_pp=5,destination=bonds]    |       6.1 |      7.2 |         7.6 |
| T1[threshold_pp=5,destination=cash]     |       6   |      6.6 |         6.8 |
| T2[buffer_pct=0]                        |       6.7 |      8.8 |        10.1 |
| T2[buffer_pct=2]                        |       6.6 |      8.8 |        10.2 |
| T2[buffer_pct=4]                        |       6.9 |      9.1 |        10.5 |
| T3[satellite=dualmom12_top3]            |       6.1 |      6.1 |         5.5 |
| T3[satellite=trend10]                   |       5.5 |      5.7 |         5.5 |
| T4a[band_pp=3]                          |       4.8 |      6.1 |         7.4 |
| T4a[band_pp=5]                          |       5   |      6   |         8.2 |
| T4b[band_pp=3]                          |       6.6 |      7.4 |         7.9 |
| T4b[band_pp=5]                          |       6.6 |      7.8 |         8.1 |
