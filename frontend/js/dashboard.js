const API = "";
let currentTicketId = null;

function timeAgo(dateStr) {
  const diff = (Date.now() - new Date(dateStr + "Z")) / 1000;
  if (diff < 60) return "just now";
  if (diff < 3600) return `${Math.floor(diff / 60)}m ago`;
  if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`;
  return `${Math.floor(diff / 86400)}d ago`;
}

function badge(cls, value) {
  return `<span class="badge badge-${value}">${value.replace("_", " ")}</span>`;
}

async function loadStats() {
  try {
    const res = await fetch(`${API}/api/stats`);
    const s = await res.json();
    document.getElementById("stat-total").textContent = s.total;
    document.getElementById("stat-open").textContent = s.by_status["open"] || 0;
    document.getElementById("stat-urgent").textContent =
      (s.by_urgency["high"] || 0) + (s.by_urgency["critical"] || 0);
    document.getElementById("stat-resolved").textContent = s.by_status["resolved"] || 0;
  } catch {}
}

async function loadTickets() {
  const status = document.getElementById("filter-status").value;
  const urgency = document.getElementById("filter-urgency").value;
  const category = document.getElementById("filter-category").value;

  const params = new URLSearchParams();
  if (status) params.set("status", status);
  if (urgency) params.set("urgency", urgency);
  if (category) params.set("category", category);

  const res = await fetch(`${API}/api/tickets?${params}`);
  const tickets = await res.json();

  const tbody = document.getElementById("tickets-body");
  if (!tickets.length) {
    tbody.innerHTML = `<tr><td colspan="7"><div class="empty-state"><h3>No tickets found</h3><p>Try adjusting the filters or submit a new ticket.</p></div></td></tr>`;
    return;
  }

  tbody.innerHTML = tickets.map(t => `
    <tr onclick="openModal(${t.id})">
      <td class="text-muted">#${t.id}</td>
      <td>${escHtml(t.title)}</td>
      <td>${badge("category", t.category)}</td>
      <td>${badge("urgency", t.urgency)}</td>
      <td><span class="queue-tag">${t.assigned_queue}</span></td>
      <td>${badge("status", t.status)}</td>
      <td class="text-muted">${timeAgo(t.created_at)}</td>
    </tr>`).join("");

  document.getElementById("last-updated").textContent = `Updated ${timeAgo(new Date().toISOString().slice(0, -1))}`;
}

function applyFilters() { loadTickets(); }

function resetFilters() {
  document.getElementById("filter-status").value = "";
  document.getElementById("filter-urgency").value = "";
  document.getElementById("filter-category").value = "";
  loadTickets();
}

async function openModal(id) {
  currentTicketId = id;
  const res = await fetch(`${API}/api/tickets/${id}`);
  const t = await res.json();

  document.getElementById("modal-title").textContent = escHtml(t.title);
  document.getElementById("modal-submitter").textContent =
    `${escHtml(t.submitter_name)} · ${escHtml(t.submitter_email)} · ${timeAgo(t.created_at)}`;
  document.getElementById("modal-description").textContent = t.description;
  document.getElementById("modal-meta").innerHTML =
    badge("category", t.category) + badge("urgency", t.urgency) + badge("status", t.status) +
    `<span class="queue-tag">${t.assigned_queue}</span>`;
  document.getElementById("modal-ai").innerHTML =
    `<p><strong>Category:</strong> ${t.category} &nbsp;|&nbsp; <strong>Urgency:</strong> ${t.urgency}</p>` +
    `<p><strong>Queue:</strong> ${t.assigned_queue}</p>` +
    `<p><strong>Reasoning:</strong> ${escHtml(t.ai_reasoning)}</p>`;
  document.getElementById("modal-response-text").textContent = t.suggested_response;
  document.getElementById("modal-status-select").value = t.status;

  document.getElementById("modal-overlay").classList.add("open");
}

function closeModal(e) {
  if (!e || e.target === document.getElementById("modal-overlay")) {
    document.getElementById("modal-overlay").classList.remove("open");
    currentTicketId = null;
  }
}

async function saveStatus() {
  if (!currentTicketId) return;
  const status = document.getElementById("modal-status-select").value;
  await fetch(`${API}/api/tickets/${currentTicketId}/status`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status }),
  });
  document.getElementById("modal-overlay").classList.remove("open");
  await Promise.all([loadStats(), loadTickets()]);
}

function copyResponse() {
  const text = document.getElementById("modal-response-text").textContent;
  navigator.clipboard.writeText(text).then(() => {
    const btn = document.querySelector(".copy-btn");
    btn.textContent = "Copied!";
    setTimeout(() => { btn.textContent = "Copy"; }, 1500);
  });
}

function escHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

(async () => { await Promise.all([loadStats(), loadTickets()]); })();
