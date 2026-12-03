"""Report when each candidate price series starts and how complete it is.

Prints first date, last date and the share of missing trading days only.
It deliberately prints no returns, so it can run before the pre-registration
is frozen without revealing anything about strategy performance.
"""
import sys
import pandas as pd
import yfinance as yf

TICKERS = {
    # South Africa (JSE, rand)
    "STX40.JO": "Satrix 40 (SA large-cap equity)", "STXSWX.JO": "Satrix SWIX Top 40",
    "STXIND.JO": "Satrix Industrials", "STXFIN.JO": "Satrix Financials", "STXRES.JO": "Satrix Resources",
    "STXPRO.JO": "Satrix Property", "CSPROP.JO": "CoreShares SA Property", "PTXSPY.JO": "Proptrax SAPY",
    "STXGOV.JO": "Satrix SA Government Bond", "GOVI.JO": "CoreShares/1nvest SA Govt Bond",
    "ETFGOV.JO": "1nvest SA Govt Bond", "STXILB.JO": "Satrix Inflation-linked Bond",
    "ETFILB.JO": "1nvest SA Inflation Linked", "STXCSH.JO": "Satrix Money Market? (if listed)",
    "GLD.JO": "NewGold (JSE gold)", "NGPLT.JO": "NewGold Platinum",
    "STXWDM.JO": "Satrix MSCI World (rand)", "STXEMG.JO": "Satrix MSCI EM (rand)", "STX500.JO": "Satrix S&P 500 (rand)",
    "ZAR=X": "USD/ZAR",
    # Global (USD)
    "SPY": "US large-cap", "VTI": "US total market", "EFA": "Developed ex-US", "EEM": "Emerging markets",
    "ACWI": "All-country world", "SHY": "US Treasury 1-3y", "IEF": "US Treasury 7-10y", "TLT": "US Treasury 20y+",
    "TIP": "US TIPS", "LQD": "US IG credit", "HYG": "US high yield", "BNDX": "Intl bonds hedged",
    "VNQ": "US REITs", "RWX": "Intl REITs", "GLD": "Gold", "DBC": "Commodities", "BIL": "US T-bills 1-3m",
    "BTC-USD": "Bitcoin", "^IRX": "US 13-week T-bill yield",
}

rows = []
for t, name in TICKERS.items():
    try:
        h = yf.download(t, start="1995-01-01", progress=False, auto_adjust=True)
        close = h["Close"].squeeze() if len(h) else pd.Series(dtype=float)
        close = close.dropna()
        if close.empty:
            rows.append((t, name, "none", "", "", "")); continue
        bdays = pd.bdate_range(close.index[0], close.index[-1])
        missing = 1 - len(close) / max(1, len(bdays))
        stale = (close.diff() == 0).mean()
        rows.append((t, name, close.index[0].date(), close.index[-1].date(), f"{missing:.0%}", f"{stale:.0%}"))
    except Exception as e:  # noqa: BLE001
        rows.append((t, name, "error", str(e)[:40], "", ""))

print(f"{'ticker':11} {'first':11} {'last':11} {'missing':>8} {'unchanged':>9}  name")
for t, name, a, b, m, s in rows:
    print(f"{t:11} {str(a):11} {str(b):11} {m:>8} {s:>9}  {name}")
