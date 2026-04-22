# IT Helpdesk Ticket Automation

An AI-powered IT support ticket triage system that automatically classifies, prioritises, and drafts responses for incoming support requests.

![Dashboard](screenshot.png)

---

## What I Built

A full-stack web application that replicates a real-world IT helpdesk workflow. When a staff member submits a support ticket, an AI pipeline processes it automatically — classifying the issue, assigning urgency, routing it to the right team, and drafting a professional first response — before any human agent has to read it.

**Key outcomes:**
- Eliminates manual triage time for incoming tickets
- Ensures consistent urgency scoring across all tickets
- Provides agents with a ready-to-send response, reducing handling time
- Routes tickets to the correct queue automatically using workflow logic

---

## Features

- **Ticket submission** form with real-time AI processing (~2-3 seconds)
- **Auto-classification** into category (Hardware / Software / Network / Access / General) and urgency (Low / Medium / High / Critical)
- **Automated routing** to support queues based on category and urgency matrix
- **Suggested response generation** — professional draft ready for the agent to review and send
- **Dashboard** with live stats, filters by status / urgency / category
- **Ticket detail modal** showing AI reasoning, suggested response with one-click copy, and status controls
- 10 realistic IT support demo tickets pre-loaded

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python · FastAPI |
| AI | Anthropic API (`claude-sonnet-4-6`) |
| Database | SQLite · SQLAlchemy (async) |
| Frontend | HTML · CSS · Vanilla JavaScript |
| Server | Uvicorn |

---

## How the AI Pipeline Works

```
Staff submits ticket
        │
        ▼
   Classifier        Claude reads title + description →
                     returns category, urgency, reasoning
        │
        ▼
   Router            Rule-based matrix assigns the correct
                     support queue (no LLM needed here)
        │
        ▼
   Responder         Claude drafts a professional first
                     response tailored to the issue type
        │
        ▼
   Ticket stored in DB and visible on dashboard instantly
```

**Routing matrix:**

| Urgency | Category | Assigned Queue |
|---------|----------|----------------|
| Critical | Any | `escalation_team` |
| High | Hardware | `hardware_priority` |
| High | Software | `software_priority` |
| High | Network | `network_priority` |
| High | Access | `access_team` |
| Medium / Low | Hardware | `hardware_standard` |
| Medium / Low | Software | `software_standard` |
| Medium / Low | Network | `network_standard` |
| Any | Access | `access_team` |
| Any | General | `it_support_general` |

---

## Project Structure

```
├── backend/
│   ├── main.py               # FastAPI app, CORS, static file serving
│   ├── models.py             # SQLAlchemy ORM model
│   ├── schemas.py            # Pydantic request/response schemas
│   ├── routers/
│   │   └── tickets.py        # All API endpoints
│   └── services/
│       ├── classifier.py     # LLM classification call
│       ├── responder.py      # LLM response generation call
│       └── router.py         # Routing matrix logic
├── frontend/
│   ├── index.html            # Dashboard
│   ├── submit.html           # Ticket submission form
│   ├── css/styles.css
│   └── js/
│       ├── dashboard.js
│       └── submit.js
├── seed.py                   # Populates DB with demo tickets
└── requirements.txt
```

---

## Getting Started

### Prerequisites
- Python 3.11+
- An Anthropic API key — get one at [console.anthropic.com](https://console.anthropic.com)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/it-helpdesk-automation.git
cd it-helpdesk-automation

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your API key
echo "ANTHROPIC_API_KEY=your_key_here" > .env

# 4. Seed demo data (optional)
python seed.py

# 5. Start the server
python -m uvicorn backend.main:app --reload
```

Open **http://localhost:8000**

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/tickets` | Submit ticket — triggers full AI pipeline |
| `GET` | `/api/tickets` | List tickets (filter by status, urgency, category) |
| `GET` | `/api/tickets/{id}` | Single ticket detail |
| `PATCH` | `/api/tickets/{id}/status` | Update status |
| `POST` | `/api/tickets/{id}/regenerate` | Re-run AI classification and response |
| `GET` | `/api/stats` | Dashboard statistics |

Interactive docs at **http://localhost:8000/docs**
