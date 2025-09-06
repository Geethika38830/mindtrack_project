# MindTrack (IIT-level) – Social Media Health Tracker

An IIT-level hackathon project that analyzes **sentiment** (Hugging Face Transformers) and **toxicity** (Google Perspective API), stores history in SQLite, and visualizes trends with **Chart.js** on a polished UI.

## 🚀 Features
- High-accuracy sentiment via Transformers (fallback to TextBlob when unavailable)
- Toxicity detection via Perspective API (TOXICITY attribute)
- SQLite history & interactive dashboard (positivity gauge, line charts)
- Elegant glassmorphism UI with animated background and typing suggestions

## 🧩 Tech
- Flask • Chart.js • SQLite
- Transformers (DistilBERT) • Torch • TextBlob fallback
- Perspective API (optional; requires API key)

## 📦 Setup
```bash
# 1) Create & activate a virtual environment (recommended)
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
# macOS/Linux
# source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) (Optional) Enable Perspective API
# PowerShell
$env:PERSPECTIVE_API_KEY = "YOUR_API_KEY"
# cmd
set PERSPECTIVE_API_KEY=YOUR_API_KEY
# bash
export PERSPECTIVE_API_KEY=YOUR_API_KEY

# 4) Run the app
python app.py
