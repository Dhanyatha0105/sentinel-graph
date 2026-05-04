# Demo Script — Sentinel-Graph
## Word-for-Word · ~4 Minutes

---

### ACT 1 — Face Cam (45 seconds)

*[Face cam. Speak directly.]*

"Picture this: an attacker has your employee's password. They log in from the right city, at the right time, and access only what that employee is allowed to. Every policy passes. Every rule is cleared. Your system sees a completely normal Tuesday.

That's 68% of real breaches — and every tool you're using today was designed for a different threat. 

We're team Velosta, and we built Sentinel-Graph to close that gap. Instead of asking 'is this normal for you?' — we ask 'is this normal for people like you?'.
and Every user is a node in a behavioral identity graph, and every login gets scored across five signals — peer deviation, geo velocity, temporal anomaly, device trust, and entity affinity — all combined against their functional peer group in under 15 milliseconds.

And it works — 97% of attacks caught, false alarm rate four times lower than the best ML approach, and it plugs directly into Evidian Orbion so we score and Orbion enforces. Let me show you how it looks."

---

### ACT 2 — Live Feed (55 seconds)

*[Switch to dashboard. Live Feed is the default view.]*

"Okay so this is the Sentinel-Graph engine, running live right now.

We've got 500 users being scored in real time, the engine has auto-discovered 4 peer groups, scored over 5,000 events, and out of those, 76 confirmed attacks have been detected.

*[Point to green dot in header]*

And you can see up here — the GraphSAGE model is loaded and the engine is fully operational.

*[Point to Live Event Stream table — wait for a green flash row]*

Now, every 3 seconds, new events hit the top of this table — you'll want to watch for that green flash. Each row is a real access event: the user, the resource they're touching, the risk score the engine assigned, and then the final decision — whether that's Allow, Step-Up MFA, Block Alert, or Block SOC.

*[Point to Decision Distribution donut]*

And what's really interesting here is you can see the engine is being very surgical about it. The vast majority of events are just allowed through without any friction. It only escalates when something is genuinely anomalous — and not just unusual for that one user, but unusual compared to their entire peer group.

*[Point to Signal Vector Analysis bars on the right]*

So over here on the right, these five bars are the actual signals firing in real time — Peer Deviation, Geo Velocity, Temporal Anomaly, Device Trust, Entity Affinity — all updating live as events come through."

---

### ACT 3 — User Risk (40 seconds)

*[Click 'User Risk' tab]*

"Alright, so now let me pull up a specific user and show you what that actually looks like in practice.

*[Scroll to 'Top Users by Risk', click one of the red high-risk cards]*

So this user has been flagged as high risk. Watch what loads up.

*[Point to Risk Score Timeline chart]*

So this is essentially their behavioral fingerprint over time. You can see exactly when their risk started spiking — and that spike is the moment the engine detected anomalous behavior against their peer group baseline. Everything before that point was scoring completely normal, which is kind of the whole point.

*[Point to Event History table]*

And then down here, every single access event is listed — timestamped, scored, with the full decision attached. So this is exactly what a SOC analyst sees the moment an alert fires. There's no raw log digging, no jumping between tools. All the context is already right there waiting for them.

Oh, and one more thing — new employees on day one have zero history. We handle that by embedding them into the graph using their role, department, and permissions. So they get a peer group baseline immediately, from day one. There's no cold start problem."

---

### ACT 4 — Peer Map (45 seconds)

*[Click 'Peer Map' tab]*

"So this is the identity graph, and I think this is honestly the coolest part. Every node is a user, and they're clustered by behavioral similarity — not by org chart, not by job title, but purely by how they actually behave in the system.

*[Drag a node]*

And it's fully interactive — so you can drag nodes around, it's a real force-directed layout with actual graph topology underneath.

*[Click any node]*

Now when I click on a user, I get this radar chart showing all five signals live. And I can see in one glance which specific signal is elevated. Is it their location? Their timing? Their device? So I know exactly where to start investigating without having to dig through anything.

*[Point to peer group table at bottom]*

And then down here at the bottom, you can see every peer group laid out — their average risk score, department mapping, and some sample members. So this is essentially what our GraphSAGE model learned. It's a two-layer graph neural network trained on the full identity graph, and it produces a behavioral embedding for every single user. And the grouping itself — that's Louvain community detection. No manual labelling, no configuration, it just figures it out."

---

### ACT 5 — Geo Anomaly (20 seconds)

*[Click 'Geo Anomaly' tab]*

"Okay so this is the geographic intelligence view — every city where access events originated, ranked by their average risk score.

*[Point to the top rows]*

So cities that consistently show up as high risk feed directly into the Geo Velocity signal. And impossible travel is completely automatic — so if a user authenticates from Mumbai and then from London within two hours, they get flagged immediately, the score spikes, and the decision gets escalated without anyone having to do anything."

---

### ACT 6 — Compliance (20 seconds)

*[Click 'Compliance' tab]*

"And then finally for Atos specifically — NIS2 Article 21 is active, GDPR pseudonymization is active, k-anonymity is enforced, and audit logging is AES-256 encrypted. We're also mapped to ISO 27001, SOC 2 Type II, and the relevant MITRE ATT&CK identity techniques — T1078, T1110, and T1539.

So the way it all connects — Sentinel-Graph talks to Evidian Orbion via SCIM. We score, Orbion enforces. Your existing IGA layer doesn't change at all. We're just making it intelligent."

---

### ACT 7 — Close — Face Cam (25 seconds)

*[Switch back to face cam]*

"So to wrap up — the engine scores 0.993 out of 1.0, meaning it almost never confuses an attack for normal behavior. That translates into real numbers: 85.5% of attacks hard-blocked, 97% flagged or stopped before any damage is done — versus 13% for rule-based systems — all at a 1.3% false positive rate, four times lower than ML-only. At enterprise scale, that's the difference between 500 false alerts a day and 5,000. Under 15 milliseconds per decision. Privacy by design, compliance ready, Evidian integration built in.

The attackers already have the credentials. The only question is whether your system is smart enough to know something is still wrong.

We built the engine that answers that. Thank you."

---

## Q&A Cheat Sheet

| Question | Answer |
|---|---|
| "How is this different from Okta or Azure AD?" | So those tools handle authentication — basically, did you log in correctly. We handle what happens after that. It's post-authentication behavioral risk, in real time. So it's complementary, not competing. |
| "What if someone's entire peer group behaves badly?" | So Louvain recomputes clusters dynamically. If a cluster gets compromised, the peer baseline shifts — and then deviation becomes relative to the broader graph, not just the local group. So it self-corrects. |
| "Can it scale to 100,000 users?" | Yeah, so GraphSAGE uses neighbor sampling rather than the full graph, so it scales linearly. And new users get embedded without retraining because it's inductive by design. |
| "What about privacy?" | So it's epsilon-differential privacy plus k-anonymity. No PII ever enters the model, and user IDs are pseudonymized end to end. These are actual mathematical guarantees, not just policy. |
| "How long does it take to deploy?" | Honestly pretty quick — you run the pipeline once, it's under an hour on standard hardware. Docker up and it's live. SCIM configuration to Orbion takes just a few minutes. |
| "False positives are a big problem for security teams." | So we're at 1.3% FPR, which is already very low. But the threshold is also a dial — if your SOC is small, you tighten it for higher precision. If you want higher recall, you loosen it. It's fully configurable per org. |
| "What's your precision?" | 51.2% — we deliberately optimize for recall over precision. A missed attack costs orders of magnitude more than a false block. The 1.3% FPR means only 1 in 79 legitimate events gets incorrectly blocked, which is operationally very manageable. The threshold is configurable to trade precision for recall based on your SOC capacity. |
