import os
import re
from flask import Flask, render_template, request, redirect, url_for, session
from transformers import pipeline

app = Flask(__name__)
app.secret_key = "your_secret_key"  # change this in production!

# Load Hugging Face sentiment pipeline
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    revision="714eb0f"
)

# Temporary in-memory users (replace with database later)
users = {}

# ---------- Password Strength Check ---------- #
def is_strong_password(password):
    """Validate strong password rules"""
    if (len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[@$!%*?&]", password)):
        return True
    return False

# ---------- Sentiment Analyzer ---------- #
def analyze_sentiment(text):
    result = sentiment_pipeline(text)[0]
    label = result["label"]
    score = round(result["score"] * 100, 2)

    if label == "POSITIVE":
        suggestion = "Great vibes! Keep it up ✨"
    elif label == "NEGATIVE":
        suggestion = "Looks negative. Maybe take a walk or talk to a friend 🌱"
    else:
        suggestion = "Neutral vibes. How about listening to music 🎶?"

    return {"sentiment": label, "score": score, "suggestion": suggestion}

# ---------- Routes ---------- #
@app.route("/", methods=["GET", "POST"])
def index():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        text = request.form.get("text")

        if not text:
            return render_template("index.html", error="⚠️ Please enter some text.", user=session["user"])

        sentiment_result = analyze_sentiment(text)

        return render_template(
            "index.html",
            sentiment=sentiment_result["sentiment"],
            score=sentiment_result["score"],
            suggestion=sentiment_result["suggestion"],
            user=session["user"]
        )

    return render_template("index.html", user=session["user"])

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email in users and users[email] == password:
            session["user"] = email
            return redirect(url_for("index"))
        else:
            return render_template("login.html", error="❌ Invalid email or password")

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email in users:
            return render_template("register.html", error="⚠️ Email already registered")

        if not is_strong_password(password):
            return render_template(
                "register.html",
                error="❌ Weak password! Must be at least 8 chars, include uppercase, lowercase, number & special char."
            )

        users[email] = password
        session["user"] = email
        return redirect(url_for("index"))

    return render_template("register.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
