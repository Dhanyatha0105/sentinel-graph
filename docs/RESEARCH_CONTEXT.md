# Research Context — Consolidated Reference
## For AI Continuity Across Sessions

**Project:** Sentinel-Graph Engine (PS 11: AI-Driven Identity Risk Scoring)

### Selected Problem Statement
**PS 11:** Build a prototype that dynamically evaluates identity risk using login patterns, device signals, location anomalies, and access history to drive adaptive authentication decisions. Constraints: use simulated datasets; comply with privacy standards.

### Competitive Position
- PS 11 estimated at ~2-5% team selection rate (lowest competition)
- Key differentiator: graph-native approach with peer group deviation scoring
- No other hackathon team at student level is likely to implement GNNs for IAM
- Direct alignment with Atos's core IAM service line

### Team Strengths (GitHub Portfolio)
- `smurfing-hunter`: Weighted suspicion scoring (0-100), pattern detection → directly maps to risk scoring
- `neuro-rag-assistant`: RAG capabilities → explainability
- `fake-news-detector-ml`: NLP classification → feature engineering
- `5G-Fronthaul-Network-Optimizer-Digital-Twin`: Digital Twin experience
- `realest-real-estate-app`: Full-stack dashboard experience

### Core Architecture Decisions
1. **GraphSAGE over DeepWalk/Node2Vec**: Inductive learning enables scoring unseen users (new employees, contractors)
2. **Peer Group Deviation over Individual Baseline**: Catches authorized-but-anomalous access patterns that history-only approaches miss
3. **Louvain over K-Means**: Better community detection on graph-structured embeddings
4. **5-Signal Weighted Scoring**: Provides explainability and tunability vs black-box ML
5. **Static HTML Dashboard**: Polished SPA dashboard served directly by FastAPI, no extra server needed

### Key Technical Parameters
- Users: 500, Roles: 30+, Resources: 100+, Events: 50K+
- GraphSAGE: 2-layer, hidden=64, mean aggregation, neighbor sampling [25,10]
- Privacy: k=5, ε=1.0
- Scoring weights: temporal 20%, geo 25%, device 15%, entity 15%, peer 25%
- Decision thresholds: Allow ≤30, MFA 31-60, Block 61-85, Critical 86-100

### Files Reference
All source code is in `sentinel-graph/` with the following packages:
- `data/` — synthetic data generation, attack injection, anonymization
- `graph/` — graph schema, construction, utilities
- `models/` — GraphSAGE, training, community detection, anomaly detection
- `scoring/` — 5 signal scorers + composite + decision engine
- `static/` — Landing page + Dashboard SPA (served by FastAPI)
- `evaluation/` — 3-way approach comparison
- `run_pipeline.py` — single-command execution
