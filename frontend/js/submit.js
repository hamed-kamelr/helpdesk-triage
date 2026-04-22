const API = "";

function badge(cls, value) {
  return `<span class="badge badge-${value}">${value.replace("_", " ")}</span>`;
}

async function submitTicket(e) {
  e.preventDefault();
  const btn = document.getElementById("submit-btn");
  btn.disabled = true;
  btn.innerHTML = `<span class="spinner"></span> Analysing with AI…`;

  const payload = {
    submitter_name: document.getElementById("name").value.trim(),
    submitter_email: document.getElementById("email").value.trim(),
    title: document.getElementById("title").value.trim(),
    description: document.getElementById("description").value.trim(),
  };

  try {
    const res = await fetch(`${API}/api/tickets`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!res.ok) throw new Error("Server error");
    const ticket = await res.json();

    document.getElementById("result-area").innerHTML = `
      <div class="result-card">
        <h3>✓ Ticket #${ticket.id} submitted</h3>
        <div class="result-meta">
          ${badge("category", ticket.category)}
          ${badge("urgency", ticket.urgency)}
          ${badge("status", ticket.status)}
          <span class="queue-tag">${ticket.assigned_queue}</span>
        </div>
        <p class="text-muted"><strong>AI Reasoning:</strong> ${escHtml(ticket.ai_reasoning)}</p>
        <p class="text-muted" style="margin-top:10px;"><strong>Suggested response drafted:</strong></p>
        <div class="result-response">${escHtml(ticket.suggested_response)}</div>
        <div style="margin-top:16px;display:flex;gap:10px;">
          <a href="/" class="btn btn-primary btn-sm">View Dashboard</a>
          <button class="btn btn-secondary btn-sm" onclick="resetForm()">Submit Another</button>
        </div>
      </div>`;

    document.getElementById("ticket-form").reset();
  } catch (err) {
    document.getElementById("result-area").innerHTML = `
      <div class="result-card" style="background:#fff5f5;border-color:#fed7d7;">
        <h3 style="color:#c53030;">Submission failed</h3>
        <p class="text-muted">Please check your API key and try again.</p>
      </div>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "Submit Ticket";
  }
}

function resetForm() {
  document.getElementById("result-area").innerHTML = "";
  document.getElementById("ticket-form").reset();
}

function escHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}
