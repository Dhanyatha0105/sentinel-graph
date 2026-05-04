# 🏆 SRIJAN 2026 — Best Problem Statement Analysis for You

**Hackathon**: Srijan 2026 by Atos Global IT Solutions
**Deadline**: Stage 1 PPT submission by **Feb 25, 2026**
**Prizes**: Cash + Internship/PPI at Atos

---

## Your GitHub Skill Profile (20 repos analyzed)

| Skill Area | Projects | Strength |
|---|---|---|
| **AI/LLM & RAG** | neuro-rag-assistant, llm-medical-chatbot | ⭐⭐⭐⭐⭐ |
| **Anomaly Detection & Scoring** | smurfing-hunter (risk scoring, pattern detection) | ⭐⭐⭐⭐⭐ |
| **Digital Twins & Simulation** | 5G-Fronthaul-Network-Optimizer-Digital-Twin | ⭐⭐⭐⭐⭐ |
| **NLP / Classification** | fake-news-detector-ml | ⭐⭐⭐⭐ |
| **ML Pipelines & Data Science** | water-potability-prediction-ml, AgriSense AI, applied-data-science-capstone | ⭐⭐⭐⭐ |
| **Computer Vision** | Differentiable-Scan-to-BIM (v1 & v2), GenAI-motion-benchmarks, kornia | ⭐⭐⭐⭐ |
| **Security / Crypto** | cryptography-principles-demo | ⭐⭐⭐ |
| **Web Apps / Dashboards** | realest-real-estate-app, 5G dashboards, AgriSense dashboard | ⭐⭐⭐⭐ |
| **Blockchain Analytics** | smurfing-hunter | ⭐⭐⭐⭐ |

---

## 🥇 TOP RECOMMENDATION: PS #2 — Intelligent Auto-Handling of Support Tickets with Confidence-Based HITL

### Why This Is Your Best Shot to Win

> [!IMPORTANT]
> This problem statement maps almost 1:1 to your strongest combined skills: **AI-driven classification**, **confidence-based scoring**, **explainable decision-making**, and **RAG-powered knowledge retrieval**.

#### Direct Skill Mapping

```mermaid
graph LR
    A["smurfing-hunter<br>Risk Scoring 0-100"] --> D["Ticket Confidence<br>Scoring System"]
    B["neuro-rag-assistant<br>RAG + Local LLM"] --> E["Knowledge Base<br>Search for Known Issues"]
    C["fake-news-detector<br>NLP Classification"] --> F["Ticket Classification<br>& Categorization"]
    B --> G["Explainability &<br>Citation Tracking"]
    A --> H["Pattern Detection<br>for Repeated Tickets"]
```

| What They Want | What You Already Have |
|---|---|
| Classify incoming tickets using AI | `fake-news-detector-ml` — end-to-end NLP text classifier |
| Identify known issues from historical data & knowledge bases | `neuro-rag-assistant` — RAG with FAISS vector search, citation tracking |
| Confidence scores for auto-resolution | `smurfing-hunter` — weighted suspicion scoring model (0-100) |
| Explainability of AI decisions | `neuro-rag-assistant` — returns source chunks used for answers |
| Escalate complex tickets to human agents | `smurfing-hunter` — threshold-based detection with human review |
| Enterprise governance & auditability | Crypto demo + scoring model transparency |

#### Why You'll Win

1. **You have working code for every component** — not just slides, but a real MVP path
2. **Confidence-based Human-in-the-Loop** is literally what your smurfing-hunter does: auto-flag when score > threshold, escalate when uncertain
3. **RAG for knowledge base** is your strongest skill — you've built two RAG systems (neuro + medical)
4. **The judges want Innovation + Industry Impact** — your approach combines anomaly detection scoring with RAG, which is genuinely novel for ticket handling

#### Your MVP Architecture

```mermaid
graph TD
    A[Incoming Support Ticket] --> B[NLP Classifier<br>Category + Priority]
    B --> C[RAG Knowledge Search<br>FAISS + Historical Data]
    C --> D{Confidence Score<br>0-100}
    D -->|Score ≥ 85| E[Auto-Resolve<br>+ Log Decision]
    D -->|40 < Score < 85| F[Suggest Resolution<br>to Human Agent]
    D -->|Score ≤ 40| G[Escalate to Expert<br>Full Manual Review]
    E --> H[Audit Trail<br>Explainable Report]
    F --> H
    G --> H
```

---

## 🥈 STRONG ALTERNATIVE: PS #4 — Digital Twin of the Workforce

### Why It Fits

- You literally built a **Digital Twin** for 5G networks with simulation dashboards, what-if analysis, and interactive visualization
- The 5G project has 4 dashboards, 3D topology viewer, and scenario simulation — directly transferable concepts
- You'd be simulating **workplace tool impact on productivity** instead of **network capacity impact on infrastructure**

| What They Want | What You Have |
|---|---|
| Simulate scenarios before implementation | 5G Digital Twin — What-If Simulation |
| Predict impact on productivity/experience | 5G — capacity optimization predictions |
| Interactive dashboards for decision makers | 5G — 4 dashboards for different audiences |
| Test changes before rollout | 5G — Test Simulator interface |

> [!WARNING]
> The scope is narrow (workplace tools only, no HR/compensation), and the judges may expect domain expertise in workplace productivity tools. Your 5G domain is different context.

---

## 🥉 OTHER VIABLE OPTIONS

### PS #8 — AI-Driven Application Support & Operations

Similar to PS #2 but broader (predict incidents, root cause, recommend fixes). Your RAG + scoring skills apply, but PS #2 is a tighter, more specific fit that lets you showcase depth over breadth.

### PS #14 — GenAI Cloud Security Copilot for Risk & Cost Optimization

Your smurfing-hunter's risk scoring + dashboard visualization could adapt here. Simulated datasets are explicitly allowed. However, you lack cloud infrastructure expertise in your repos.

### PS #11 — AI-Driven Identity Risk Scoring for Adaptive Access

Your smurfing-hunter's suspicion scoring (weighted formula, behavioral analysis) maps directly to identity risk scoring. Open/simulated datasets allowed. Less competitive because fewer teams will pick it.

---

## ❌ Avoid These

| Problem Statement | Why Not |
|---|---|
| PS #3 (SAP ERP Monitoring) | SAP-specific domain expertise required |
| PS #5 (AI Release Testing) | Jira/DevOps integration focus, not your domain |
| PS #6 (AI-Native Intent Dev) | Very abstract, hard to demo as MVP |
| PS #7 (Headless Apps) | Architecture problem, not AI/ML focused |
| PS #9 (Fake Call Detection) | Mobile/on-device ML — different skill set |
| PS #10 (Passwordless Auth) | Hardware/biometric focus |
| PS #15 (Supply Chain Security) | CLI/IDE plugin, niche security tooling |
| PS #16 (Cloud IAM Retail) | AWS-specific, retail domain |

---

## 🎯 Final Verdict

> [!TIP]
> **Go with PS #2 — Intelligent Auto-Handling of Support Tickets with Confidence-Based HITL.**
>
> You have the strongest possible alignment: RAG systems, confidence scoring, NLP classification, explainability, and threshold-based human escalation. Every single component maps to an existing project you've built. This gives you the fastest path to a compelling PPT now AND a working MVP in Stage 2.

### PPT Slide Structure (4 slides max)

| Slide | Content |
|---|---|
| **1. Proposed Solution** | AI ticket handler with 3-tier confidence routing (auto-resolve, suggest, escalate). RAG-powered knowledge base search with citation. |
| **2. Innovation** | Weighted confidence scoring (not simple thresholds), explainable AI decisions with source attribution, continuous learning from resolved tickets. |
| **3. Technology Design** | Architecture diagram: NLP classifier → RAG/FAISS → Confidence scorer → HITL routing. Stack: Python, LangChain, FAISS, Streamlit dashboard. |
| **4. Industry Impact** | Reduce L1 ticket volume by ~60%, faster SLA compliance, audit-ready explainability, scalable to any enterprise support org. |
