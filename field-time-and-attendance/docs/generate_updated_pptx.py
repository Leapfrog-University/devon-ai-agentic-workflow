"""
BMad_LFT_Developer_Onboarding.pptx  — infographic version
Uses Master 1 layouts from the Leapfrog template.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from lxml import etree

TEMPLATE = '/Users/nadeeshandevon/Samples/bmad-example/docs/Leapfrog Template - For Internal.pptx'
OUTPUT   = '/Users/nadeeshandevon/Samples/bmad-example/docs/BMad_LFT_Developer_Onboarding.pptx'

# ── Colours ──────────────────────────────────────────────────────────────────
NAVY         = RGBColor(0x10, 0x2B, 0x7B)
GREEN        = RGBColor(0x03, 0x8E, 0x43)
TEAL         = RGBColor(0x00, 0x97, 0xA7)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
DARK         = RGBColor(0x21, 0x21, 0x21)
GRAY         = RGBColor(0x59, 0x59, 0x59)
MED_GRAY     = RGBColor(0xD0, 0xD0, 0xD0)
LIGHT_NAVY   = RGBColor(0xE8, 0xEA, 0xF6)
LIGHT_GREEN  = RGBColor(0xE8, 0xF5, 0xE9)
LIGHT_TEAL   = RGBColor(0xE0, 0xF7, 0xFA)
LIGHT_AMBER  = RGBColor(0xFF, 0xF3, 0xE0)
LIGHT_PURPLE = RGBColor(0xF3, 0xE5, 0xF5)
LIGHT_RED    = RGBColor(0xFF, 0xEB, 0xEE)
LIGHT_GRAY   = RGBColor(0xF5, 0xF5, 0xF5)
AMBER        = RGBColor(0xE6, 0x5C, 0x00)
RED          = RGBColor(0xC6, 0x28, 0x28)
PURPLE       = RGBColor(0x6A, 0x1B, 0x9A)

# ── Body bounds (TITLE_AND_BODY placeholder safe area) ───────────────────────
BL = 0.34   # left
BT = 1.15   # top
BW = 9.32   # width
BB = 5.32   # bottom  (BT + max height = 5.32)

def I(inches): return Inches(inches)

# ── Presentation setup ───────────────────────────────────────────────────────
prs = Presentation(TEMPLATE)
m1  = prs.slide_masters[1]
L_COVER   = m1.slide_layouts[0]
L_SECTION = m1.slide_layouts[2]
L_CONTENT = m1.slide_layouts[7]
L_SECT3   = m1.slide_layouts[3]

# ── Low-level helpers ─────────────────────────────────────────────────────────

def delete_slide(prs, idx):
    sldIdLst = prs.slides._sldIdLst
    rId = sldIdLst[idx].get(qn('r:id'))
    prs.part.drop_rel(rId)
    del sldIdLst[idx]


def set_title(slide, text):
    for ph in slide.placeholders:
        if ph.placeholder_format.idx == 0:
            tf = ph.text_frame
            tf.clear()
            for i, line in enumerate(text.split('\n')):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.add_run().text = line
            return


def _style_run(run, fs, bold, tc, italic=False):
    if fs:   run.font.size = Pt(fs)
    if bold: run.font.bold = True
    if italic: run.font.italic = True
    if tc:   run.font.color.rgb = tc


def box(slide, l, t, w, h, fill, text='', fs=10, bold=False, tc=None,
        align=PP_ALIGN.LEFT, border=None, bw=0.75, m=5, italic=False, wrap=True):
    """Rounded-rectangle shape with optional text."""
    s = slide.shapes.add_shape(5, I(l), I(t), I(w), I(h))
    s.adjustments[0] = 0.04
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if border:
        s.line.color.rgb = border
        s.line.width = Pt(bw)
    else:
        s.line.fill.background()
    if text:
        tf = s.text_frame
        tf.word_wrap = wrap
        tf.margin_left   = Pt(m)
        tf.margin_right  = Pt(m)
        tf.margin_top    = Pt(m)
        tf.margin_bottom = Pt(m)
        for i, line in enumerate(text.split('\n')):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            run = p.add_run()
            run.text = line
            _style_run(run, fs, bold, tc or DARK, italic)
    return s


def txt(slide, l, t, w, h, text, fs=10, bold=False, tc=DARK,
        align=PP_ALIGN.LEFT, wrap=True, italic=False):
    """Transparent text box."""
    txb = slide.shapes.add_textbox(I(l), I(t), I(w), I(h))
    tf = txb.text_frame
    tf.word_wrap = wrap
    for i, line in enumerate(text.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        _style_run(run, fs, bold, tc, italic)
    return txb


def content_slide(title):
    slide = prs.slides.add_slide(L_CONTENT)
    set_title(slide, title)
    # clear body placeholder so it doesn't overlap drawn shapes
    for ph in slide.placeholders:
        if ph.placeholder_format.idx == 1:
            ph.text_frame.clear()
            sp = ph._element
            sp.getparent().remove(sp)
    return slide


# ── Strip template slides (keep slide 1 as cover base) ───────────────────────
while len(prs.slides) > 1:
    delete_slide(prs, len(prs.slides) - 1)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — Cover (keep template first slide, just update title)
# ═══════════════════════════════════════════════════════════════════════════════
set_title(prs.slides[0],
    "How a Team Should Run on AI\n"
    "Spec-Driven Agentic AI Development & the BMad Method\n"
    "LFT Engineering  ·  Developer Onboarding  ·  30 min")

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — Agenda  (two-column layout)
# ═══════════════════════════════════════════════════════════════════════════════
s2 = content_slide("Session Agenda")

col_w = 4.50
gap   = 0.32
c1l   = BL
c2l   = BL + col_w + gap

# Part 1 column
box(s2, c1l, BT, col_w, 0.40, NAVY, "Part 1 — Spec-Driven AI Dev", 11, True, WHITE,
    align=PP_ALIGN.CENTER)
items1 = [
    "1.  The Problem with Traditional AI",
    "2.  Two-Layer Solution: Context + Spec",
    "3.  Claude Code — Proposed Runtime",
    "4.  Task → Plan → Execute → Review",
]
for i, item in enumerate(items1):
    bg = LIGHT_NAVY if i % 2 == 0 else WHITE
    box(s2, c1l, BT + 0.40 + i*0.42, col_w, 0.42, bg, item, 10, False, DARK)

# Part 2 column
box(s2, c2l, BT, col_w, 0.40, GREEN, "Part 2 — The BMad Method", 11, True, WHITE,
    align=PP_ALIGN.CENTER)
items2 = [
    "5.  What BMad Adds: Team Coordination",
    "6.  The Two-Phase Model",
    "7.  BMad Agents & Tools",
    "8.  FieldTime: BMad in Practice",
    "9.  Onboarding & Anti-Patterns",
]
for i, item in enumerate(items2):
    bg = LIGHT_GREEN if i % 2 == 0 else WHITE
    box(s2, c2l, BT + 0.40 + i*0.42, col_w, 0.42, bg, item, 10, False, DARK)

# Outcome bar
out_t = BT + 0.40 + 5*0.42 + 0.12
box(s2, BL, out_t, BW, 0.42, LIGHT_TEAL,
    "Session outcomes:  understand spec-driven AI  ·  know your role in BMad  ·  know what done looks like",
    9, False, TEAL, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — Part 1 Section Break
# ═══════════════════════════════════════════════════════════════════════════════
s3 = prs.slides.add_slide(L_SECT3)
set_title(s3, "Part 1\nSpec-Driven Agentic AI Development")

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — The Problem  (comparison table)
# ═══════════════════════════════════════════════════════════════════════════════
s4 = content_slide("The Problem with Traditional AI Usage")

lw = (BW - 0.08) / 2

# Header row
box(s4, BL,        BT,        lw, 0.38, RED,   "Traditional AI Usage", 11, True, WHITE, PP_ALIGN.CENTER)
box(s4, BL+lw+0.08, BT,      lw, 0.38, GREEN, "Spec-Driven AI Development", 11, True, WHITE, PP_ALIGN.CENTER)

rows = [
    ("Context resets every session", "Context lives in versioned documents"),
    ("AI generates code from vague prompt", "AI generates code from a verified spec"),
    ("Decisions made mid-implementation", "Decisions made in planning, documented"),
    ("No definition of done", "Acceptance criteria define done explicitly"),
    ("No audit trail", "Code → spec → requirement → business problem"),
    ("Junior dev accepts any AI answer", "Junior dev executes against team-approved spec"),
]
row_h = 0.53
for i, (left, right) in enumerate(rows):
    ty = BT + 0.38 + i * row_h
    bl = LIGHT_RED   if i % 2 == 0 else WHITE
    br = LIGHT_GREEN if i % 2 == 0 else WHITE
    box(s4, BL,          ty, lw, row_h, bl, left,  9, False, DARK)
    box(s4, BL+lw+0.08,  ty, lw, row_h, br, right, 9, False, DARK)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — Two-Layer Solution
# ═══════════════════════════════════════════════════════════════════════════════
s5 = content_slide("The Two-Layer Solution: Context + Spec")

pw = 4.56
gap = 0.20

# Layer 1 card
box(s5, BL, BT, pw, 0.38, NAVY, "Layer 1 — Context  (the HOW layer)", 11, True, WHITE, PP_ALIGN.CENTER)
box(s5, BL, BT+0.38, pw, 0.36, LIGHT_NAVY,
    "Files:  ai/context/architecture.md  ·  coding_guidelines.md  ·  decisions_log.md", 9, False, DARK)
box(s5, BL, BT+0.74, pw, 0.36, LIGHT_NAVY,
    "Answers:  which database?  ·  which error pattern?  ·  which service boundaries?", 9, False, DARK)
box(s5, BL, BT+1.10, pw, 0.32, LIGHT_NAVY,
    "Stable — loaded once per session, shared across the whole team", 9, True, NAVY)

# Layer 2 card
c2 = BL + pw + gap
box(s5, c2, BT, pw, 0.38, TEAL, "Layer 2 — Spec  (the WHAT + DONE layer)", 11, True, WHITE, PP_ALIGN.CENTER)
box(s5, c2, BT+0.38, pw, 0.36, LIGHT_TEAL,
    "File:  task_NNN.md  —  Goal · Acceptance Criteria · Scope · Constraints · Metrics", 9, False, DARK)
box(s5, c2, BT+0.74, pw, 0.36, LIGHT_TEAL,
    "Answers:  what are we building?  ·  how do we know it is done?", 9, False, DARK)
box(s5, c2, BT+1.10, pw, 0.32, LIGHT_TEAL,
    "Per-task — written before coding starts, validated against PRD", 9, True, TEAL)

# Why both — three verdict tiles
tile_w = (BW - 0.16) / 3
tile_t = BT + 1.58
labels = [
    ("Context only", "Knows HOW to build\nbut not WHAT or DONE", LIGHT_RED, RED),
    ("Spec only",    "Knows WHAT to build\nbut generates generic code", LIGHT_RED, RED),
    ("Context + Spec", "Correct first time\narchitecture-consistent · auditable", LIGHT_GREEN, GREEN),
]
for i, (lbl, body, bg, tc) in enumerate(labels):
    x = BL + i*(tile_w + 0.08)
    box(s5, x, tile_t,        tile_w, 0.36, tc,  lbl,  10, True, WHITE, PP_ALIGN.CENTER)
    box(s5, x, tile_t+0.36,   tile_w, 0.64, bg,  body, 9,  False, DARK)

verdict_t = tile_t + 1.00 + 0.08
box(s5, BL, verdict_t, BW, 0.34, LIGHT_AMBER,
    "A spec without all 5 fields is a guess.  A spec with all 5 fields is a contract with the AI.",
    9, True, AMBER, PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — Claude Code
# ═══════════════════════════════════════════════════════════════════════════════
s6 = content_slide("Claude Code — Proposed Primary Runtime")

intro_h = 0.44
box(s6, BL, BT, BW, intro_h, LIGHT_NAVY,
    "We are proposing Claude Code as the primary runtime — the only tool supporting the full "
    "workflow (context loading, MCP, skill invocation, automated review) out of the box.",
    9, False, DARK)

# Capability tiles  (5 across)
caps = [
    ("File System\nAccess", "Reads context +\nspecs; writes to\ncorrect paths"),
    ("MCP\nIntegrations", "Git · GitHub\nJira · Slack\nstructured way"),
    ("Skill\nInvocation", "/bmad-dev-story\n/bmad-code-review\nfrom .claude/skills"),
    ("Shell\nExecution", "Runs tests, linters,\nCI scripts inline;\nverifies before PR"),
    ("Long\nContext", "Full story bundle\n(spec + PRD + arch)\nno summarization"),
]
tile_w = BW / 5 - 0.04
tile_t = BT + intro_h + 0.10
for i, (hdr, body) in enumerate(caps):
    x = BL + i*(tile_w + 0.05)
    box(s6, x, tile_t,        tile_w, 0.44, NAVY,       hdr,  9,  True,  WHITE, PP_ALIGN.CENTER)
    box(s6, x, tile_t+0.44,   tile_w, 0.72, LIGHT_NAVY, body, 8,  False, DARK,  PP_ALIGN.CENTER)

# Comparison table
tbl_t = tile_t + 0.44 + 0.72 + 0.14
tbl_rows = [
    ("Tool",              "MCP / Skills",     "Best Use",                    NAVY,       WHITE),
    ("Claude Code ✅",    "Full MCP + Skills","All phases — primary (proposed)", LIGHT_NAVY, DARK),
    ("Cursor / Windsurf", "File editing only","Phase 2 editing only",        WHITE,      DARK),
    ("ChatGPT / Gemini",  "None",             "Phase 1 planning chat only",  WHITE,      DARK),
]
col_ws = [2.60, 2.20, 4.52]
for ri, (c1, c2, c3, bg, tc) in enumerate(tbl_rows):
    row_h = 0.38 if ri == 0 else 0.36
    y = tbl_t + sum(0.38 if j==0 else 0.36 for j in range(ri))
    bld = ri == 0
    x = BL
    for ci, (cv, cw) in enumerate(zip([c1,c2,c3], col_ws)):
        box(s6, x, y, cw-0.02, row_h, bg, cv, 9, bld, tc)
        x += cw

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — Task→Plan→Execute→Review  (4-step flow)
# ═══════════════════════════════════════════════════════════════════════════════
s7 = content_slide("The Task → Plan → Execute → Review Workflow")

phase_w = 2.19
arrow_w = 0.15
phases = [
    (NAVY,  "1 · Write\nthe Spec",
     "task_NNN.md\n\nGoal\nAcceptance Criteria\nScope · Constraints\nSuccess Metrics",
     "5–30 min\nTeam Lead"),
    (TEAL,  "2 · Generate\na Plan",
     "plan_NNN.md\n\nFile tree\nStep-by-step approach\nTesting strategy\nRisk assessment",
     "30–45 min\nAI + human approval"),
    (GREEN, "3 · Implement",
     "Code\n\nOne step at a time\nTests after each step\nOnly listed files\nAI + engineer review",
     "1–2 days\nAI supervised"),
    (PURPLE if False else RGBColor(0x6A,0x1B,0x9A),
     "4 · Review",
     "review_NNN.md\n\nAll AC met?\nCoverage ≥ 80%?\nNo breaking changes?\nAudit trail complete",
     "15–30 min\nautomated"),
]
header_h = 0.46
body_h   = 1.68
footer_h = 0.38
total_h  = header_h + body_h + footer_h

for i, (color, hdr, body, footer) in enumerate(phases):
    x = BL + i * (phase_w + arrow_w)
    box(s7, x, BT,               phase_w, header_h, color,        hdr,    10, True,  WHITE, PP_ALIGN.CENTER)
    box(s7, x, BT+header_h,      phase_w, body_h,   LIGHT_GRAY,   body,   8,  False, DARK)
    box(s7, x, BT+header_h+body_h, phase_w, footer_h, color,       footer, 8,  False, WHITE, PP_ALIGN.CENTER)
    if i < 3:
        ax = x + phase_w + 0.01
        ay = BT + total_h/2 - 0.12
        txt(s7, ax, ay, arrow_w, 0.24, "▶", 14, False, MED_GRAY, PP_ALIGN.CENTER)

# Audit trail bar
audit_t = BT + total_h + 0.12
box(s7, BL, audit_t, BW, 0.36, LIGHT_TEAL,
    "Audit trail in git:  task file  →  plan file  →  code changes  →  review file",
    9, True, TEAL, PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — Part 2 Section Break
# ═══════════════════════════════════════════════════════════════════════════════
s8 = prs.slides.add_slide(L_SECTION)
set_title(s8, "Part 2\nThe BMad Method")

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 — What BMad Adds  (3-column table)
# ═══════════════════════════════════════════════════════════════════════════════
s9 = content_slide("What BMad Adds: Team Coordination")

box(s9, BL, BT, BW, 0.38, LIGHT_NAVY,
    "BMad extends spec-driven AI to a multi-developer team with role-specialized agents and hard phase gates.",
    9, False, DARK)

# Table
c_ws = [2.10, 3.50, 3.60]
hdrs = ["Problem", "Without BMad", "With BMad (agents + gates)"]
hdr_colors = [NAVY, RED, GREEN]
tbl_t = BT + 0.38 + 0.10

x = BL
for hw, hc, ht in zip(c_ws, hdr_colors, hdrs):
    box(s9, x, tbl_t, hw-0.04, 0.38, hc, ht, 9, True, WHITE, PP_ALIGN.CENTER)
    x += hw

tbl_rows = [
    ("Who writes the spec?",    "Anyone — quality varies",            "PM + Analyst agents"),
    ("Architecture decisions",  "Ad hoc per task",                    "All decided in Phase 1 before stories"),
    ("Story breakdown",         "Manual, inconsistent",               "SM agent shards PRD into bundles"),
    ("Mixed-seniority teams",   "Junior devs improvise",              "Every story carries full context"),
    ("Review consistency",      "Depends on reviewer",                "3-layer mandatory code review gate"),
]
for ri, (p, wo, w) in enumerate(tbl_rows):
    y = tbl_t + 0.38 + ri*0.48
    bg = LIGHT_GRAY if ri % 2 == 0 else WHITE
    x = BL
    for val, cw in zip([p, wo, w], c_ws):
        box(s9, x, y, cw-0.04, 0.48, bg, val, 9, False, DARK)
        x += cw

fit_t = tbl_t + 0.38 + 5*0.48 + 0.10
box(s9, BL, fit_t, BW, 0.32, LIGHT_GREEN,
    "Best fit:  greenfield products · multi-stakeholder projects · mixed-seniority teams",
    8, False, GREEN, PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 — Two-Phase Model
# ═══════════════════════════════════════════════════════════════════════════════
s10 = content_slide("The BMad Two-Phase Model")

p1w = 4.42
hbw = 0.48
p2w = BW - p1w - hbw

# Phase 1 panel
box(s10, BL, BT, p1w, 0.38, NAVY, "Phase 1 — Spec-Driven Planning", 11, True, WHITE, PP_ALIGN.CENTER)
steps1 = [
    ("1 · Research",     "Analyst: domain + technical risks\n→ Research Report"),
    ("2 · Planning",     "PM: PRD + scope\nUX Designer: interaction patterns\n→ PRD + UX Design"),
    ("3 · Solutioning",  "Architect: tech choices\nSM: sharded stories\n→ Architecture + Stories"),
]
step_colors = [LIGHT_NAVY, LIGHT_TEAL, LIGHT_PURPLE]
y = BT + 0.38
for (lbl, body), bg in zip(steps1, step_colors):
    h = 0.56 if lbl == "2 · Planning" else 0.48
    box(s10, BL, y, 1.10, h, NAVY, lbl, 9, True, WHITE, PP_ALIGN.CENTER)
    box(s10, BL+1.10, y, p1w-1.10, h, bg, body, 8, False, DARK)
    y += h

# Handoff box
hb_t = BT
box(s10, BL+p1w, hb_t, hbw, y-BT, AMBER,
    "HAND\nOFF", 11, True, WHITE, PP_ALIGN.CENTER)

# Phase 2 panel
p2x = BL + p1w + hbw
box(s10, p2x, BT, p2w, 0.38, GREEN, "Phase 2 — AI-Driven Execution", 11, True, WHITE, PP_ALIGN.CENTER)
steps2 = [
    ("4 · Sprint\nPlanning",    "SM organises stories into sprints"),
    ("5 · Implementation",      "Dev agent implements from story bundle\n(does not improvise architecture)"),
    ("6 · Review & QA",         "Code Reviewer (3-layer) + QA agent\n→ Execution Trace + Test Suite"),
]
step2_colors = [LIGHT_GREEN, LIGHT_TEAL, LIGHT_AMBER]
y2 = BT + 0.38
for (lbl, body), bg in zip(steps2, step2_colors):
    h = 0.56 if "Implementation" in lbl else 0.48
    box(s10, p2x, y2, 1.10, h, GREEN, lbl, 8, True, WHITE, PP_ALIGN.CENTER)
    box(s10, p2x+1.10, y2, p2w-1.10, h, bg, body, 8, False, DARK)
    y2 += h

# Gate bar
gate_t = max(y, y2) + 0.10
box(s10, BL, gate_t, BW, 0.34, LIGHT_RED,
    "No story is merged without passing the three-layer code review gate — mandatory, no exceptions.",
    9, True, RED, PP_ALIGN.CENTER)

# Story bundle note
bundle_t = gate_t + 0.34 + 0.06
box(s10, BL, bundle_t, BW, 0.34, LIGHT_GREEN,
    "Story bundles carry:  spec + acceptance criteria + PRD reference + architecture reference  →  eliminates re-briefing",
    9, False, GREEN, PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 11 — FieldTime
# ═══════════════════════════════════════════════════════════════════════════════
s11 = content_slide("FieldTime — BMad in Practice")

intro_h = 0.38
box(s11, BL, BT, BW, intro_h, LIGHT_NAVY,
    "FieldTime:  field-first mobile SaaS replacing manual spreadsheet time tracking for construction foremen.",
    9, False, DARK)

# 4 column cards
cw = (BW - 0.12) / 4
hdr_cls = [NAVY, TEAL, GREEN, AMBER]
card_hdrs = ["Research", "Planning", "Specification", "Implementation"]
card_bodies = [
    "Offline-first sync strategy\nSchema-per-tenant isolation\nReact Native stack\n\n→ WatermelonDB +\nPostgreSQL (schema) +\nObytes RN starter",
    "Stack:\nReact Native\nNestJS\nPostgreSQL\nWatermelonDB\nJWT\n\nUX: large touch\ntargets, high-contrast,\niPad landscape",
    "8 epics · 42 stories\n\nEpic 0: Infra (4)\nEpic 1: Auth (6)\nEpic 2: Multi-tenancy (4)\nEpic 3: Admin (6)\nEpic 4: Time Entry (6)\nEpic 5: Offline Sync (5)\nEpic 6: Corrections (5)\nEpic 7: HR Approval (6)",
    "Story 4-3:\nOne-Tap Clock-In\n\nGiven foreman on\ntime entry screen,\n\nWhen tap clock-in,\n\nThen saves locally\nwithin 1s + visual\nconfirmation +\nqueues for sync",
]
card_h = BB - BT - intro_h - 0.06
for i, (hdr, body, hc) in enumerate(zip(card_hdrs, card_bodies, hdr_cls)):
    x = BL + i*(cw + 0.04)
    box(s11, x, BT+intro_h+0.06, cw, 0.36, hc, hdr, 10, True, WHITE, PP_ALIGN.CENTER)
    box(s11, x, BT+intro_h+0.06+0.36, cw, card_h-0.36, LIGHT_GRAY, body, 8, False, DARK)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 12 — Agents & Tools
# ═══════════════════════════════════════════════════════════════════════════════
s12 = content_slide("BMad Agents & Tools")

# Planning agents row (5 cards)
box(s12, BL, BT, BW, 0.30, NAVY, "Planning Agents — Phase 1", 9, True, WHITE, PP_ALIGN.CENTER)
p_agents = [
    ("Analyst\n(Mary)", "Domain research\nRequirements"),
    ("PM\n(John)", "PRD creation\nScope definition"),
    ("Architect", "Tech decisions\nArchitecture docs"),
    ("UX Designer\n(Sally)", "Interaction patterns\nUI specifications"),
    ("Tech Writer\n(Paige)", "Documentation\nDiagrams"),
]
aw = (BW - 0.16) / 5
for i, (name, role) in enumerate(p_agents):
    x = BL + i*(aw + 0.04)
    box(s12, x, BT+0.30, aw, 0.38, NAVY,       name, 9, True, WHITE, PP_ALIGN.CENTER)
    box(s12, x, BT+0.68, aw, 0.52, LIGHT_NAVY, role, 8, False, DARK,  PP_ALIGN.CENTER)

# Execution agents row (3 wider cards)
ey = BT + 0.30 + 0.38 + 0.52 + 0.14
box(s12, BL, ey, BW, 0.30, GREEN, "Execution Agents — Phase 2", 9, True, WHITE, PP_ALIGN.CENTER)
e_agents = [
    ("Dev  (bmad-dev-story)", "Implements stories from spec bundle"),
    ("QA  (bmad-qa-generate-e2e-tests)", "Automated E2E and API tests"),
    ("Code Reviewer  (bmad-code-review)", "3-layer review:  correctness · edge cases · acceptance criteria"),
]
ew = (BW - 0.08) / 3
for i, (name, role) in enumerate(e_agents):
    x = BL + i*(ew + 0.04)
    box(s12, x, ey+0.30, ew, 0.38, GREEN,       name, 9, True, WHITE, PP_ALIGN.CENTER)
    box(s12, x, ey+0.68, ew, 0.38, LIGHT_GREEN, role, 8, False, DARK)

# Utility skills bar
uy = ey + 0.30 + 0.38 + 0.38 + 0.10
box(s12, BL, uy, BW, 0.30, LIGHT_TEAL,
    "Utility Skills (any time):  bmad-sprint-status  ·  bmad-correct-course  ·  bmad-quick-dev  ·  bmad-checkpoint-preview  ·  /bmad-help",
    8, False, TEAL, PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 13 — Onboarding + Anti-Patterns
# ═══════════════════════════════════════════════════════════════════════════════
s13 = content_slide("Developer Onboarding & Anti-Patterns")

lw = 4.40
rw = BW - lw - 0.18
rx = BL + lw + 0.18

# Left — onboarding weeks
box(s13, BL, BT, lw, 0.34, NAVY, "Onboarding Path", 10, True, WHITE, PP_ALIGN.CENTER)
box(s13, BL, BT+0.34, lw, 0.54, LIGHT_NAVY,
    "Week 1 — Shadow a senior dev on bmad-dev-story\n"
    "Observe: story loading · AC reading · review triage · done definition",
    9, False, DARK)
box(s13, BL, BT+0.88, lw, 0.54, LIGHT_TEAL,
    "Week 2 — Own one story with a senior reviewer\n"
    "Avoid #1 mistake: treating Dev agent as a black box — supervise against the spec",
    9, False, DARK)

# Quick reference
box(s13, BL, BT+1.42+0.08, lw, 0.30, NAVY, "Quick Reference — Skill Sequence", 9, True, WHITE, PP_ALIGN.CENTER)
box(s13, BL, BT+1.72+0.08, lw, 0.36, LIGHT_NAVY,
    "Phase 1:  bmad-technical-research → bmad-create-prd → bmad-create-architecture → bmad-create-epics-and-stories",
    8, False, DARK)
box(s13, BL, BT+2.08+0.08, lw, 0.36, LIGHT_GREEN,
    "Phase 2:  bmad-sprint-planning → bmad-create-story → bmad-dev-story → bmad-code-review → repeat",
    8, False, DARK)

# Right — anti-patterns
box(s13, rx, BT, rw, 0.34, RED, "Anti-Patterns to Avoid", 10, True, WHITE, PP_ALIGN.CENTER)
aps = [
    "✗  Skipping planning under deadline pressure\n   Planning removes pressure — it doesn't add it",
    "✗  Writing vague specs\n   No AC = 3 revision rounds instead of 1",
    "✗  Treating stories as JIRA tickets\n   The embedded context is the point",
    "✗  Dev agent unsupervised on architecture\n   It implements; it does not architect",
    "✗  Dismissing code review findings\n   Every finding must be understood and fixed",
]
ap_h = (BB - BT - 0.34) / len(aps)
for i, ap in enumerate(aps):
    bg = LIGHT_RED if i % 2 == 0 else WHITE
    box(s13, rx, BT+0.34+i*ap_h, rw, ap_h, bg, ap, 8, False, DARK)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 14 — Q&A
# ═══════════════════════════════════════════════════════════════════════════════
s14 = prs.slides.add_slide(L_SECT3)
set_title(s14, "Q & A\nHow a Team Should Run on AI")

# ── Save ──────────────────────────────────────────────────────────────────────
prs.save(OUTPUT)
print(f"Saved {len(prs.slides)} slides → {OUTPUT}")
