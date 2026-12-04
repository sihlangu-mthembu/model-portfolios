# Corrections to the live record

The live books are append-only. Any correction is listed here, with the reason, and the original
commit stays in the repository history.

| Date | What | Why |
|---|---|---|
| 2026-12-04 | Removed the 18 rows dated 2026-12-04 for the three SA portfolios (commit `5e9b743`), and their inception trades | A manual run at 09:07 UTC, while the JSE was still trading, recorded intraday prices as that day's close. Runs now use only finished sessions. The books start again at the real 4 December close. |
