"""
Sentinel-Graph — Round 1 PPT Generator
Atos Srijan 2026 | PS 11: AI-Driven Identity Risk Scoring for Adaptive Access Control
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ── Colour Palette ──
BG_DARK      = RGBColor(0x0B, 0x11, 0x20)
BG_CARD      = RGBColor(0x12, 0x1C, 0x30)
BG_CARD_ALT  = RGBColor(0x16, 0x23, 0x3A)
CYAN         = RGBColor(0x00, 0xD4, 0xFF)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GREY   = RGBColor(0xB0, 0xB8, 0xC8)
MED_GREY     = RGBColor(0x7A, 0x85, 0x98)
GREEN        = RGBColor(0x00, 0xC8, 0x53)
YELLOW       = RGBColor(0xFF, 0xD6, 0x00)
RED          = RGBColor(0xFF, 0x17, 0x44)
ORANGE       = RGBColor(0xFF, 0x6B, 0x35)
PURPLE       = RGBColor(0xA0, 0x60, 0xFF)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H

# ── Helpers ──
def add_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, width, height, fill_color, border_color=None, border_width=Pt(0)):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = border_width
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape

def add_text_box(slide, left, top, width, height):
    return slide.shapes.add_textbox(left, top, width, height)

def set_text(tf, text, size=14, bold=False, color=WHITE, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    return p

def add_para(tf, text, size=14, bold=False, color=WHITE, alignment=PP_ALIGN.LEFT, space_before=Pt(4), space_after=Pt(2), font_name="Calibri"):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    p.space_before = space_before
    p.space_after = space_after
    return p

def add_run(p, text, size=14, bold=False, color=WHITE, font_name="Calibri"):
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font_name
    return run

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SLIDE 1: PROPOSED SOLUTION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # blank
add_bg(slide1)

# ── Title ──
tb = add_text_box(slide1, Inches(0.6), Inches(0.3), Inches(12), Inches(0.6))
set_text(tb.text_frame, "SENTINEL-GRAPH", size=32, bold=True, color=CYAN)
add_para(tb.text_frame, "Graph-Native Identity Intelligence for Adaptive Access Control",
         size=16, color=LIGHT_GREY, space_before=Pt(2))

# ── PS Badge ──
badge = add_rect(slide1, Inches(10.8), Inches(0.3), Inches(2), Inches(0.45), BG_CARD, CYAN, Pt(1))
badge_tf = badge.text_frame
badge_tf.word_wrap = True
set_text(badge_tf, "PS 11 | Srijan 2026", size=11, bold=True, color=CYAN, alignment=PP_ALIGN.CENTER)

# ── Problem Box (left) ──
prob_card = add_rect(slide1, Inches(0.6), Inches(1.5), Inches(4.3), Inches(2.6), BG_CARD, RGBColor(0x2A, 0x35, 0x50), Pt(1))
tb = add_text_box(slide1, Inches(0.9), Inches(1.6), Inches(3.8), Inches(0.4))
set_text(tb.text_frame, "THE PROBLEM", size=13, bold=True, color=ORANGE)

tb = add_text_box(slide1, Inches(0.9), Inches(2.05), Inches(3.8), Inches(1.0))
set_text(tb.text_frame, "Static conditional access policies treat every login the same. They can't adapt to changing behavior or evolving threats — causing both security gaps AND unnecessary access blocks.", size=12, color=LIGHT_GREY)

# Stat callout
stat_card = add_rect(slide1, Inches(0.9), Inches(3.15), Inches(3.8), Inches(0.7), RGBColor(0x1A, 0x0A, 0x05), ORANGE, Pt(1))
tb = add_text_box(slide1, Inches(1.1), Inches(3.2), Inches(3.4), Inches(0.6))
set_text(tb.text_frame, "68% of breaches involve compromised credentials", size=13, bold=True, color=ORANGE, alignment=PP_ALIGN.CENTER)
add_para(tb.text_frame, "— Verizon DBIR 2025", size=9, color=MED_GREY, alignment=PP_ALIGN.CENTER)

# ── Solution Box (right) ──
sol_card = add_rect(slide1, Inches(5.2), Inches(1.5), Inches(7.5), Inches(2.6), BG_CARD, RGBColor(0x00, 0x50, 0x70), Pt(1))
tb = add_text_box(slide1, Inches(5.5), Inches(1.6), Inches(7), Inches(0.4))
set_text(tb.text_frame, "OUR APPROACH", size=13, bold=True, color=CYAN)

tb = add_text_box(slide1, Inches(5.5), Inches(2.05), Inches(7), Inches(0.8))
set_text(tb.text_frame, "Sentinel-Graph models the identity ecosystem as a knowledge graph, uses GraphSAGE (GNN) to learn behavioral patterns, and scores risk via peer group deviation — all with provable privacy guarantees.", size=12, color=LIGHT_GREY)

# 4 Signal icons row
signals = [
    ("🕐", "Login Patterns", "Temporal anomalies"),
    ("📱", "Device Signals",  "Trust fingerprinting"),
    ("🌍", "Location",        "Impossible travel"),
    ("📊", "Access History",   "Resource affinity"),
]
for i, (icon, title, desc) in enumerate(signals):
    x = Inches(5.5) + Inches(i * 1.75)
    card = add_rect(slide1, x, Inches(2.9), Inches(1.55), Inches(1.0), BG_CARD_ALT)
    tb = add_text_box(slide1, x + Inches(0.05), Inches(2.95), Inches(1.45), Inches(0.9))
    set_text(tb.text_frame, icon + " " + title, size=11, bold=True, color=WHITE)
    add_para(tb.text_frame, desc, size=9, color=MED_GREY, space_before=Pt(2))

# ── Flow Diagram (bottom) ──
flow_bg = add_rect(slide1, Inches(0.6), Inches(4.4), Inches(12.1), Inches(2.8), BG_CARD, RGBColor(0x2A, 0x35, 0x50), Pt(1))

tb = add_text_box(slide1, Inches(0.9), Inches(4.5), Inches(6), Inches(0.35))
set_text(tb.text_frame, "END-TO-END PIPELINE", size=12, bold=True, color=CYAN)

flow_steps = [
    ("Login Event", "Raw IAM log", LIGHT_GREY),
    ("Identity Graph", "Users→Roles→Perms→Resources", LIGHT_GREY),
    ("GraphSAGE", "Behavioral embeddings", CYAN),
    ("Risk Score", "Composite 0-100", CYAN),
]
for i, (title, desc, col) in enumerate(flow_steps):
    x = Inches(0.9) + Inches(i * 2.6)
    box = add_rect(slide1, x, Inches(4.95), Inches(2.2), Inches(1.0), BG_CARD_ALT, col, Pt(1))
    tb = add_text_box(slide1, x + Inches(0.1), Inches(5.0), Inches(2.0), Inches(0.9))
    set_text(tb.text_frame, title, size=12, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)
    add_para(tb.text_frame, desc, size=9, color=MED_GREY, alignment=PP_ALIGN.CENTER)
    # Arrow between boxes
    if i < 3:
        arrow_x = x + Inches(2.25)
        tb = add_text_box(slide1, arrow_x, Inches(5.15), Inches(0.35), Inches(0.5))
        set_text(tb.text_frame, "→", size=22, bold=True, color=CYAN, alignment=PP_ALIGN.CENTER)

# Decision tiers
decisions = [
    ("0-30: Allow", GREEN),
    ("31-60: Step-Up MFA", YELLOW),
    ("61-85: Block + Alert", RED),
    ("86-100: SOC Alert", RGBColor(0xFF, 0x40, 0x40)),
]
# Arrow from Risk Score to decisions
tb = add_text_box(slide1, Inches(11.0), Inches(5.15), Inches(0.4), Inches(0.5))
set_text(tb.text_frame, "→", size=22, bold=True, color=CYAN, alignment=PP_ALIGN.CENTER)

for i, (text, col) in enumerate(decisions):
    y = Inches(4.95) + Inches(i * 0.52)
    box = add_rect(slide1, Inches(11.3), y, Inches(1.35), Inches(0.45), BG_CARD_ALT, col, Pt(1.5))
    tb = add_text_box(slide1, Inches(11.35), y + Inches(0.02), Inches(1.25), Inches(0.4))
    set_text(tb.text_frame, text, size=9, bold=True, color=col, alignment=PP_ALIGN.CENTER)

# Footer
tb = add_text_box(slide1, Inches(0.6), Inches(7.1), Inches(12), Inches(0.3))
set_text(tb.text_frame, "PS 11: AI-Driven Identity Risk Scoring for Adaptive Access Control  |  Atos Srijan 2026", size=9, color=MED_GREY, alignment=PP_ALIGN.CENTER)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SLIDE 2: INNOVATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide2)

# Title
tb = add_text_box(slide2, Inches(0.6), Inches(0.3), Inches(12), Inches(0.5))
set_text(tb.text_frame, "INNOVATION", size=13, bold=True, color=CYAN)
add_para(tb.text_frame, "Peer Group Intelligence — Detecting What Others Can't", size=24, bold=True, color=WHITE, space_before=Pt(4))

# ── LEFT: The Core Innovation ──
left_card = add_rect(slide2, Inches(0.6), Inches(1.5), Inches(5.8), Inches(4.2), BG_CARD, RGBColor(0x00, 0x50, 0x70), Pt(1))

tb = add_text_box(slide2, Inches(0.9), Inches(1.65), Inches(5.3), Inches(0.35))
set_text(tb.text_frame, "PEER GROUP DEVIATION SCORING", size=14, bold=True, color=CYAN)

# Traditional
tb = add_text_box(slide2, Inches(0.9), Inches(2.1), Inches(5.3), Inches(0.8))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "❌ Traditional Approach:", size=11, bold=True, color=ORANGE)
add_para(tf, "Compare each user to their OWN history only.", size=11, color=LIGHT_GREY, space_before=Pt(2))
add_para(tf, "• New employees have zero history → can't score them", size=10, color=MED_GREY, space_before=Pt(2))
add_para(tf, "• Compromised accounts gradually shift their baseline → evade detection", size=10, color=MED_GREY, space_before=Pt(1))

# Ours
tb = add_text_box(slide2, Inches(0.9), Inches(3.35), Inches(5.3), Inches(1.0))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "✅ Sentinel-Graph Approach:", size=11, bold=True, color=GREEN)
add_para(tf, "Compare each user to their FUNCTIONAL PEER GROUP.", size=11, color=LIGHT_GREY, space_before=Pt(2))
add_para(tf, "Using GraphSAGE embeddings + Louvain community detection, we learn what \"normal\" looks like for each department/role — and flag deviations from the group.", size=10, color=LIGHT_GREY, space_before=Pt(2))

# How it works
tb = add_text_box(slide2, Inches(0.9), Inches(4.65), Inches(5.3), Inches(0.9))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "How it works:", size=10, bold=True, color=WHITE)
add_para(tf, "1. GraphSAGE encodes every user's access behavior as a vector", size=9, color=LIGHT_GREY, space_before=Pt(2))
add_para(tf, "2. Louvain detects peer groups (Engineering, Finance, HR...)", size=9, color=LIGHT_GREY, space_before=Pt(1))
add_para(tf, "3. User deviating from peer centroid by >2σ → Risk escalation", size=9, color=LIGHT_GREY, space_before=Pt(1))

# ── RIGHT: Comparison Table ──
right_card = add_rect(slide2, Inches(6.7), Inches(1.5), Inches(6.0), Inches(4.2), BG_CARD, RGBColor(0x2A, 0x35, 0x50), Pt(1))

tb = add_text_box(slide2, Inches(7.0), Inches(1.65), Inches(5.5), Inches(0.35))
set_text(tb.text_frame, "WHY THIS CATCHES WHAT OTHERS MISS", size=13, bold=True, color=WHITE)

# Table header
header_bg = add_rect(slide2, Inches(6.9), Inches(2.15), Inches(5.6), Inches(0.45), RGBColor(0x1A, 0x28, 0x40))
cols = [("Scenario", 2.0), ("Rule-Based", 1.1), ("ML-Only", 1.1), ("Ours", 1.1)]
x_pos = Inches(7.0)
for title, w in cols:
    tb = add_text_box(slide2, x_pos, Inches(2.18), Inches(w), Inches(0.4))
    set_text(tb.text_frame, title, size=9, bold=True, color=CYAN, alignment=PP_ALIGN.CENTER)
    x_pos += Inches(w + 0.1)

# Table rows
rows = [
    ("HR user accesses\nfinancial DB\n(has permission)", "✅ Allow", "✅ Allow", "⚠️ FLAG\nNo HR peer\ndoes this", GREEN),
    ("New employee\naccesses team\nresources", "❌ Block\nNo baseline", "❌ Block\nNo data", "✅ ALLOW\nAll peers\ndo this", GREEN),
    ("Admin slowly\nexpands access\nover weeks", "✅ Allow\nBaseline\nshifted", "✅ Allow\nGradual\nchange", "⚠️ FLAG\nOther admins\ndon't", GREEN),
]

for i, (scenario, rule, ml, ours, ours_color) in enumerate(rows):
    y = Inches(2.7) + Inches(i * 1.0)
    
    if i % 2 == 0:
        add_rect(slide2, Inches(6.9), y, Inches(5.6), Inches(0.9), BG_CARD_ALT)
    
    # Scenario
    tb = add_text_box(slide2, Inches(7.0), y + Inches(0.05), Inches(1.9), Inches(0.85))
    set_text(tb.text_frame, scenario, size=8, color=WHITE)
    
    # Rule-based
    tb = add_text_box(slide2, Inches(9.1), y + Inches(0.05), Inches(1.0), Inches(0.85))
    set_text(tb.text_frame, rule, size=8, color=MED_GREY, alignment=PP_ALIGN.CENTER)
    
    # ML-only
    tb = add_text_box(slide2, Inches(10.3), y + Inches(0.05), Inches(1.0), Inches(0.85))
    set_text(tb.text_frame, ml, size=8, color=MED_GREY, alignment=PP_ALIGN.CENTER)
    
    # Ours
    tb = add_text_box(slide2, Inches(11.5), y + Inches(0.05), Inches(1.0), Inches(0.85))
    set_text(tb.text_frame, ours, size=8, bold=True, color=ours_color, alignment=PP_ALIGN.CENTER)

# ── Bottom callout ──
callout = add_rect(slide2, Inches(0.6), Inches(5.95), Inches(12.1), Inches(0.7), BG_CARD, CYAN, Pt(1))
tb = add_text_box(slide2, Inches(0.9), Inches(6.0), Inches(11.5), Inches(0.6))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "💡 Key Insight:", size=12, bold=True, color=CYAN)
p = add_para(tf, "", size=12, color=WHITE, space_before=Pt(1))
add_run(p, "\"We don't just ask ", size=12, color=WHITE)
add_run(p, "'is this normal for YOU?'", size=12, bold=True, color=ORANGE)
add_run(p, " — we ask ", size=12, color=WHITE)
add_run(p, "'is this normal for people LIKE you?'", size=12, bold=True, color=GREEN)
add_run(p, "\"", size=12, color=WHITE)

# ── Unique capabilities strip ──
cap_items = [
    ("Inductive Learning", "Scores brand-new users from day 1 via GraphSAGE"),
    ("Insider Threat Detection", "Catches authorized-but-anomalous access"),
    ("Cold-Start Solved", "No history needed — peer group provides context"),
]
for i, (title, desc) in enumerate(cap_items):
    x = Inches(0.6) + Inches(i * 4.1)
    cap_card = add_rect(slide2, x, Inches(6.8), Inches(3.8), Inches(0.5), BG_CARD_ALT)
    tb = add_text_box(slide2, x + Inches(0.1), Inches(6.82), Inches(3.6), Inches(0.45))
    tf = tb.text_frame
    tf.word_wrap = True
    set_text(tf, title + ": ", size=9, bold=True, color=CYAN)
    add_run(tf.paragraphs[0], desc, size=9, color=LIGHT_GREY)

# Footer
tb = add_text_box(slide2, Inches(0.6), Inches(7.1), Inches(12), Inches(0.3))
set_text(tb.text_frame, "PS 11: AI-Driven Identity Risk Scoring for Adaptive Access Control  |  Atos Srijan 2026", size=9, color=MED_GREY, alignment=PP_ALIGN.CENTER)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SLIDE 3: TECHNOLOGY DESIGN
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide3)

# Title
tb = add_text_box(slide3, Inches(0.6), Inches(0.3), Inches(12), Inches(0.5))
set_text(tb.text_frame, "TECHNOLOGY DESIGN", size=13, bold=True, color=CYAN)
add_para(tb.text_frame, "Enterprise-Grade Architecture with Privacy by Design", size=24, bold=True, color=WHITE, space_before=Pt(4))

# ── 5-Layer Architecture (center) ──
layers = [
    ("LAYER 5: DASHBOARD", "Real-Time Risk Feed  |  Peer Group UMAP Map  |  Anomaly Map  |  Privacy Status", "Streamlit / Plotly Dash", CYAN),
    ("LAYER 4: SCORING ENGINE", "Composite Risk Score (0-100)  from 5 Weighted Signals", "Temporal 20% | Geo 25% | Device 15% | Entity 15% | Peer 25%", RGBColor(0x60, 0xB0, 0xFF)),
    ("LAYER 3: INTELLIGENCE", "GraphSAGE Embeddings → Louvain Community Detection → Peer Group Deviation", "PyTorch Geometric", PURPLE),
    ("LAYER 2: GRAPH CONSTRUCTION", "Heterogeneous Knowledge Graph: Users → Roles → Permissions → Resources", "NetworkX", RGBColor(0x40, 0xC0, 0x80)),
    ("LAYER 1: DATA + PRIVACY", "Simulated IAM Logs (500 users, 50K events)  |  k-Anonymity (k=5)  |  Differential Privacy (ε=1.0)", "Faker + Custom Generators", ORANGE),
]

for i, (title, desc, tech, accent) in enumerate(layers):
    y = Inches(1.5) + Inches(i * 1.15)
    w = Inches(8.5)
    x = Inches(0.6)
    
    # Layer card
    card = add_rect(slide3, x, y, w, Inches(1.0), BG_CARD, accent, Pt(1.5))
    
    # Layer title
    tb = add_text_box(slide3, x + Inches(0.2), y + Inches(0.05), Inches(8.0), Inches(0.35))
    set_text(tb.text_frame, title, size=12, bold=True, color=accent)
    
    # Description
    tb = add_text_box(slide3, x + Inches(0.2), y + Inches(0.38), Inches(8.0), Inches(0.3))
    set_text(tb.text_frame, desc, size=10, color=LIGHT_GREY)
    
    # Tech badge
    tb = add_text_box(slide3, x + Inches(0.2), y + Inches(0.68), Inches(8.0), Inches(0.25))
    set_text(tb.text_frame, "Tech: " + tech, size=8, color=MED_GREY)
    
    # Arrow between layers (except last)
    if i < 4:
        arrow_y = y + Inches(1.0)
        tb = add_text_box(slide3, x + Inches(3.8), arrow_y, Inches(1.0), Inches(0.2))
        set_text(tb.text_frame, "▲", size=10, color=MED_GREY, alignment=PP_ALIGN.CENTER)

# ── Right sidebar: Key Technical Highlights ──
sidebar_x = Inches(9.5)
sidebar_w = Inches(3.2)

highlights = [
    ("🧠", "GraphSAGE (GNN)", "Inductive learning — scores new users without retraining. Scales to 30K+ identities via neighbor sampling.", CYAN),
    ("🔒", "Privacy by Design", "ε-Differential Privacy + k-Anonymity. No PII stored or displayed. Mathematical guarantees for GDPR & HIPAA.", GREEN),
    ("📊", "5-Signal Composite", "Temporal (20%) + Geo (25%) + Device (15%) + Entity (15%) + Peer Alignment (25%) → Dynamic Risk Score.", PURPLE),
    ("⚡", "Inductive Inference", "New employees scored from day 1 by aggregating their role/permission neighborhood — cold-start problem solved.", ORANGE),
]

for i, (icon, title, desc, accent) in enumerate(highlights):
    y = Inches(1.5) + Inches(i * 1.45)
    card = add_rect(slide3, sidebar_x, y, sidebar_w, Inches(1.3), BG_CARD, accent, Pt(1))
    
    tb = add_text_box(slide3, sidebar_x + Inches(0.15), y + Inches(0.08), Inches(2.9), Inches(0.3))
    set_text(tb.text_frame, icon + " " + title, size=11, bold=True, color=accent)
    
    tb = add_text_box(slide3, sidebar_x + Inches(0.15), y + Inches(0.4), Inches(2.9), Inches(0.85))
    set_text(tb.text_frame, desc, size=9, color=LIGHT_GREY)

# Footer
tb = add_text_box(slide3, Inches(0.6), Inches(7.1), Inches(12), Inches(0.3))
set_text(tb.text_frame, "PS 11: AI-Driven Identity Risk Scoring for Adaptive Access Control  |  Atos Srijan 2026", size=9, color=MED_GREY, alignment=PP_ALIGN.CENTER)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SLIDE 4: INDUSTRY IMPACT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide4)

# Title
tb = add_text_box(slide4, Inches(0.6), Inches(0.3), Inches(12), Inches(0.5))
set_text(tb.text_frame, "INDUSTRY IMPACT", size=13, bold=True, color=CYAN)
add_para(tb.text_frame, "Direct Alignment with Atos's IAM & Zero-Trust Strategy", size=24, bold=True, color=WHITE, space_before=Pt(4))

# ── 4 Metric Cards (top row) ──
metrics = [
    ("93.5%", "Anomaly Detection\nPrecision", "arXiv:2512.10280", CYAN),
    ("38%", "Role Redundancy\nReduction", "ResearchGate", GREEN),
    ("5×", "Faster Threat\nDetection", "vs. signature-based (UEBA)", PURPLE),
    ("30K+", "Identity\nScalability", "PyG distributed training", ORANGE),
]

for i, (value, label, source, accent) in enumerate(metrics):
    x = Inches(0.6) + Inches(i * 3.15)
    card = add_rect(slide4, x, Inches(1.5), Inches(2.85), Inches(1.7), BG_CARD, accent, Pt(1.5))
    
    # Big number
    tb = add_text_box(slide4, x + Inches(0.15), Inches(1.6), Inches(2.55), Inches(0.7))
    set_text(tb.text_frame, value, size=36, bold=True, color=accent, alignment=PP_ALIGN.CENTER)
    
    # Label
    tb = add_text_box(slide4, x + Inches(0.15), Inches(2.35), Inches(2.55), Inches(0.5))
    set_text(tb.text_frame, label, size=11, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)
    
    # Source
    tb = add_text_box(slide4, x + Inches(0.15), Inches(2.85), Inches(2.55), Inches(0.25))
    set_text(tb.text_frame, source, size=7, color=MED_GREY, alignment=PP_ALIGN.CENTER)

# ── Why This Matters — Two Columns ──
col1_card = add_rect(slide4, Inches(0.6), Inches(3.5), Inches(6.0), Inches(2.5), BG_CARD, RGBColor(0x2A, 0x35, 0x50), Pt(1))
tb = add_text_box(slide4, Inches(0.9), Inches(3.6), Inches(5.5), Inches(0.35))
set_text(tb.text_frame, "FOR ATOS CLIENTS", size=12, bold=True, color=CYAN)

client_points = [
    "Adaptive access control — fewer unnecessary blocks for legitimate users",
    "Peer-group detection catches insider threats that rule-based systems miss entirely",
    "Explainable risk breakdowns reduce investigation time and false-positive fatigue",
    "Privacy-preserving architecture — deployed without exposing employee PII",
]
tb = add_text_box(slide4, Inches(0.9), Inches(4.0), Inches(5.5), Inches(1.9))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "", size=10, color=LIGHT_GREY)
for j, point in enumerate(client_points):
    add_para(tf, "→  " + point, size=10, color=LIGHT_GREY, space_before=Pt(6))

col2_card = add_rect(slide4, Inches(6.9), Inches(3.5), Inches(5.8), Inches(2.5), BG_CARD, RGBColor(0x2A, 0x35, 0x50), Pt(1))
tb = add_text_box(slide4, Inches(7.2), Inches(3.6), Inches(5.3), Inches(0.35))
set_text(tb.text_frame, "FOR ATOS BUSINESS", size=12, bold=True, color=GREEN)

biz_points = [
    "IAM is a core Atos service line — Sentinel-Graph adds intelligent risk scoring as value-add",
    "Regulatory compliance automation — audit-ready reports for SOX, GDPR, HIPAA", 
    "Competitive differentiator vs. vendors offering only static policy tools",
    "Zero-trust alignment — behavioral identity governance for modern enterprise",
]
tb = add_text_box(slide4, Inches(7.2), Inches(4.0), Inches(5.3), Inches(1.9))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "", size=10, color=LIGHT_GREY)
for j, point in enumerate(biz_points):
    add_para(tf, "→  " + point, size=10, color=LIGHT_GREY, space_before=Pt(6))

# ── Bottom Closing Statement ──
closing = add_rect(slide4, Inches(0.6), Inches(6.2), Inches(12.1), Inches(0.7), RGBColor(0x05, 0x0A, 0x18), CYAN, Pt(1.5))
tb = add_text_box(slide4, Inches(0.9), Inches(6.25), Inches(11.5), Inches(0.6))
tf = tb.text_frame
tf.word_wrap = True
p = set_text(tf, "", size=13, color=WHITE, alignment=PP_ALIGN.CENTER)
add_run(p, "\"Sentinel-Graph transforms identity governance from ", size=13, color=WHITE)
add_run(p, "static gatekeeping", size=13, bold=True, color=ORANGE)
add_run(p, " to ", size=13, color=WHITE)
add_run(p, "intelligent, adaptive, zero-trust defense", size=13, bold=True, color=CYAN)
add_run(p, " — exactly what enterprise security demands in 2026.\"", size=13, color=WHITE)

# Footer
tb = add_text_box(slide4, Inches(0.6), Inches(7.1), Inches(12), Inches(0.3))
set_text(tb.text_frame, "PS 11: AI-Driven Identity Risk Scoring for Adaptive Access Control  |  Atos Srijan 2026", size=9, color=MED_GREY, alignment=PP_ALIGN.CENTER)


# ── SAVE ──
output_path = "Sentinel_Graph_PS11_Round1.pptx"
prs.save(output_path)
print(f"✅ Presentation saved to: {output_path}")
print(f"   Slides: {len(prs.slides)}")
