# Sentinel-Graph Engine

> **Graph-Native Identity Intelligence for Adaptive Access Control**

**Live demo:** https://sentinel-graph-two.vercel.app — _Demo: dashboard runs on bundled sample data (no live scoring backend). [Open dashboard](https://sentinel-graph-two.vercel.app/static/dashboard.html)._

## Quick Start

### One-command launch
```bash
./start.sh
```
- Landing Page: http://localhost:8000
- Dashboard: http://localhost:8000/static/dashboard.html
- API Docs: http://localhost:8000/docs

### Docker launch
```bash
# Pipeline must be run first to generate model + data (only needed once)
pip install -r requirements.txt
python run_pipeline.py --no-dash

docker-compose up
```

### Run pipeline manually
```bash
pip install -r requirements.txt
python run_pipeline.py
```

### Validate on CERT benchmark
```bash
# With real CERT r6.2 data in data/cert/:
python evaluation/validate_cert.py

# Demo mode (no data required):
python evaluation/validate_cert.py --mock
```

---

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch Geometric](https://img.shields.io/badge/PyTorch-Geometric-orange.svg)](https://pyg.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-green.svg)](https://fastapi.tiangolo.com/)

**PS 11 — AI-Driven Identity Risk Scoring for Adaptive Access Control**  
*Atos Srijan 2026 Hackathon | Team Velosta*

---

## 🎯 Problem Statement

Static conditional access policies fail to adapt to changing behavior and evolving threats, resulting in unnecessary access blocks or security gaps. **68% of breaches involve compromised credentials** (Verizon DBIR 2025).

## 💡 Our Solution

Sentinel-Graph dynamically evaluates every login using **Graph Neural Networks** and **5 real-time signals** to compute a **risk score (0–100)** that drives adaptive authentication decisions.

```
Login Event → Identity Graph → GraphSAGE → Risk Score → Adaptive Decision
                                                         ├── 0-30:  ✅ Allow
                                                         ├── 31-60: 🔶 Step-Up MFA
                                                         ├── 61-85: 🔴 Block + Alert
                                                         └── 86-100:🚨 Block + SOC
```

### 🏆 Key Innovation: Peer Group Deviation Scoring

Instead of comparing users to their **own history**, we compare them to their **functional peer group** using GraphSAGE embeddings + Louvain community detection.

| Scenario | Rule-Based | ML-Only | Sentinel-Graph |
|----------|-----------|---------|----------------|
| HR user accesses financial DB (has permission) | ✅ Allowed | ✅ Allowed | ⚠️ **Flagged** — no HR peer does this |
| New employee accesses team resources | ❌ Blocked — no baseline | ❌ Blocked — no data | ✅ **Allowed** — all peers do this |
| Admin slowly expands access over weeks | ✅ Allowed — baseline shifted | ✅ Allowed — gradual change | ⚠️ **Flagged** — other admins don't |

> *"We don't just ask 'is this normal for YOU?' — we ask 'is this normal for people LIKE you?'"*

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│  LAYER 5: DASHBOARD + LANDING PAGE              │
│  Live Feed │ Peer Map │ Compliance │ Geo Intel   │
│  Static HTML SPA served by FastAPI              │
├─────────────────────────────────────────────────┤
│  LAYER 4: REST API (FastAPI)                     │
│  /score-event │ /live-events │ /peer-groups      │
│  /metrics │ /user/{id}/risk-history              │
├─────────────────────────────────────────────────┤
│  LAYER 3: SCORING ENGINE                         │
│  Composite Risk Score (0-100)                    │
│  5 Signals: Temporal│Geo│Device│Entity│Peer      │
├─────────────────────────────────────────────────┤
│  LAYER 2: INTELLIGENCE                           │
│  GraphSAGE Embeddings → Louvain Communities      │
│  → Peer Group Deviation Scoring                  │
│  PyTorch Geometric                               │
├─────────────────────────────────────────────────┤
│  LAYER 1: DATA + PRIVACY                         │
│  Simulated IAM Logs (500 users, 50K events)      │
│  k-Anonymity (k=5) + Differential Privacy (ε=1)  │
└─────────────────────────────────────────────────┘
```

## 📊 Scoring Signals

| Signal | Weight | Method |
|--------|--------|--------|
| **Temporal Velocity** | 20% | Z-score deviation from user's typical login hours |
| **Geo-Velocity** | 25% | Impossible travel detection (distance/time > 900 km/h) |
| **Device Trust** | 15% | New/unregistered device penalties |
| **Entity Affinity** | 15% | First-time access to sensitive resources |
| **Peer Alignment** | 25% | Cosine distance from peer group centroid |

## 🔒 Privacy by Design

- **k-Anonymity (k=5)**: Each record indistinguishable from ≥4 others
- **Differential Privacy (ε=1.0)**: Laplace noise during GNN training
- **Data Masking**: No PII stored or displayed. All pseudonymous IDs.
- **GDPR, HIPAA, SOX compliant**

---

## 📁 Project Structure

```
sentinel-graph/
├── start.sh                        # One-command startup script
├── config.yaml                     # All configurable parameters
├── requirements.txt                # Python dependencies
├── run_pipeline.py                 # Master pipeline orchestrator
├── Dockerfile                      # Multi-stage Docker build
├── docker-compose.yml              # docker-compose up
├── api/
│   ├── main.py                     # FastAPI app (8 endpoints + static serving)
│   ├── loader.py                   # Engine loader (model, data, scorers)
│   ├── models.py                   # Pydantic request/response schemas
│   ├── explanation.py              # NL explanation template engine
│   └── peer_group_update.py        # Inductive peer group assignment
├── static/
│   ├── index.html                  # Landing page (hero + features)
│   └── dashboard.html              # Full SPA dashboard (10 views)
├── data/
│   ├── generate_synthetic_data.py  # 500 users, 100+ resources, 50K events
│   ├── inject_attacks.py           # 5 attack patterns
│   ├── anonymizer.py               # k-anonymity + differential privacy
│   └── generated/                  # Pipeline output (CSV, NPY, JSON, PKL)
├── graph/
│   ├── graph_schema.py             # Node/edge type definitions
│   ├── build_graph.py              # Heterogeneous identity graph
│   └── graph_utils.py              # Edge weights, access profiles
├── models/
│   ├── graphsage_model.py          # 2-layer GraphSAGE (PyTorch Geometric)
│   ├── train_graphsage.py          # Link prediction training
│   ├── community_detection.py      # Louvain peer group discovery
│   └── anomaly_detector.py         # Isolation Forest on embeddings
├── scoring/
│   ├── temporal_analyzer.py        # Login time anomaly scoring
│   ├── geo_velocity.py             # Impossible travel detection
│   ├── device_trust.py             # Device fingerprint trust
│   ├── peer_deviation.py           # Peer group deviation (KEY DIFFERENTIATOR)
│   ├── risk_scorer.py              # Composite 5-signal scoring
│   └── decision_engine.py          # Risk → Adaptive decision
├── evaluation/
│   └── compare_approaches.py       # Rule-Based vs ML vs Sentinel-Graph
└── docs/
    ├── HACKATHON_MASTER.md         # Full PRD + pitch + judge Q&A
    ├── PROJECT_REPORT.md           # Comprehensive project report
    ├── ROADMAP.md                  # Development roadmap
    ├── RESEARCH_CONTEXT.md         # Research context
    ├── DEMO_SCRIPT.md              # 4-minute demo narrative
    └── hackathon/                  # Planning materials, PPT, CSV
```

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.10+ |
| Graph ML | PyTorch Geometric (GraphSAGE) |
| Graph Processing | NetworkX + python-louvain |
| Anomaly Detection | scikit-learn (Isolation Forest) |
| Privacy | ε-Differential Privacy, k-Anonymity |
| API | FastAPI + Uvicorn |
| Dashboard | Static HTML SPA (Tailwind, Canvas, SVG) |
| Containerization | Docker + docker-compose |

## 📈 Results

| Metric | Rule-Based | ML-Only | **Sentinel-Graph** |
|--------|-----------|---------|-------------------|
| Recall (Detection Rate) | 13.2% | 84.2% | **85.5%** |
| Precision | 100% | 20.7% | **51.2%** |
| F1 Score | 23.3% | 33.2% | **64.0%** |
| False Positive Rate | 0.0% | 5.0% | **1.3%** |
| AUC-ROC | N/A | ~0.97 | **0.993** |
| New User Handling | ❌ | ❌ | **✅** |
| Insider Threat Detection | ❌ | ❌ | **✅** |
| Privacy Compliance | ❌ | ❌ | **✅** |

---

## 👥 Team Velosta

**Atos Srijan 2026 — PS 11**  
AI-Driven Identity Risk Scoring for Adaptive Access Control

---

*Built with ❤️ for the Atos Srijan 2026 Hackathon*
