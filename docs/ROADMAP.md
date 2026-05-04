# Sentinel-Graph Engine — Development Roadmap

## Phase 1: Foundation (Data Layer) ✅
- Generate 500 synthetic users across 8 departments
- Create 30+ roles with permission bundles
- Generate 100+ resources with sensitivity levels
- Simulate 50,000+ login events with realistic distributions
- Inject 5 attack patterns (~5% of events)
- Implement k-anonymity (k=5) and differential privacy (ε=1.0)

## Phase 2: Graph Construction ✅
- Define heterogeneous graph schema (User, Role, Permission, Resource)
- Build identity knowledge graph with NetworkX
- Compute frequency×recency edge weights for behavioral edges
- Convert to PyTorch Geometric Data format

## Phase 3: Intelligence Layer ✅
- Implement 2-layer GraphSAGE with mean aggregation (hidden=64)
- Train on link prediction task with negative sampling
- Run Louvain community detection for peer group discovery
- Train Isolation Forest for secondary anomaly detection
- Generate and persist node embeddings

## Phase 4: Scoring Engine ✅
- Temporal analyzer (z-score from typical login hours)
- Geo-velocity analyzer (impossible travel detection)
- Device trust scorer (new/unregistered device penalties)
- Peer group deviation scorer (cosine distance from centroid)
- Entity affinity scorer (first-time resource access)
- Composite risk scorer with weighted signal fusion
- Decision engine (Allow/MFA/Block/SOC mapping)

## Phase 5: Dashboard ✅
- Streamlit multi-page app with dark theme
- Overview with metrics, charts, and signal heatmap
- Live risk feed with filtering and expandable details
- User timeline with peer average comparison
- Peer group UMAP visualization
- Geographic anomaly map with impossible travel arcs
- Privacy compliance status page
- Three-way approach comparison page

## Phase 6: Polish & Submit 🔲
- Run end-to-end pipeline verification
- Record demo video
- Create GitHub repository
- Submit on Unstop

## Future Enhancements
- Temporal Graph Networks (TGN) for time-evolving behavior
- Federated learning for cross-org training
- Real IAM log integration (Okta, Azure AD)
- RL-based scoring weight auto-tuning
- SIEM/SOC integration connectors
