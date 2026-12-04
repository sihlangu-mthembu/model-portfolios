"""Strategy 8, the AI news signal (live only, pre-registered in round 1).

Once per trading day, after the close: fetch that day's market headlines (titles and links from
Google News RSS), ask a Gemini model to score SA equity, global equity, bonds and gold from -1 to +1,
and log the headlines, prompt hash, model, raw answer and scores in live/ai_news/.
Implementation details fixed before the first score: docs/S8_AI_NEWS.md.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "live" / "ai_news"
API = "https://generativelanguage.googleapis.com/v1beta"
PREFERRED = ["gemini-3-flash", "gemini-3.1-flash-lite", "gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.0-flash"]
FEEDS = {
    "South African equities": ("JSE stocks", "en-ZA", "ZA"),
    "South African bonds and rand": ("South Africa bonds rand", "en-ZA", "ZA"),
    "Global equities": ("stock market", "en-US", "US"),
    "Bonds and interest rates": ("Treasury yields Fed", "en-US", "US"),
    "Gold": ("gold price", "en-US", "US"),
}
GROUPS = ["sa_equity", "global_equity", "bonds", "gold"]

PROMPT = """You are a cautious multi-asset strategist. Below are today's market headlines, grouped by topic.
Using only these headlines, score the outlook for the next few weeks for each asset group on a scale from
-1 (clearly negative) to +1 (clearly positive), where 0 means no clear signal. Most days should be close to 0.
Do not invent facts that are not in the headlines.

Asset groups:
- sa_equity: South African listed equities (JSE Top 40), in rand
- global_equity: global listed equities (US, developed and emerging markets)
- bonds: government bonds (SA and US); positive means bond prices likely to rise (yields fall)
- gold: the gold price

Return JSON with the four scores and a rationale of at most 60 words.

Headlines:
{headlines}
"""
SCHEMA = {"type": "OBJECT", "properties": {
    **{g: {"type": "NUMBER"} for g in GROUPS}, "rationale": {"type": "STRING"}},
    "required": [*GROUPS, "rationale"]}


def prompt_sha() -> str:
    return hashlib.sha256(PROMPT.encode()).hexdigest()[:12]


def headlines(since: pd.Timestamp) -> dict[str, list[dict]]:
    out = {}
    for topic, (q, hl, gl) in FEEDS.items():
        r = requests.get("https://news.google.com/rss/search",
                         params={"q": q, "hl": hl, "gl": gl, "ceid": f"{gl}:{hl.split('-')[0]}"}, timeout=30)
        r.raise_for_status()
        items = []
        for it in ET.fromstring(r.content).iter("item"):
            when = parsedate_to_datetime(it.findtext("pubDate"))
            if pd.Timestamp(when).tz_convert("UTC") < since:
                continue
            items.append({"title": it.findtext("title"), "source": it.findtext("source"),
                          "link": it.findtext("link"), "published": when.isoformat()})
        out[topic] = items[:15]
    return out


def headers() -> dict:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise SystemExit("GEMINI_API_KEY is not set; no score today (the AI book holds neutral weights).")
    return {"x-goog-api-key": key, "Content-Type": "application/json"}


def pick_model() -> str:
    """Pin one model the first time; keep it unless it disappears (a switch is logged)."""
    pin = OUT / "model.json"
    names = []
    r = requests.get(f"{API}/models", headers=headers(), params={"pageSize": 200}, timeout=30)
    r.raise_for_status()
    for m in r.json().get("models", []):
        if "generateContent" in m.get("supportedGenerationMethods", []):
            names.append(m["name"].removeprefix("models/"))
    if pin.exists():
        cur = json.loads(pin.read_text())["model"]
        if cur in names:
            return cur
    choice = next((m for m in PREFERRED if m in names), None) or next(
        m for m in names if "flash" in m and not any(x in m for x in ("preview", "image", "tts", "live", "exp", "audio")))
    log = json.loads(pin.read_text())["history"] if pin.exists() else []
    log.append({"model": choice, "from": pd.Timestamp.now("UTC").isoformat()})
    pin.write_text(json.dumps({"model": choice, "history": log}, indent=1))
    return choice


def score(close_date: str) -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    scores_path = OUT / "scores.csv"
    if scores_path.exists() and close_date in set(pd.read_csv(scores_path).close_date.astype(str)):
        return {"skipped": f"already scored after the {close_date} close"}
    news = headlines(pd.Timestamp(close_date, tz="UTC") - pd.Timedelta(hours=12))
    text = "\n".join(f"\n[{topic}]\n" + "\n".join(f"- {h['title']}" for h in items) for topic, items in news.items())
    model = pick_model()
    body = {"contents": [{"parts": [{"text": PROMPT.format(headlines=text)}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "responseSchema": SCHEMA}}
    r = requests.post(f"{API}/models/{model}:generateContent", headers=headers(), json=body, timeout=120)
    r.raise_for_status()
    raw = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    ans = json.loads(raw)
    s = {g: max(-1.0, min(1.0, float(ans[g]))) for g in GROUPS}
    row = {"close_date": close_date, "generated_utc": pd.Timestamp.now("UTC").isoformat(), "model": model,
           "prompt_sha": prompt_sha(), **s, "n_headlines": sum(len(v) for v in news.values())}
    (OUT / f"{close_date}.json").write_text(json.dumps({**row, "rationale": ans.get("rationale", ""),
                                                         "raw_answer": raw, "headlines": news}, indent=1))
    pd.DataFrame([row]).to_csv(scores_path, mode="a", header=not scores_path.exists(), index=False)
    return row


def latest_close(raw: Path) -> str:
    px = pd.read_csv(raw / "prices.csv", index_col=0, parse_dates=True)
    return str(px[["SPY", "STX40.JO"]].dropna(how="all").index.max().date())


if __name__ == "__main__":
    print(score(sys.argv[1] if len(sys.argv) > 1 else latest_close(ROOT / "data" / "raw")))
