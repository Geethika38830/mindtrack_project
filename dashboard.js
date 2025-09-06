async function postAnalyze(text) {
  const res = await fetch("/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  });
  if (!res.ok) throw new Error("Analyze failed");
  return await res.json();
}

async function getHistory() {
  const res = await fetch("/history");
  if (!res.ok) return [];
  return await res.json();
}

function colorForSentiment(label) {
  if (label === "POSITIVE") return "#4CAF50";
  if (label === "NEGATIVE") return "#F44336";
  return "#2196F3";
}

function renderDoughnut(score, label) {
  const ctx = document.getElementById("gauge").getContext("2d");
  if (window._gauge) window._gauge.destroy();
  window._gauge = new Chart(ctx, {
    type: "doughnut",
    data: {
      labels: ["Positivity", "Remaining"],
      datasets: [{
        data: [score, 100 - score],
        backgroundColor: [colorForSentiment(label), "#e6e6e6"],
      }]
    },
    options: { cutout: "70%", plugins: { legend: { display: false } } }
  });
}

function renderLines(history) {
  const labels = history.map(d => d.timestamp);
  const sdata = history.map(d => d.sentiment_score);
  const tdata = history.map(d => d.toxicity ?? null);

  const sctx = document.getElementById("sentimentChart").getContext("2d");
  const tctx = document.getElementById("toxicityChart").getContext("2d");
  if (window._s) window._s.destroy();
  if (window._t) window._t.destroy();

  window._s = new Chart(sctx, {
    type: "line",
    data: { labels, datasets: [{ label: "Sentiment Score", data: sdata }] },
    options: { scales: { y: { beginAtZero: true, max: 100 } } }
  });

  window._t = new Chart(tctx, {
    type: "line",
    data: { labels, datasets: [{ label: "Toxicity %", data: tdata, borderColor: "red" }] },
    options: { scales: { y: { beginAtZero: true, max: 100 } } }
  });
}

async function onAnalyzeClick() {
  const ta = document.getElementById("text");
  const outSent = document.getElementById("out-sentiment");
  const outScore = document.getElementById("out-score");
  const outTox = document.getElementById("out-toxicity");
  const outSug = document.getElementById("out-suggestion");

  const text = ta.value.trim();
  if (!text) return;

  outSent.textContent = "Analyzing...";
  outScore.textContent = "--";
  outTox.textContent = "--";
  outSug.textContent = "";

  try {
    const res = await postAnalyze(text);
    const label = res.sentiment.label;
    const score = res.sentiment.score;
    renderDoughnut(score, label);

    outSent.textContent = label;
    outScore.textContent = score + "%";
    outTox.textContent = res.toxicity === null ? (res.perspective_enabled ? "(error)" : "(disabled)") : (res.toxicity + "%");

    // typing effect
    const suggestion = (label === "NEGATIVE")
      ? "It feels heavy. Try a 5-minute breathing break or talk to a friend."
      : (label === "POSITIVE")
        ? "Great vibes! Keep engaging with positive, supportive communities."
        : "Neutral tone. Curate your feed: follow uplifting creators.";

    typeSuggestion(outSug, suggestion);

    // Refresh history charts
    const hist = await getHistory();
    renderLines(hist);
  } catch (e) {
    outSent.textContent = "Error";
    console.error(e);
  }
}

function typeSuggestion(el, text) {
  el.classList.remove("typing");
  el.textContent = "";
  // trigger reflow to restart animation
  void el.offsetWidth;
  el.classList.add("typing");
  el.textContent = text;
}

window.addEventListener("DOMContentLoaded", async () => {
  document.getElementById("btn-analyze").addEventListener("click", onAnalyzeClick);
  const hist = await getHistory();
  renderLines(hist);
});
