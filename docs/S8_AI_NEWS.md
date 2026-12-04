# Strategy 8, the AI news signal: implementation details

Round 1 pre-registered strategy 8 as a live-only shadow portfolio: a language model reads each day's
market headlines, scores SA equity, global equity, bonds and gold from −1 to +1, and weights tilt by up
to ±5 percentage points; prompt, model and every score are logged. The details below were fixed on
4 December 2026, **before the first score was generated** (the headline fallback was added the same
morning, after Google News refused the first attempt and still before any score). Research only, not financial advice.

- **Headlines:** titles and links for five fixed topics (SA equities; SA bonds and rand; global
  equities; bonds and interest rates; gold), published from noon UTC the day before, at most 15 per
  topic. Each topic tries a fixed Google News RSS search first; if Google News refuses (it does refuse
  GitHub's servers at times), it uses fixed publisher feeds instead (Moneyweb; BusinessTech;
  MarketWatch and CNBC; CNBC economy; Investing.com commodities). The source used is logged with
  each score. With fewer than 5 headlines in total there is no score that day. Code: `mp/ai_news.py`.
- **Model:** a Gemini model on the free tier, chosen once from a fixed preference list and pinned in
  `live/ai_news/model.json`; a change is only made if that model is withdrawn, and is logged.
  Temperature 0, fixed prompt (its hash is logged with every score), JSON answer.
- **Timing (no look-ahead):** one score per trading day, made after that day's close and labelled with
  it. A score labelled day *t* is first used at the close of the next trading day after *t*.
- **Target weights:** start from the portfolio's strategic weights. Each group's weight moves by
  5 pp × its score, shared within the group by strategic weight (groups: SA equity; global equity;
  bonds = SA government and inflation-linked, and US Treasury, TIPS and investment-grade funds;
  gold). The net change is taken from or given to all other sleeves pro rata to their strategic
  weights. Negative weights are set to zero, weights are rescaled to 100%, then the round-1 limits
  (Regulation 28 for SA, the Bitcoin cap for global) apply.
- **Trading:** the book trades to its target when any sleeve is more than 1 pp away from it, at round
  1's costs. If no score is less than 4 calendar days old, the target is the strategic weights.
- **Books:** one per portfolio (six), each starting with R1,000,000 or US$100,000 at the close of
  the first trading day on which a score can be used.
- **Logs:** `live/ai_news/scores.csv` (every score) and one JSON file per day with the headlines,
  the model's raw answer and its rationale.
