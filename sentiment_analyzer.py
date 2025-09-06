"""
High-accuracy sentiment using Hugging Face Transformers.
Falls back to TextBlob if Transformers/Torch aren't available.
Outputs a dict: { label: POSITIVE|NEGATIVE|NEUTRAL, score: 0..100 }
"""

from typing import Dict

# Try transformers first
try:
    from transformers import pipeline
    _hf_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
except Exception:
    _hf_pipeline = None

# Fallback: TextBlob (lightweight)
try:
    from textblob import TextBlob
except Exception:
    TextBlob = None

def _hf_analyze(text: str) -> Dict:
    try:
        result = _hf_pipeline(text)[0]
        label = result.get("label", "NEUTRAL").upper()
        score = float(result.get("score", 0.5))
        # Convert HF confidence (0..1) to a smoothed 0..100 positivity score
        # If NEGATIVE, invert confidence; if POSITIVE, use directly; neutral averages
        if label.startswith("POS"):
            pct = score * 100
            lab = "POSITIVE"
        elif label.startswith("NEG"):
            pct = (1 - score) * 100
            lab = "NEGATIVE"
        else:
            pct = 50.0
            lab = "NEUTRAL"
        return {"label": lab, "score": round(pct, 2)}
    except Exception:
        return None

def _tb_analyze(text: str) -> Dict:
    if TextBlob is None:
        return {"label": "NEUTRAL", "score": 50.0}
    blob = TextBlob(text)
    polarity = float(blob.sentiment.polarity)  # -1..1
    pct = (polarity + 1) * 50
    if polarity > 0.2:
        lab = "POSITIVE"
    elif polarity < -0.2:
        lab = "NEGATIVE"
    else:
        lab = "NEUTRAL"
    return {"label": lab, "score": round(pct, 2)}

def analyze_sentiment(text: str) -> Dict:
    # Prefer HF when available
    if _hf_pipeline is not None:
        out = _hf_analyze(text)
        if out is not None:
            return out
    # Fallback
    return _tb_analyze(text)
