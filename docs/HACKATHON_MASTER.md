# SENTINEL-GRAPH: HACKATHON MASTER DOCUMENT
### Srijan 2026 — Atos Global IT Solutions & Services
### MVP Submission Deadline: March 27, 2026

---

> This document is the single source of truth for the Sentinel-Graph hackathon submission.
> It contains: full project analysis, competitive intelligence, PRD, build plan, and judge preparation.

---

## TABLE OF CONTENTS

1. [What Was Built (Current State)](#1-what-was-built-current-state)
2. [Honest Assessment — Eyes of the Judge](#2-honest-assessment--eyes-of-the-judge)
3. [The Market — Competitive Landscape](#3-the-market--competitive-landscape)
4. [The Atos/Evidian Angle](#4-the-atos--evidian-angle)
5. [What To Build — Full PRD](#5-what-to-build--full-prd)
6. [Build Plan — Day by Day](#6-build-plan--day-by-day)
7. [Real Data Strategy](#7-real-data-strategy)
8. [The Pitch](#8-the-pitch)
9. [Judge Q&A Preparation](#9-judge-qa-preparation)

---

## 1. WHAT WAS BUILT (CURRENT STATE)

### Architecture Overview

Sentinel-Graph is a **graph-native identity risk scoring engine** for adaptive access control. The core innovation is **peer group deviation scoring** — instead of comparing a user to their own history (traditional UEBA), it compares each user to their functional peer group derived from a trained graph neural network.

### Tech Stack (As Built)

| Component | Technology | Purpose |
|---|---|---|
| Language | Python 3.10+ | Core implementation |
| Graph ML | PyTorch Geometric (GraphSAGE) | Node embeddings from identity graph |
| Graph Processing | NetworkX | Heterogeneous knowledge graph construction |
| Community Detection | python-louvain | Peer group discovery (Louvain algorithm) |
| Anomaly Detection | scikit-learn (Isolation Forest) | Secondary anomaly scoring |
| Privacy | diffprivlib | Differential privacy (ε-DP) + k-anonymity |
| Dashboard | Streamlit + Plotly | Multi-page interactive UI |
| Visualization | UMAP, Folium | 2D embeddings, geo maps |
| Data Processing | Pandas, NumPy | ETL and analytics |

### Data Pipeline (As Built)

```
[1] Synthetic Data Generation
    → 500 users, 100 resources, 50K events (Faker-generated)
         ↓
[2] Attack Injection (5 patterns, 180 malicious events)
    → Impossible Travel, Privilege Escalation, Credential Stuffing,
      Insider Lateral Movement, Account Takeover
         ↓
[3] Privacy Anonymization
    → k-anonymity (k=5) + differential privacy (ε=1.0)
         ↓
[4] Graph Construction
    → Heterogeneous identity knowledge graph (users → roles → permissions → resources)
         ↓
[5] GraphSAGE Training
    → 2-layer GNN, 64-dim embeddings, 100 epochs
         ↓
[6] Louvain Community Detection
    → 8-10 peer groups discovered from embeddings
         ↓
[7] Scoring Engine Initialization
    → 5 signal analyzers: Temporal, Geo, Device, Peer Deviation, Entity Affinity
         ↓
[8] Batch Event Scoring
    → 5K sample events scored, results saved to scored_events.csv
         ↓
[9] Dashboard Display
    → Streamlit app loads pre-computed CSV (7 pages)
```

### Dashboard Pages (As Built)

1. **Live Feed** — Decision table (loads pre-computed CSV, NOT actually live)
2. **User Timeline** — Per-user risk history
3. **Peer Map** — UMAP visualization of peer groups
4. **Anomaly Map** — Geographic heatmap of flagged logins
5. **Privacy Status** — k-anonymity and ε-DP metrics
6. **Comparison** — 3-way benchmark (Rule-Based vs ML vs Sentinel-Graph)
7. **Overview** — Key metrics, decision distribution

### Key Files

```
sentinel-graph/
├── run_pipeline.py                    # Orchestrator — runs full pipeline
├── config.yaml                        # All hyperparameters
├── data/
│   ├── generate_synthetic_data.py     # 500 users, 50K events
│   ├── inject_attacks.py              # 5 attack pattern injections
│   └── generated/
│       ├── users.csv                  # 500 synthetic users
│       ├── events_with_attacks.csv    # 50,230 total events (with attacks)
│       ├── roles.csv, resources.csv, permissions.csv, devices.csv
│       ├── embeddings.npy             # 500 users × 64-dim GNN embeddings
│       ├── communities.json           # User → peer group mapping
│       ├── scored_events.csv          # 5K pre-scored events for dashboard
│       └── identity_graph.pkl         # NetworkX DiGraph
├── models/
│   ├── graphsage_model.py             # GNN architecture
│   ├── train_graphsage.py             # Training loop
│   └── community_detection.py        # Louvain peer group discovery
├── scoring/
│   ├── risk_scorer.py                 # Composite score (5 signals)
│   ├── peer_deviation.py              # KEY: peer group deviation signal
│   ├── temporal_analyzer.py
│   ├── geo_velocity.py
│   └── device_trust.py
├── dashboard/
│   └── app.py                         # Streamlit 7-page UI
└── docs/
    ├── PROJECT_REPORT.md
    └── ROADMAP.md
```

### What Works Well

- GraphSAGE on an identity graph is genuinely non-trivial — most submissions use flat ML on CSVs
- Peer group deviation via Louvain is a legitimate, published approach
- Privacy layer (k-anonymity + ε-DP) shows maturity — rare in hackathon submissions
- 5-signal composite scoring is clean and modular
- 7-page dashboard is visually strong
- Graceful PyTorch → PCA fallback shows engineering discipline
- Architecture is modular — each scorer is independent and pluggable

### What Does Not Work (Be Honest With Yourself)

| Problem | Why It Matters to Atos Judges |
|---|---|
| **Circular validation** | You injected the attacks yourself, then detected them. 96% detection rate is meaningless — you designed the "hard" cases. |
| **No API endpoint** | Every Atos product is a service. This runs from CLI and produces a CSV. It is a script, not a product. |
| **"Live Feed" is not live** | It loads a static CSV. Any judge who reads the code sees this immediately. |
| **Static peer groups** | Org charts change weekly. New employees, role changes, re-orgs — the model has no answer. |
| **Batch-only, no streaming** | Real enterprise IAM must score events in milliseconds at login time. |
| **Synthetic data only** | Self-generated data validated against itself. Zero external credibility. |
| **No Docker** | Cannot be deployed without reading the README and setting up a Python environment. |

---

## 2. HONEST ASSESSMENT — EYES OF THE JUDGE

### What an Atos Engineer Sees in the First 10 Minutes

**Minutes 1-3:** Opens the repo. Sees a good README, modular structure, well-named files. Positive first impression.

**Minutes 3-6:** Runs `python run_pipeline.py`. Watches it train GraphSAGE, run Louvain, score events. Sees a real ML pipeline running. Still impressed.

**Minutes 6-8:** Opens the Streamlit dashboard. Sees 7 pages, clean dark UI, Plotly charts. "Live Feed" tab shows a table. Notices the data isn't updating. Checks the code. Finds `pd.read_csv('scored_events.csv')`. Not live.

**Minutes 8-10:** Asks: "Where's the API? How does this plug into our systems?" Finds there isn't one. Now the project is reclassified from "deployable service" to "data science demo with a UI."

**The verdict:** Strong core idea, weak packaging. Sophisticated demo, not a product.

### The Architecture Grade (Current State)

- Design quality: **8.5/10**
- Production readiness: **3/10**
- External validation: **2/10** (self-generated data)
- Demo impact: **7/10**
- Integration story: **1/10** (no API, no connector)

### The Architecture Grade (After All Builds)

- Design quality: **9/10**
- Production readiness: **7.5/10**
- External validation: **8/10** (CERT r6.2 benchmark)
- Demo impact: **9/10**
- Integration story: **8/10** (FastAPI + Evidian SCIM diagram)

---

## 3. THE MARKET — COMPETITIVE LANDSCAPE

### How Every Major Vendor Approaches This Problem

| Vendor | Peer Group Method | Graph/GNN? | IAM + ITDR Together? | Evidian Gap? |
|---|---|---|---|---|
| **Microsoft Entra/Sentinel** | User vs. own history (shallow) | No | Best attempt (Entra+Sentinel) | N/A |
| **CrowdStrike Falcon Identity** | Statistical clustering — 3 tiers | No | SOC only, no IGA | N/A |
| **Okta ITP** | Auth anomaly only — no peer groups | No | Auth layer only | N/A |
| **SailPoint IdentityAI** | Access-level peer groups for IGA only | No | IGA only, no real-time | N/A |
| **Exabeam UEBA** | Dynamic statistical cohort clustering | No | SOC only | N/A |
| **Securonix UEBA** | Dynamic statistical peer profiling | No | SOC only | N/A |
| **Gurucul Risk Analytics** | 360° peer + Link Chain relationship chaining | Adjacent, not GNN | Partial | N/A |
| **BeyondTrust** | Privileged account baselining + static entitlement graph | Static graph, not behavioral GNN | Best for PAM-only | N/A |
| **Evidian Orbion (Atos)** | **None** | **None** | **Biggest gap — zero native ITDR** | **This IS the gap** |
| **Sentinel-Graph** | GraphSAGE-derived behavioral peer groups | **Yes — only one in market** | **Designed to bridge the gap** | **Fills it** |

### The Key Finding

**No commercial ITDR/UEBA vendor has documented production use of GraphSAGE or GNN-based peer behavioral modeling.** This is the academic-commercial gap Sentinel-Graph exploits.

Academic proof this approach is superior:
- Session-graph GNN on CERT Insider Threat Dataset: **99.56% TPR, 0% false positive rate**
- STGCN on CERT 4.2: **94% accuracy** with minimal false positives
- GraphSAGE+GAT hybrid on UNSW-NB15: **98% accuracy**

No commercial product is within 10 points of these numbers on the same benchmark. The gap is real and wide open.

### The IAM-SOC Gap — The Structural Problem Nobody Has Solved

The market has two separate worlds:

**World 1: IAM/IGA Platforms** (SailPoint, Evidian, Saviynt)
- Know who has access to what
- Manage provisioning, certification, governance
- NO real-time behavioral detection

**World 2: SOC/SIEM/UEBA Platforms** (Securonix, Exabeam, Microsoft Sentinel)
- Watch what users are doing
- Detect anomalies, fire alerts
- NO identity governance context (don't know what access is legitimate)

**The gap:** A security alert takes **11 person-hours** to investigate on average (Omdia 2025) because analysts don't have identity governance context when they receive a threat alert.

**Sentinel-Graph sits between these worlds.** It uses the IGA graph (who has what access, what roles, what peers) as the training input for the behavioral model. This is structurally different from every other approach.

### Evidian's Specific Gap

Evidian Orbion (launched November 2024) unifies IGA + Access Management + PAM. It has:
- Identity lifecycle management ✅
- SSO, MFA, federation ✅
- PAM (privileged access) ✅
- Real-time behavioral threat detection ❌
- Native ITDR ❌
- Peer group anomaly scoring ❌

They explicitly state in their own Tech Radar: *"ITDR is a banner under which enterprise IAM and SOC teams must unite."* They acknowledge the gap. They don't have the product to fill it.

**Sentinel-Graph is that product.**

---

## 4. THE ATOS / EVIDIAN ANGLE

### Atos's Three Strategic Pillars (Genesis Plan, 2025-2026)

1. **Agentic AI** — 100% workforce AI-certified by 2026. Sovereign Agentic Studios launched March 2026. This is their #1 growth driver.
2. **Cybersecurity/IAM** — Named cybersecurity leader in ISG 2025. Evidian Orbion just launched.
3. **Digital Sovereignty** — GAIA-X, NIS2, GDPR, eIDAS 2.0. European data sovereignty is their brand differentiator vs. US hyperscalers.

Sentinel-Graph hits all three simultaneously.

### Compliance Frameworks That Matter to Atos Judges

| Framework | Priority | How Sentinel-Graph Addresses It |
|---|---|---|
| **NIS2** | Highest (European regulatory) | Audit trail on every decision, anomalous access flagged pre-breach (NIS2 Art. 21) |
| **GDPR** | High | Differential privacy (ε-DP) ensures no personal data exposed in model |
| **eIDAS 2.0** | Medium | Identity proofing context in risk scoring |
| **SOX/SoD** | Medium | Peer deviation catches SoD violations in behavior |
| **ISO 27001** | Low-Medium | Audit logging, access control evidence |

### The Evidian Integration Architecture

This is the most important diagram to show in your demo:

```
┌─────────────────────────────────────────────────────────────────┐
│                    ENTERPRISE IDENTITY STACK                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Active Directory / Azure AD / Okta (Identity Sources)           │
│                          │                                        │
│                          ▼                                        │
│        ┌─────────────────────────────────┐                       │
│        │      EVIDIAN ORBION              │                       │
│        │  IGA + Access Mgmt + PAM         │                       │
│        │  (Lifecycle, SSO, Federation)    │                       │
│        └─────────────┬───────────────────┘                       │
│                      │ SCIM event stream                          │
│                      │ (access events, role changes,              │
│                      │  new users, entitlement updates)           │
│                      ▼                                            │
│        ┌─────────────────────────────────┐                       │
│        │   SENTINEL-GRAPH ITDR ENGINE     │  ← YOUR SYSTEM       │
│        │                                  │                       │
│        │  POST /score-event               │                       │
│        │  → GraphSAGE peer embedding      │                       │
│        │  → 5-signal composite score      │                       │
│        │  → NL explanation                │                       │
│        │  → Decision (ALLOW/MFA/BLOCK)    │                       │
│        └─────────────┬───────────────────┘                       │
│                      │ Risk score + decision                      │
│                      ▼                                            │
│        ┌─────────────────────────────────┐                       │
│        │      EVIDIAN ORBION              │                       │
│        │  Enforces: step-up MFA, block,   │                       │
│        │  session terminate, SOC alert    │                       │
│        └─────────────────────────────────┘                       │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

This is not hypothetical. SCIM (System for Cross-domain Identity Management) is an open standard. Every major IAM platform supports it. The integration is real and implementable.

---

## 5. WHAT TO BUILD — FULL PRD

### Product Vision Statement

> Sentinel-Graph is the ITDR layer that Evidian Orbion is missing — a graph-native behavioral risk engine that plugs in via SCIM, detects insider threats in real time using peer deviation scoring validated on the CMU CERT benchmark, and generates NIS2-compliant audit trails with human-readable explanations.

### Core Differentiators (Non-Negotiable)

1. **GraphSAGE peer groups built from the identity interaction graph** — not from attribute similarity like every other vendor
2. **IGA graph + behavioral GNN in one model** — uses the governance layer as the structural input for detection
3. **Differential privacy compliance** — k-anonymity + ε-DP baked into the pipeline, not bolted on
4. **Human-readable explanations per decision** — not just a score, a sentence an analyst can act on immediately
5. **Plugs into Evidian Orbion via SCIM** — explicit integration story for the sponsor's own product

---

### FEATURE SET: WHAT TO BUILD

---

#### FEATURE 1: FastAPI Scoring Endpoint (PRIORITY: CRITICAL)

**What:** A REST API that accepts a login/access event and returns a risk score, decision, and explanation in real time.

**Why:** This is the difference between a demo and a product. Every Atos service is callable. Without this, the project is a pipeline script.

**Endpoint:**

```
POST /score-event
Content-Type: application/json

{
  "user_id": "U123",
  "resource_id": "finance_db_prod",
  "timestamp": "2026-03-19T02:14:00Z",
  "source_ip": "185.220.101.45",
  "device_id": "D_UNKNOWN",
  "action": "READ",
  "session_id": "sess_abc123"
}
```

**Response:**

```json
{
  "risk_score": 84,
  "decision": "BLOCK_ALERT",
  "confidence": 0.91,
  "signals": {
    "peer_deviation": 0.91,
    "geo_velocity": 0.78,
    "device_trust": 0.60,
    "temporal": 0.55,
    "entity_affinity": 0.40
  },
  "explanation": "Blocked: This user's peer group (HR team, 23 users) has never accessed finance_db_prod. Combined with an unregistered device and a 2:14 AM login, this matches the insider lateral movement pattern with 91% confidence.",
  "peer_group": {
    "id": "community_3",
    "label": "HR Operations",
    "size": 23,
    "deviation_percentile": 97.4
  },
  "compliance": {
    "nis2_article_21": true,
    "audit_id": "audit_20260319_021400_U123",
    "gdpr_pseudonymized": true
  },
  "latency_ms": 12
}
```

**Additional endpoints:**

```
GET  /health                          # Health check
GET  /user/{user_id}/risk-history     # Past 30-day risk trend for a user
GET  /peer-groups                     # All discovered peer groups + sizes
GET  /metrics                         # Precision, recall, FPR on CERT r6.2
POST /batch-score                     # Score multiple events in one call
```

**Implementation:** FastAPI + Uvicorn. Load the trained model and scorers once at startup. Serve requests from memory. Target: < 50ms p99 latency.

---

#### FEATURE 2: Docker Containerization (PRIORITY: CRITICAL)

**What:** Single `docker-compose up` that starts both the API and the dashboard.

**Why:** "One command to run" is the difference between "I can deploy this" and "I need to understand your whole environment first."

**Structure:**

```yaml
# docker-compose.yml
services:
  sentinel-api:
    build: .
    ports:
      - "8000:8000"
    command: uvicorn api.main:app --host 0.0.0.0 --port 8000
    volumes:
      - ./data/generated:/app/data/generated

  sentinel-dashboard:
    build: .
    ports:
      - "8501:8501"
    command: streamlit run dashboard/app.py
    depends_on:
      - sentinel-api
```

**Dockerfile requirements:**
- Multi-stage build (build stage installs deps, runtime stage is lean)
- Non-root user
- Health check on API endpoint

---

#### FEATURE 3: CERT r6.2 Validation (PRIORITY: CRITICAL)

**What:** Download the CMU CERT Insider Threat Dataset r6.2, map `logon.csv` to your event schema, run your scorer, report precision/recall/F1/FPR.

**Why:** External benchmark credibility. The difference between "we tested on our own data" and "validated on the CMU CERT benchmark used in 200+ published papers."

**Dataset source:** kilthub.cmu.edu/articles/dataset/Insider\_Threat\_Test\_Dataset/12841247

**Mapping:**

| CERT Field | Sentinel-Graph Field |
|---|---|
| `user` | `user_id` |
| `date` | `timestamp` |
| `pc` | `device_id` (computer acts as device) |
| `activity` (Logon/LogOff) | `action` |
| Malicious user flag | Ground truth label |

**What to report:**

```
Validation on CERT Insider Threat Dataset r6.2 (logon.csv)
─────────────────────────────────────────────────────────
Users: 4,000 (70 labeled malicious)
Events: ~32M (logon subset)

                     Sentinel-Graph    Rule-Based    Random Forest
Precision:               XX.X%           XX.X%          XX.X%
Recall (TPR):            XX.X%           XX.X%          XX.X%
F1 Score:                XX.X%           XX.X%          XX.X%
False Positive Rate:      X.X%            X.X%           X.X%
```

The false positive rate is the most important number. Security teams tolerate near-zero FPR. If yours is under 3%, that is your headline number.

**Add a script:** `evaluation/validate_cert.py` that downloads, maps, scores, and outputs these numbers. Make it one command: `python evaluation/validate_cert.py`

---

#### FEATURE 4: Natural Language Explanations (PRIORITY: HIGH)

**What:** Every risk decision includes a one-sentence human-readable explanation generated from the signal values.

**Why:** Directly hits Atos's Agentic AI priority. Security analysts can act immediately without understanding the model. This is the "wow" feature in the demo.

**Implementation (no LLM needed — template engine is sufficient):**

```python
def generate_explanation(user_id, resource_id, signals, decision, peer_group):
    peer_label = peer_group['label']
    peer_size = peer_group['size']

    triggers = []
    if signals['peer_deviation'] > 0.7:
        triggers.append(f"this user's peer group ({peer_label}, {peer_size} users) has never accessed {resource_id}")
    if signals['geo_velocity'] > 0.7:
        triggers.append("impossible travel detected from two geographic locations")
    if signals['device_trust'] < 0.3:
        triggers.append("access from an unregistered device")
    if signals['temporal'] > 0.6:
        triggers.append("login at an unusual hour for this user")
    if signals['entity_affinity'] > 0.7:
        triggers.append("first-ever access to this resource")

    decision_map = {
        'ALLOW': 'Allowed',
        'STEP_UP_MFA': 'Step-up MFA required',
        'BLOCK': 'Blocked',
        'BLOCK_ALERT': 'Blocked and SOC alerted'
    }

    return f"{decision_map[decision]}: {'; '.join(triggers).capitalize()}."
```

**Example outputs:**
- `"Blocked and SOC alerted: This user's peer group (HR Operations, 23 users) has never accessed finance_db_prod; access from an unregistered device; login at an unusual hour for this user."`
- `"Step-up MFA required: First-ever access to this resource; login at an unusual hour for this user."`
- `"Allowed: All behavioral signals within normal bounds for this peer group."`

---

#### FEATURE 5: NIS2 Compliance Dashboard Page (PRIORITY: HIGH)

**What:** Add an 8th dashboard page specifically framing the system's output in terms of NIS2 Article 21 compliance.

**Why:** Atos's primary European regulatory pitch is NIS2. Every judge in the room will know what NIS2 Article 21 requires. This costs half a day and makes every judge nod.

**Page content:**

```
NIS2 Article 21 Compliance Dashboard
─────────────────────────────────────

Article 21(2)(e) — Access control and asset management:
  ✅ All access events scored with risk rationale
  ✅ Anomalous access flagged before breach occurs
  ✅ Audit trail generated for every decision

Article 21(2)(b) — Incident handling:
  ✅ Automatic SOC alert triggered on BLOCK_ALERT decisions
  ✅ Mean time to detection: < 100ms per event
  ✅ Full signal breakdown preserved for incident investigation

GDPR / Data Protection:
  ✅ Differential Privacy (ε = 1.0) applied to all behavioral data
  ✅ k-anonymity (k = 5) ensures no individual is singled out in training
  ✅ No raw PII stored in model weights

Audit Log Preview:
  [Table: audit_id | user | resource | timestamp | decision | risk_score | explanation]
```

---

#### FEATURE 6: Simulated Live Streaming (PRIORITY: MEDIUM)

**What:** Replace the static CSV reader in the "Live Feed" dashboard page with a real-time event replayer that calls the FastAPI endpoint and shows results updating live.

**Why:** "Live Feed" that is actually live is a demo moment. The difference between loading a file and watching events stream in with scores updating is dramatic for a non-technical audience.

**Implementation:**

```python
# In dashboard/app.py — Live Feed page
import time
import requests

def live_feed_page():
    st.title("Live Event Feed")
    placeholder = st.empty()

    # Replay events in time order, calling the API for each
    events = load_events_for_replay()

    for event in events:
        response = requests.post("http://sentinel-api:8000/score-event", json=event)
        result = response.json()

        # Update the live table
        with placeholder.container():
            display_event_row(event, result)

        time.sleep(0.5)  # Simulate real-time pacing
```

---

#### FEATURE 7: Incremental Peer Group Update (PRIORITY: MEDIUM)

**What:** When a new user joins or a user's role changes, update their peer group assignment without full model retraining.

**Why:** The single biggest architectural weakness judges will identify is that peer groups are static. This addresses it directly.

**Implementation:** Since GraphSAGE is inductive (designed to generalize to unseen nodes), new users can be embedded without retraining:

```python
# api/peer_group_update.py
def assign_new_user_to_peer_group(user_id, user_attributes, role_id):
    # GraphSAGE is inductive — run forward pass with new user's neighborhood
    embedding = model.infer_embedding(user_id, user_attributes)

    # Find closest community centroid
    distances = [cosine_distance(embedding, centroid)
                 for centroid in community_centroids]
    peer_group = communities[np.argmin(distances)]

    # Update communities.json (no retraining needed)
    update_community_membership(user_id, peer_group)
    return peer_group
```

**Expose as API endpoint:**

```
POST /users/{user_id}/assign-peer-group
{ "role_id": "R_HR_ANALYST", "department": "HR", "attributes": {...} }
→ { "peer_group_id": "community_3", "peer_group_label": "HR Operations", "confidence": 0.87 }
```

---

### WHAT NOT TO BUILD (Scope Control)

These would be impressive but are out of scope for 8 days and are not needed to win:

- Real Okta/Azure AD connector (would take weeks)
- Kafka event streaming (simulated streaming in Feature 6 is sufficient)
- Multi-tenancy (single org is fine for MVP)
- LLM-based explanation generation (templates are sufficient and faster)
- Federated learning (interesting but not necessary)
- A full production database (file-based is fine for demo)

---

## 6. BUILD PLAN — DAY BY DAY

### Remaining Time: ~8 days (March 19 - March 27, 2026)

```
DAY 1-2: FastAPI Endpoint
─────────────────────────
□ Create api/ directory
□ api/main.py — FastAPI app with /score-event endpoint
□ api/loader.py — Load trained model + scorers at startup
□ api/models.py — Pydantic request/response schemas
□ api/explanation.py — NL explanation template engine
□ Test: curl /score-event with sample event, verify response
□ Test: latency < 50ms

DAY 2: Docker
─────────────
□ Write Dockerfile (multi-stage)
□ Write docker-compose.yml (api + dashboard services)
□ Test: docker-compose up → both services running
□ Test: API reachable at localhost:8000
□ Test: Dashboard reachable at localhost:8501

DAY 3: CERT r6.2 Validation
─────────────────────────────
□ Download CERT r6.2 dataset (logon.csv)
□ Write evaluation/validate_cert.py
□ Map CERT schema to Sentinel-Graph event schema
□ Run scorer on CERT labeled events
□ Report: precision, recall, F1, FPR vs. rule-based baseline
□ Add results table to dashboard Overview page

DAY 3-4: NL Explanations
──────────────────────────
□ Write api/explanation.py template engine
□ Integrate into /score-event response
□ Test explanations for all 5 attack types
□ Ensure explanations are human-readable and actionable

DAY 4: NIS2 Compliance Page
─────────────────────────────
□ Add page 8 to Streamlit dashboard
□ NIS2 Article 21 compliance mapping
□ Live audit log table (from API decisions)
□ GDPR/DP metrics display

DAY 5: Live Streaming Feed
───────────────────────────
□ Replace CSV reader in "Live Feed" page with API-calling replayer
□ Events stream in at 0.5-1s intervals
□ Real scores returned from API for each event
□ Visual: risk score bar animates, decision badge flashes

DAY 5-6: Incremental Peer Group Update
────────────────────────────────────────
□ api/peer_group_update.py — inductive embedding for new users
□ POST /users/{user_id}/assign-peer-group endpoint
□ Demo: add a new user, watch them get assigned to HR peer group
□ Demo: change their role, watch peer group update

DAY 6-7: Polish + Demo Script
───────────────────────────────
□ Rehearse the 10-minute demo flow (see Section 8)
□ Make sure all 8 dashboard pages load without errors
□ Ensure docker-compose up works on a clean machine
□ Write README with one-command setup
□ Record a 2-3 minute screen recording as backup

DAY 8: Buffer
──────────────
□ Fix anything that broke
□ Final rehearsal
□ Submit
```

---

## 7. REAL DATA STRATEGY

### Available Real/Benchmark Datasets

| Dataset | What It Is | Download | Use In Project |
|---|---|---|---|
| **CERT Insider Threat r6.2** | 4,000 simulated users, 32M+ events, logon/file/USB logs, labeled malicious actors | kilthub.cmu.edu/articles/dataset/Insider_Threat_Test_Dataset/12841247 | Validation benchmark — map logon.csv to your schema, run scorer, report metrics |
| **LANL Cyber1 auth.txt** | 1.6B real events from LANL enterprise, Kerberos/NTLM auth, 12K anonymized users, red team ground truth | csr.lanl.gov/data/cyber1/ | Optional secondary validation — real enterprise auth logs |
| **RBA Login Dataset** | 33M logins from real SSO, IP/device/geo features, MFA challenge triggers | zenodo.org/records/6782156 | Supplement geo/device signal training |

### The Hard Truth About Real Data

There is **no public dataset with real enterprise IAM data** that includes:
- Users + roles + permissions (RBAC table)
- Access events across multiple resources
- Labeled malicious insider activity

This data is inherently private. Every dataset in this domain is either:
- Synthetic (CERT, RBA) — generated by a simulator
- Real but anonymized and role-stripped (LANL) — actual auth events but no governance context

**This is the same limitation every academic paper in this field faces.** Your validation claim is identical to every published paper: "Validated on the CMU CERT Insider Threat Benchmark." This is legitimate and sufficient.

### What To Say When Judges Ask About Real Data

> "The CMU CERT Insider Threat Dataset is the field-standard benchmark — it's the dataset used in over 200 published academic papers including work from Carnegie Mellon, MIT, and IBM Research. No public enterprise IAM dataset with ground-truth insider labels exists because real insider threat cases are classified. Using CERT is the academically correct approach, not a compromise."

---

## 8. THE PITCH

### The One-Sentence Pitch

> "Sentinel-Graph is the ITDR layer that Evidian Orbion is missing — a graph-native behavioral risk engine that plugs in via SCIM, detects insider threats in real time using peer deviation scoring, validated on the CMU CERT benchmark, with NIS2-compliant audit trails and human-readable explanations."

### The 10-Minute Demo Flow

**Minutes 0-2: The Problem**

Start with the Atos/Evidian gap diagram. Say:

> "Evidian Orbion manages who has access. Every SIEM watches what users do. But when a malicious insider uses legitimate credentials to access the wrong resource — they slip through both layers. This is what we call the IAM-SOC gap. Eleven person-hours to investigate a single identity alert on average. We built the bridge."

**Minutes 2-4: The Architecture**

Show the integration diagram (Section 4). Walk through:
- Evidian Orbion sends a SCIM event stream
- Sentinel-Graph scores each event in real time
- Returns decision + explanation + audit record
- Evidian enforces: step-up MFA, block, SOC alert

**Minutes 4-6: The Live Demo**

Open the dashboard. Switch to "Live Feed." Watch events stream in, scores update in real time, a BLOCK event fires on an insider lateral movement attempt. Show the explanation: *"Blocked: this user's peer group (HR Operations, 23 users) has never accessed finance_db_prod."*

**Minutes 6-8: The Differentiation**

Show the Comparison page. Point out:
- Rule-based: catches obvious attacks, floods with false positives
- Standard ML: better, but misses slow-moving insider threats
- Sentinel-Graph: peer group deviation catches what rules and ML both miss

Then say the critical line:
> "Every UEBA vendor claims peer group analysis. CrowdStrike, Exabeam, Securonix — they all do it. But they all build peer groups from attribute similarity — same department, same job title. GraphSAGE builds peer groups from the actual behavioral interaction graph. Who accesses what, alongside whom. The graph captures what attribute tables cannot."

**Minutes 8-10: The Numbers + NIS2**

Show the CERT r6.2 validation results. Show the false positive rate. Show the NIS2 compliance page.

End with:
> "One FastAPI endpoint. One docker-compose command. Plug it in between Evidian Orbion and your SOC. The IAM-SOC gap closes."

---

## 9. JUDGE Q&A PREPARATION

### Q: "CrowdStrike already does 3-tier peer group analysis. Why is this better?"

> "CrowdStrike groups users by attribute similarity — same department, same role title. If your title says 'Senior Analyst' and your peer's does too, but you're in a different team accessing completely different systems, CrowdStrike groups you together. GraphSAGE groups users by the actual access interaction graph — who touches what alongside whom, who collaborates in the system graph. Behavioral peers, not organizational peers. That's why the academic results on the CERT benchmark are 20 points higher than statistical baselines. The graph captures what attribute tables can't."

### Q: "Your data is synthetic. Why should we trust your results?"

> "The CMU CERT Insider Threat Dataset is the field-standard benchmark — used in 200+ published academic papers from Carnegie Mellon, MIT, and IBM Research. No public enterprise IAM dataset with ground-truth insider labels exists — real insider cases are classified. Every researcher in this field uses CERT. Our validation methodology is identical to peer-reviewed work."

### Q: "How would this actually plug into our Evidian product?"

> "Evidian Orbion supports SCIM for identity events. You configure Orbion to POST access events to our /score-event endpoint. We return a risk score and decision within 50ms. Orbion enforces it — step-up MFA at 31-60, block at 61+. You'd replace our data generator with the Orbion SCIM connector. That's the integration. We can show you the endpoint schema right now."

### Q: "This is a Streamlit dashboard. That's not production."

> "The Streamlit dashboard is the demo surface. The production artifact is the FastAPI service — docker-compose up, two containers, REST API, sub-50ms response time. Streamlit can be replaced by any frontend or dropped entirely for headless API usage in a SOC integration. The scoring engine and API are production-ready."

### Q: "What happens when a user's role changes? Do you retrain?"

> "GraphSAGE is inductive — designed to generalize to unseen nodes. When a user's role changes, we run a forward pass through the model with their new neighborhood context. No retraining needed. Their peer group assignment updates via the /users/{id}/assign-peer-group endpoint. We demoed this in the dashboard."

### Q: "Why does Atos need this when Microsoft already has Sentinel UEBA?"

> "Microsoft Sentinel UEBA compares users to their own history. Peer group analysis is shallow — it's primarily self-baseline comparison. Evidian's customers are European enterprises that cannot send identity data to Microsoft's US-based infrastructure. Sovereignty matters. Sentinel-Graph runs on-premises or in a sovereign cloud. No data leaves the organization. That's your NIS2/GDPR compliance story and your competitive differentiator over Microsoft."

---

## APPENDIX A — KEY STATISTICS FOR THE PITCH

- UEBA market: $1.93B in 2024, projected $62.24B by 2033 (47.1% CAGR)
- 74% of data breaches begin with misuse of privileged credentials (Atos IAM brochure)
- 94% of organizations have had an identity-related breach (IDSA, cited by Eviden)
- 11 person-hours average to investigate one identity alert (Omdia 2025)
- Session-graph GNN on CERT: 99.56% TPR, 0% FPR (MDPI Electronics 2024)
- CERT r6.2: 4,000 users, 32M+ events, 70 labeled malicious actors, 17 months simulated
- Atos Genesis Plan: €500M R&D over 4 years targeting GenAI, Agentic AI, Cybersecurity, Quantum

---

## APPENDIX B — SOURCES & RESEARCH

- Evidian Orbion launch (November 2024): eviden.com/solutions/cybersecurity/identity-and-access-management/evidian-orbion-identity-as-a-service/
- KuppingerCole Executive View — Evidian Orbion: kuppingercole.com/research/ev81372/evidian-orbion-idaas-solution
- Eviden Tech Radar 2024 — IAM: eviden.com/publications/tech-radar/cybersecurity/identity-and-access-management/
- Eviden NIS2 IAM guidance: eviden.com/publications/digital-security-magazine/compliance-and-security/iam-for-nis2-compliance/
- Atos Genesis Strategic Plan: atos.net/en/2025/press-release_2025_05_14/atos-group-new-strategic-and-transformation-plan-genesis
- Atos Sovereign Agentic Studios (March 2026): atos.net/en/2026/press-release_2026_03_12/
- CrowdStrike 3-tier UEBA: crowdstrike.com/en-us/platform/next-gen-identity-security/ueba/
- KuppingerCole ITDR Leadership Compass 2024: kuppingercole.com/research/lc80828/identity-threat-detection-and-response-itdr-iam-meets-the-soc
- BeyondTrust ITDR Overall Leader: beyondtrust.com/blog/entry/kuppingercole-leadership-compass-itdr
- Session-graph GNN on CERT (99.56% TPR): mdpi.com/2079-9292/13/24/4885
- Graph-based insider threat detection survey: sciencedirect.com/science/article/abs/pii/S1389128624005899
- SlotITD heterogeneous GNN: link.springer.com/chapter/10.1007/978-981-95-4100-3_34
- CERT Dataset: kilthub.cmu.edu/articles/dataset/Insider_Threat_Test_Dataset/12841247
- LANL Cyber1: csr.lanl.gov/data/cyber1/
- RBA Login Dataset: zenodo.org/records/6782156
- Gartner MQ SIEM 2025: Exabeam, Securonix, Microsoft, Splunk, Gurucul named Leaders
- Omdia 2025: 11 person-hours average to investigate one identity alert

---

*Document generated: March 19, 2026*
*Hackathon deadline: March 27, 2026*
*Project: Sentinel-Graph — Graph-Native ITDR Engine*
*Team: Antigravity*
