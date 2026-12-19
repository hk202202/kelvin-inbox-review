const LABELS = {
  draft_for_review: "Draft for review",
  hold_for_human: "Hold for a person",
  route_elsewhere: "Route elsewhere",
};

const COUNT_CLASS = {
  Messages: "messages",
  Drafts: "drafts",
  Holds: "holds",
  Routed: "routed",
};

const COUNT_FILTER = {
  messages: "all",
  drafts: "draft_for_review",
  holds: "hold_for_human",
  routed: "route_elsewhere",
};

const state = {
  pack: null,
  filter: "all",
  selectedId: null,
};

function $(id) {
  return document.getElementById(id);
}

function visibleMessages() {
  const messages = state.pack.messages;
  if (state.filter === "all") {
    return messages;
  }
  return messages.filter((item) => item.disposition === state.filter);
}

function renderCounts() {
  const counts = state.pack.counts;
  $("counts").innerHTML = [
    ["Messages", state.pack.message_count],
    ["Drafts", counts.draft_for_review || 0],
    ["Holds", counts.hold_for_human || 0],
    ["Routed", counts.route_elsewhere || 0],
  ]
    .map(([label, value]) => {
      const tone = COUNT_CLASS[label];
      const filter = COUNT_FILTER[tone];
      const active = state.filter === filter ? "active" : "";
      return `<button type="button" class="count ${tone} ${active}" data-filter="${filter}" aria-pressed="${state.filter === filter}">
        <span>${label}</span><strong>${value}</strong>
      </button>`;
    })
    .join("");
  $("stamp").textContent = `Export ${state.pack.export_at}. Sent: no.`;
}

function renderList() {
  const items = visibleMessages();
  $("list").innerHTML = items
    .map((item) => {
      const selected = item.id === state.selectedId ? "selected" : "";
      return `<li>
        <button type="button" class="${selected} ${item.disposition}" data-id="${item.id}">
          <div class="row-top">
            <strong>${escapeHtml(item.id)}</strong>
            <span class="tag ${item.disposition}">${LABELS[item.disposition]}</span>
          </div>
          <div class="subject">${escapeHtml(item.subject_redacted)}</div>
        </button>
      </li>`;
    })
    .join("");
}

function renderDetail() {
  const item = state.pack.messages.find((message) => message.id === state.selectedId);
  if (!item) {
    $("detail").innerHTML =
      '<p class="empty">Select a message to see the redacted email and the decision.</p>';
    return;
  }

  const ticket = item.matched_ticket ? item.matched_ticket.ticket : "none";
  const draft = item.draft_reply
    ? item.draft_reply
    : "No draft. A person needs to handle this.";
  const draftClass = item.draft_reply ? "draft" : "hold";

  $("detail").innerHTML = `
    <p class="tag ${item.disposition}">${LABELS[item.disposition]}</p>
    <h2>${escapeHtml(item.id)} · ${escapeHtml(item.subject_redacted)}</h2>
    <p class="meta">${escapeHtml(item.received)} · ticket ${escapeHtml(ticket)} · ${escapeHtml(item.intent)}</p>
    <div class="block">
      <h3>Redacted email</h3>
      <pre>${escapeHtml(item.body_redacted)}</pre>
    </div>
    <div class="block">
      <h3>Why</h3>
      <p class="reason">${escapeHtml(item.reason)}</p>
    </div>
    <div class="block">
      <h3>Facts used</h3>
      ${
        item.facts_used.length
          ? `<ul class="facts">${item.facts_used
              .map((fact) => `<li>${escapeHtml(fact)}</li>`)
              .join("")}</ul>`
          : "<p>none</p>"
      }
    </div>
    <div class="block ${draftClass}">
      <h3>Draft for review</h3>
      <pre>${escapeHtml(draft)}</pre>
    </div>
  `;
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function setFilter(filter) {
  state.filter = filter;
  document.querySelectorAll(".toolbar button").forEach((item) => {
    item.classList.toggle("active", item.dataset.filter === filter);
  });
  const visible = visibleMessages();
  if (!visible.some((item) => item.id === state.selectedId)) {
    state.selectedId = visible[0] ? visible[0].id : null;
  }
  render();
}

function render() {
  renderCounts();
  renderList();
  renderDetail();
}

async function loadPack() {
  const response = await fetch("/api/review");
  if (!response.ok) {
    $("stamp").textContent = "The review pack could not be loaded.";
    return;
  }
  state.pack = await response.json();
  state.selectedId = state.pack.messages[0].id;
  render();
}

document.querySelector(".toolbar").addEventListener("click", (event) => {
  const button = event.target.closest("button[data-filter]");
  if (!button) {
    return;
  }
  setFilter(button.dataset.filter);
});

$("counts").addEventListener("click", (event) => {
  const button = event.target.closest("button[data-filter]");
  if (!button) {
    return;
  }
  setFilter(button.dataset.filter);
});

$("list").addEventListener("click", (event) => {
  const button = event.target.closest("button[data-id]");
  if (!button) {
    return;
  }
  state.selectedId = button.dataset.id;
  render();
});

loadPack();
