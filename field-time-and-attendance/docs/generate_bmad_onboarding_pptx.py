from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from lxml import etree
from pptx.oxml.ns import qn

# ── Leapfrog Brand Palette ─────────────────────────────────────────────────
C_NAVY      = RGBColor(0x10, 0x2B, 0x7B)   # Leapfrog primary navy
C_GREEN     = RGBColor(0x00, 0xCB, 0x5B)   # Leapfrog accent green
C_WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
C_BLACK     = RGBColor(0x00, 0x00, 0x00)
C_GRAY      = RGBColor(0x59, 0x59, 0x59)
C_LIGHT_BG  = RGBColor(0xF4, 0xF6, 0xFB)   # near-white blue tint
C_NAVY_LIGHT= RGBColor(0xD6, 0xDD, 0xF5)   # light navy tint
C_GREEN_LIGHT=RGBColor(0xCC, 0xF5, 0xE0)   # light green tint
C_AMBER     = RGBColor(0xFF, 0xA0, 0x00)
C_AMBER_LIGHT=RGBColor(0xFF, 0xF0, 0xCC)
C_RED       = RGBColor(0xC0, 0x23, 0x23)
C_RED_LIGHT = RGBColor(0xFA, 0xDD, 0xDD)
C_SLATE     = RGBColor(0x37, 0x47, 0x6F)   # dark navy variant

# ── Canvas ─────────────────────────────────────────────────────────────────
W = Inches(10)
H = Inches(5.625)

prs = Presentation(
    "/Users/nadeeshandevon/Samples/bmad-example/docs/Leapfrog Template - For Internal.pptx"
)
prs.slide_width  = W
prs.slide_height = H
BLANK = prs.slide_layouts[10]   # BLANK layout


# ── Helpers ────────────────────────────────────────────────────────────────
def add_slide():
    return prs.slides.add_slide(BLANK)

def rect(sl, l, t, w, h, fill, line_color=None, line_w=Pt(1)):
    s = sl.shapes.add_shape(1, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line_color:
        s.line.color.rgb = line_color
        s.line.width = line_w
    else:
        s.line.fill.background()
    return s

def rrect(sl, l, t, w, h, fill, line_color=None):
    s = sl.shapes.add_shape(5, l, t, w, h)
    s.adjustments[0] = 0.05
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line_color:
        s.line.color.rgb = line_color
        s.line.width = Pt(1.5)
    else:
        s.line.fill.background()
    return s

def tb(sl, l, t, w, h, text, size, bold=False, color=None,
       align=PP_ALIGN.LEFT, italic=False):
    txb = sl.shapes.add_textbox(l, t, w, h)
    tf  = txb.text_frame
    tf.word_wrap = True
    p   = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size   = Pt(size)
    run.font.bold   = bold
    run.font.italic = italic
    run.font.color.rgb = color or C_BLACK
    return txb

def multi_line_tb(sl, l, t, w, h, lines, align=PP_ALIGN.LEFT):
    """lines = list of (text, size, bold, color, italic)"""
    txb = sl.shapes.add_textbox(l, t, w, h)
    tf  = txb.text_frame
    tf.word_wrap = True
    for i, (text, size, bold, color, italic) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_before = Pt(1)
        run = p.add_run()
        run.text = text
        run.font.size   = Pt(size)
        run.font.bold   = bold
        run.font.italic = italic
        run.font.color.rgb = color

def arrow(sl, x1, y1, x2, y2, color=C_NAVY, w=Pt(2)):
    sp = sl.shapes.add_connector(1, x1, y1, x2, y2)
    sp.line.color.rgb = color
    sp.line.width = w
    ln = sp._element.spPr.find(qn('a:ln'))
    if ln is None:
        ln = etree.SubElement(sp._element.spPr, qn('a:ln'))
    head = etree.SubElement(ln, qn('a:headEnd'))
    head.set('type', 'arrow'); head.set('w', 'med'); head.set('len', 'med')

def header(sl, title, sub=None):
    """Standard slide header with navy bar and green accent stripe."""
    rect(sl, 0, 0, W, Inches(0.95), C_NAVY)
    rect(sl, 0, Inches(0.95), W, Inches(0.06), C_GREEN)
    tb(sl, Inches(0.4), Inches(0.12), Inches(9.2), Inches(0.6),
       title, 22, bold=True, color=C_WHITE)
    if sub:
        tb(sl, Inches(0.4), Inches(0.65), Inches(9.2), Inches(0.32),
           sub, 10, color=RGBColor(0xB0, 0xC4, 0xF0))

def footer(sl, text):
    rect(sl, 0, Inches(5.3), W, Inches(0.325), C_LIGHT_BG)
    tb(sl, Inches(0.35), Inches(5.32), Inches(9.3), Inches(0.28),
       text, 8, color=C_GRAY, italic=True)

def lf_logo_area(sl):
    """Leapfrog green dot in bottom-right corner."""
    dot = sl.shapes.add_shape(9, Inches(9.6), Inches(5.25), Inches(0.2), Inches(0.2))
    dot.fill.solid(); dot.fill.fore_color.rgb = C_GREEN
    dot.line.fill.background()


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 1 — Title
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
rect(sl, 0, 0, Inches(4.5), H, C_NAVY)
rect(sl, Inches(4.5), 0, Inches(0.08), H, C_GREEN)
rect(sl, Inches(4.58), 0, W - Inches(4.58), H, C_LIGHT_BG)

# Green accent dots on dark panel
for i in range(4):
    dot = sl.shapes.add_shape(9, Inches(0.4 + i * 0.5), Inches(4.9),
                               Inches(0.28), Inches(0.28))
    dot.fill.solid()
    dot.fill.fore_color.rgb = C_GREEN if i == 0 else RGBColor(0x30, 0x50, 0xAA)
    dot.line.fill.background()

tb(sl, Inches(0.35), Inches(0.9), Inches(3.9), Inches(0.4),
   "LFT Engineering · AI Methodology", 10, color=C_GREEN)
tb(sl, Inches(0.35), Inches(1.35), Inches(3.9), Inches(1.5),
   "How a Team Should Run on AI", 28, bold=True, color=C_WHITE)
tb(sl, Inches(0.35), Inches(2.9), Inches(3.9), Inches(0.5),
   "Proposing BMad as the LFT Engineering Default", 12,
   color=RGBColor(0xB0, 0xC4, 0xF0))
tb(sl, Inches(0.35), Inches(3.5), Inches(3.9), Inches(0.35),
   "Developer Onboarding Session · 30 min", 10,
   color=RGBColor(0x78, 0x90, 0xC0))

tb(sl, Inches(4.85), Inches(0.9), Inches(4.8), Inches(0.4),
   "Session Outcomes", 12, bold=True, color=C_NAVY)
outcomes = [
    "Understand what problem BMad solves that individual AI usage does not",
    "Know your role in a BMad workflow",
    "Know what 'done' looks like in a BMad story cycle",
]
ty = Inches(1.4)
for o in outcomes:
    dot2 = sl.shapes.add_shape(9, Inches(4.85), ty + Inches(0.08),
                                Inches(0.18), Inches(0.18))
    dot2.fill.solid(); dot2.fill.fore_color.rgb = C_GREEN
    dot2.line.fill.background()
    tb(sl, Inches(5.15), ty, Inches(4.5), Inches(0.5), o, 11, color=C_GRAY)
    ty += Inches(0.58)

tb(sl, Inches(4.85), Inches(5.0), Inches(4.8), Inches(0.3),
   "2026-05-20", 9, color=C_GRAY)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 2 — Agenda
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "Agenda")

items = [
    ("1",  "Why We Are Here — Organisational Direction",    C_NAVY,  C_NAVY_LIGHT),
    ("2",  "What is BMad and Why",                          C_NAVY,  C_NAVY_LIGHT),
    ("3",  "Traditional AI vs Spec-Driven AI",              C_SLATE, C_NAVY_LIGHT),
    ("4",  "The Two-Phase Model",                           C_SLATE, C_NAVY_LIGHT),
    ("5",  "How to Start: BMad in a Real SDLC",             C_GREEN, C_GREEN_LIGHT),
    ("6",  "Agents and Tools Available",                    C_GREEN, C_GREEN_LIGHT),
    ("7",  "LLM Tools and BMad Compatibility",              C_AMBER, C_AMBER_LIGHT),
    ("8",  "Session Discipline",                            C_AMBER, C_AMBER_LIGHT),
    ("9",  "Onboarding + Anti-Patterns",                    C_RED,   C_RED_LIGHT),
    ("10", "Demo — Project + JIRA Board",                   C_GREEN, C_GREEN_LIGHT),
    ("11", "Q&A",                                           C_NAVY,  C_NAVY_LIGHT),
]

col_w = Inches(4.55)
row_h = Inches(0.42)
cols  = [Inches(0.35), Inches(5.1)]
top   = Inches(1.12)

for i, (num, text, dark, light) in enumerate(items):
    ci = i % 2
    ri = i // 2
    lx = cols[ci]
    ty = top + ri * row_h
    rrect(sl, lx, ty, col_w, row_h - Inches(0.04), light, dark)
    badge = sl.shapes.add_shape(9, lx + Inches(0.08), ty + Inches(0.06),
                                 Inches(0.28), Inches(0.28))
    badge.fill.solid(); badge.fill.fore_color.rgb = dark
    badge.line.fill.background()
    tb(sl, lx + Inches(0.08), ty + Inches(0.06), Inches(0.28), Inches(0.28),
       num, 9, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    tb(sl, lx + Inches(0.44), ty + Inches(0.08), col_w - Inches(0.5), Inches(0.28),
       text, 10, color=dark)

lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 3 — Why We Are Here
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "Why We Are Here", "The organisational direction behind this session")

tb(sl, Inches(0.35), Inches(1.1), Inches(9.3), Inches(0.45),
   "Every developer on the team already uses AI — but everyone uses it differently.", 13,
   bold=True, color=C_NAVY)
tb(sl, Inches(0.35), Inches(1.55), Inches(9.3), Inches(0.38),
   "AI amplifies individual decisions. It does not align a team. This creates invisible inconsistencies that grow with team size.", 11, color=C_GRAY)

problems = [
    ("No shared context",   "Each AI session starts cold. What was decided yesterday is unknown today."),
    ("Inconsistent quality","Different developers get different answers to the same technical question."),
    ("No audit trail",      "No one can explain why an architectural decision was made three weeks ago."),
    ("Scope drift",         "AI suggests additions freely. Without a spec, scope expands unchecked."),
]
bw, bh, gap = Inches(2.2), Inches(1.55), Inches(0.12)
lx = Inches(0.35)
for i, (title, body) in enumerate(problems):
    rrect(sl, lx, Inches(2.05), bw, bh, C_NAVY_LIGHT, C_NAVY)
    rect(sl, lx, Inches(2.05), bw, Inches(0.36), C_NAVY)
    tb(sl, lx + Inches(0.1), Inches(2.08), bw - Inches(0.2), Inches(0.3),
       title, 10, bold=True, color=C_WHITE)
    tb(sl, lx + Inches(0.1), Inches(2.48), bw - Inches(0.2), Inches(1.0),
       body, 9, color=C_NAVY)
    lx += bw + gap

# Goal bar
rrect(sl, Inches(0.35), Inches(3.8), Inches(9.3), Inches(0.78), C_GREEN_LIGHT, C_GREEN)
rect(sl, Inches(0.35), Inches(3.8), Inches(0.18), Inches(0.78), C_GREEN)
tb(sl, Inches(0.65), Inches(3.88), Inches(8.8), Inches(0.3),
   "LFT Goal: Move from individual AI usage to team-level AI coordination", 11, bold=True, color=C_NAVY)
tb(sl, Inches(0.65), Inches(4.2), Inches(8.8), Inches(0.3),
   "Shared methodology · Shared artifacts · Consistent quality gates · Full audit trail", 10, color=C_GRAY)

footer(sl, "This is not about restricting AI usage — it is about establishing a floor that makes AI-assisted delivery predictable.")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 4 — What is BMad and Why
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "What is BMad and Why")

tb(sl, Inches(0.35), Inches(1.1), Inches(9.3), Inches(0.38),
   "BMad (Breakthrough Method for Agile AI-Driven Development) — a structured four-phase framework that uses role-specialized AI agents to guide a team from raw idea to production-ready code.", 10, color=C_GRAY)

rows = [
    ("Context loss",        "Every new AI session forgets everything",          "Artifacts carry context persistently"),
    ("Inconsistent output", "Different devs get different answers",              "All agents read from the same approved documents"),
    ("Architecture drift",  "Decisions made ad hoc mid-sprint",                 "All architecture decisions made in Phase 1, documented, validated"),
    ("Scope creep",         "Features grow unchecked as AI suggests additions", "PRD defines explicit MVP boundary; out-of-scope is a first-class artifact"),
    ("Junior dev gaps",     "\"I don't know if this is the right approach\"",   "Given/When/Then criteria eliminate ambiguity"),
    ("No audit trail",      "Cannot explain why a decision was made",           "Every decision traces: code → story → requirement → business problem"),
]
hdr_top = Inches(1.58)
rect(sl, Inches(0.35), hdr_top, Inches(9.3), Inches(0.3), C_NAVY)
for ci, (hdr, cw, cx) in enumerate(zip(["Problem", "Without BMad", "With BMad"],
                                        [Inches(1.8), Inches(3.6), Inches(3.7)],
                                        [Inches(0.35), Inches(2.15), Inches(5.75)])):
    tb(sl, cx + Inches(0.08), hdr_top + Inches(0.04), cw, Inches(0.22),
       hdr, 9, bold=True, color=C_WHITE)

for ri, (prob, without, with_) in enumerate(rows):
    ty  = hdr_top + Inches(0.3) + ri * Inches(0.52)
    bg  = C_NAVY_LIGHT if ri % 2 == 0 else C_WHITE
    rect(sl, Inches(0.35), ty, Inches(9.3), Inches(0.5), bg)
    tb(sl, Inches(0.43), ty + Inches(0.1), Inches(1.65), Inches(0.3), prob, 9, bold=True, color=C_NAVY)
    tb(sl, Inches(2.23), ty + Inches(0.1), Inches(3.4), Inches(0.3), without, 9, color=C_RED)
    tb(sl, Inches(5.83), ty + Inches(0.1), Inches(3.6), Inches(0.3), with_, 9, color=RGBColor(0x00,0x80,0x40))

footer(sl, "A wrong architecture decision caught in planning costs an afternoon. The same decision caught mid-sprint costs a week of rework.")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 5 — Traditional AI vs Spec-Driven
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "Traditional AI vs Spec-Driven AI Development")

# Two columns
rect(sl, Inches(0.35), Inches(1.05), Inches(4.5), Inches(4.3), C_RED_LIGHT, C_RED)
rect(sl, Inches(5.15), Inches(1.05), Inches(4.5), Inches(4.3), C_GREEN_LIGHT, C_GREEN)
rect(sl, Inches(0.35), Inches(1.05), Inches(4.5), Inches(0.42), C_RED)
rect(sl, Inches(5.15), Inches(1.05), Inches(4.5), Inches(0.42), RGBColor(0x00, 0x90, 0x40))

tb(sl, Inches(0.55), Inches(1.1), Inches(4.1), Inches(0.3),
   "Traditional AI Usage", 12, bold=True, color=C_WHITE)
tb(sl, Inches(5.35), Inches(1.1), Inches(4.1), Inches(0.3),
   "Spec-Driven AI (BMad)", 12, bold=True, color=C_WHITE)

comparisons = [
    ("One developer, one conversation",             "Team-wide shared artifacts"),
    ("Context resets every session",                "Context carried in documents, not memory"),
    ("AI generates code from a vague prompt",       "AI generates code from a verified story spec"),
    ("Decisions made mid-implementation",           "Decisions made in planning, documented, validated"),
    ("Code review is informal or skipped",          "Code review is a structured, mandatory gate"),
    ("Junior dev accepts any AI answer",            "Junior dev executes against a team-approved spec"),
]
ty = Inches(1.58)
for left, right in comparisons:
    tb(sl, Inches(0.55), ty, Inches(4.1), Inches(0.48), f"✗  {left}", 9, color=C_RED)
    tb(sl, Inches(5.35), ty, Inches(4.1), Inches(0.48), f"✓  {right}", 9, color=RGBColor(0x00, 0x70, 0x30))
    ty += Inches(0.52)

# VS badge
vs = sl.shapes.add_shape(9, Inches(4.7), Inches(2.6), Inches(0.6), Inches(0.6))
vs.fill.solid(); vs.fill.fore_color.rgb = C_NAVY; vs.line.fill.background()
tb(sl, Inches(4.7), Inches(2.62), Inches(0.6), Inches(0.38),
   "VS", 12, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)

footer(sl, "The difference is who carries the context. In BMad it lives in artifacts — PRD, Architecture, Stories — not in someone's memory.")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 6 — The Two-Phase Model
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "The Two-Phase Model", "All work splits into two phases separated by a hard handoff")

# Phase 1 box
rrect(sl, Inches(0.3), Inches(1.1), Inches(4.2), Inches(4.15), C_NAVY_LIGHT, C_NAVY)
rect(sl, Inches(0.3), Inches(1.1), Inches(4.2), Inches(0.38), C_NAVY)
tb(sl, Inches(0.45), Inches(1.13), Inches(4.0), Inches(0.3),
   "Phase 1 — Spec-Driven Planning", 11, bold=True, color=C_WHITE)

p1_steps = [
    ("1 · Research",    "Analyst investigates risks & domain",   "Research Report"),
    ("2 · Planning",    "PM defines what to build (PRD + UX)",   "PRD + UX Design"),
    ("3 · Solutioning", "Architect decides how · SM shards work","Architecture + Stories"),
]
ty = Inches(1.58)
for label, desc, artifact in p1_steps:
    rrect(sl, Inches(0.42), ty, Inches(3.95), Inches(0.88), C_WHITE, C_NAVY)
    tb(sl, Inches(0.58), ty + Inches(0.06), Inches(2.4), Inches(0.28),
       label, 10, bold=True, color=C_NAVY)
    tb(sl, Inches(0.58), ty + Inches(0.34), Inches(2.4), Inches(0.46),
       desc, 8, color=C_GRAY)
    rrect(sl, Inches(3.0), ty + Inches(0.12), Inches(1.25), Inches(0.58), C_NAVY_LIGHT, C_NAVY)
    tb(sl, Inches(3.05), ty + Inches(0.2), Inches(1.15), Inches(0.4),
       artifact, 7, bold=True, color=C_NAVY, align=PP_ALIGN.CENTER)
    ty += Inches(1.05)

# Handoff
rrect(sl, Inches(4.6), Inches(2.7), Inches(0.8), Inches(0.65), C_GREEN_LIGHT, C_GREEN)
tb(sl, Inches(4.6), Inches(2.78), Inches(0.8), Inches(0.5),
   "📦\nHandoff", 7, bold=True, color=C_GREEN, align=PP_ALIGN.CENTER)
arrow(sl, Inches(4.5), Inches(3.02), Inches(4.6), Inches(3.02), C_GREEN, Pt(2.5))
arrow(sl, Inches(5.4), Inches(3.02), Inches(5.5), Inches(3.02), C_GREEN, Pt(2.5))

# Phase 2 box
rrect(sl, Inches(5.5), Inches(1.1), Inches(4.15), Inches(4.15), C_GREEN_LIGHT, RGBColor(0x00, 0x90, 0x40))
rect(sl, Inches(5.5), Inches(1.1), Inches(4.15), Inches(0.38), RGBColor(0x00, 0x90, 0x40))
tb(sl, Inches(5.65), Inches(1.13), Inches(3.9), Inches(0.3),
   "Phase 2 — AI-Driven Execution", 11, bold=True, color=C_WHITE)

p2_steps = [
    ("4 · Sprint Planning", "SM organises stories into sprints",         "Sprint Plan"),
    ("5 · Implementation",  "Dev agent implements each story shard",      "Code"),
    ("6 · Review & QA",     "Reviewer + QA — three-layer gate",          "Execution Trace"),
]
ty = Inches(1.58)
for label, desc, artifact in p2_steps:
    rrect(sl, Inches(5.62), ty, Inches(3.95), Inches(0.88), C_WHITE, RGBColor(0x00, 0x90, 0x40))
    tb(sl, Inches(5.78), ty + Inches(0.06), Inches(2.3), Inches(0.28),
       label, 10, bold=True, color=RGBColor(0x00, 0x70, 0x30))
    tb(sl, Inches(5.78), ty + Inches(0.34), Inches(2.3), Inches(0.46),
       desc, 8, color=C_GRAY)
    rrect(sl, Inches(8.2), ty + Inches(0.12), Inches(1.25), Inches(0.58), C_GREEN_LIGHT, RGBColor(0x00, 0x90, 0x40))
    tb(sl, Inches(8.25), ty + Inches(0.2), Inches(1.15), Inches(0.4),
       artifact, 7, bold=True, color=RGBColor(0x00, 0x70, 0x30), align=PP_ALIGN.CENTER)
    ty += Inches(1.05)

footer(sl, "The handoff bundle (story spec + acceptance criteria + PRD + architecture context) eliminates re-briefing at the start of every dev session.")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 7 — SDLC + Four BMad Phases
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "How BMad Maps to the SDLC", "Four phases · Three checkpoints · No phase skipped")

phases = [
    ("Phase 1",    "Research",          ["Technical\nResearch"],                         C_NAVY, C_NAVY_LIGHT),
    ("Phase 2",    "Planning",          ["PRD", "Architecture", "UX Design"],            C_SLATE, C_NAVY_LIGHT),
    ("Phase 3",    "Specification",     ["Epics &\nStories", "Readiness\nCheck"],         C_AMBER, C_AMBER_LIGHT),
    ("Phase 4",    "Implementation",    ["Sprint\nPlanning", "Dev Story", "Code\nReview"],C_GREEN, C_GREEN_LIGHT),
]

bw, bh, gap = Inches(2.1), Inches(3.4), Inches(0.2)
start = Inches(0.35)
top   = Inches(1.12)

for i, (phase, title, artifacts, dark, light) in enumerate(phases):
    lx = start + i * (bw + gap)
    rrect(sl, lx, top, bw, bh, light, dark)
    rect(sl, lx, top, bw, Inches(0.72), dark)
    tb(sl, lx + Inches(0.1), top + Inches(0.06), bw - Inches(0.2), Inches(0.28),
       phase, 9, color=RGBColor(0xCC, 0xCC, 0xFF) if dark == C_NAVY else C_WHITE)
    tb(sl, lx + Inches(0.1), top + Inches(0.34), bw - Inches(0.2), Inches(0.34),
       title, 14, bold=True, color=C_WHITE)
    art_top = top + Inches(0.85)
    for art in artifacts:
        rrect(sl, lx + Inches(0.12), art_top, bw - Inches(0.24), Inches(0.65), C_WHITE, dark)
        tb(sl, lx + Inches(0.18), art_top + Inches(0.1), bw - Inches(0.36), Inches(0.48),
           art, 9, bold=True, color=dark, align=PP_ALIGN.CENTER)
        art_top += Inches(0.78)
    if i < 3:
        arrow(sl, lx + bw + Inches(0.02), top + bh / 2,
              lx + bw + gap - Inches(0.02), top + bh / 2, C_NAVY, Pt(2))
        tb(sl, lx + bw + Inches(0.01), top + bh / 2 + Inches(0.08),
           gap - Inches(0.02), Inches(0.22), "✅", 8, align=PP_ALIGN.CENTER)

footer(sl, "Each checkpoint requires human review and sign-off before the next phase begins. No code is written until Phases 1–3 are complete.")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 8 — e-Commerce Worked Example
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "BMad in Practice — e-Commerce Example",
       "Multi-vendor marketplace: product listings, cart, checkout, order management")

steps = [
    (C_NAVY,  C_NAVY_LIGHT,  "Phase 1 · Research\n1–2 days",
     "Research payment (PCI), vendor data isolation, search at scale\n→ Output: Stripe + schema-per-tenant PostgreSQL + Elasticsearch"),
    (C_SLATE, C_NAVY_LIGHT,  "Phase 2 · Planning\n2–3 days",
     "PRD: 45+ FRs, user journeys, out-of-scope (no mobile/subscriptions for MVP)\nArchitecture: Next.js + NestJS + PostgreSQL + Redis + Stripe + S3"),
    (C_AMBER, C_AMBER_LIGHT, "Phase 3 · Specification\n1–2 days",
     "7 Epics: Auth, Catalog, Browse, Cart, Payments, Orders, Admin\nEach story has Given/When/Then criteria — readiness check before dev"),
    (C_GREEN, C_GREEN_LIGHT, "Phase 4 · Implementation\nOngoing sprints",
     "Loop: create-story → dev-story → code-review → patch → repeat\nNo story merged without passing the three-layer code review gate"),
]

bw, bh, gap = Inches(2.2), Inches(3.5), Inches(0.15)
lx = Inches(0.35)
for dark, light, title, body in steps:
    rrect(sl, lx, Inches(1.1), bw, bh, light, dark)
    rect(sl, lx, Inches(1.1), bw, Inches(0.72), dark)
    tb(sl, lx + Inches(0.1), Inches(1.14), bw - Inches(0.2), Inches(0.64),
       title, 10, bold=True, color=C_WHITE)
    tb(sl, lx + Inches(0.1), Inches(1.9), bw - Inches(0.2), Inches(2.55),
       body, 9, color=dark)
    if lx < Inches(9):
        arrow(sl, lx + bw + Inches(0.01), Inches(2.85),
              lx + bw + gap - Inches(0.01), Inches(2.85), C_NAVY, Pt(1.5))
    lx += bw + gap

footer(sl, "One day of research eliminates weeks of mid-sprint rework. All 42 stories ready before development starts — no developer waits on 'what next?'")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 9 — Agents and Tools
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "Agents and Tools Available")

# Phase 1 agents
tb(sl, Inches(0.35), Inches(1.08), Inches(4.3), Inches(0.3),
   "Planning Agents — Phase 1", 11, bold=True, color=C_NAVY)
p1_agents = [
    ("Analyst (Mary)",      "Elicits requirements, researches domain"),
    ("PM (John)",           "Leads PRD creation, defines scope"),
    ("Architect",           "Technology decisions, architecture docs"),
    ("UX Designer (Sally)", "Interaction patterns, UI specifications"),
    ("Tech Writer (Paige)", "Documentation, diagrams, validation"),
]
ty = Inches(1.44)
for name, role in p1_agents:
    rrect(sl, Inches(0.35), ty, Inches(4.3), Inches(0.46), C_NAVY_LIGHT, C_NAVY)
    tb(sl, Inches(0.5), ty + Inches(0.06), Inches(1.6), Inches(0.28),
       name, 9, bold=True, color=C_NAVY)
    tb(sl, Inches(2.15), ty + Inches(0.06), Inches(2.3), Inches(0.28),
       role, 9, color=C_GRAY)
    ty += Inches(0.52)

# Phase 2 agents
tb(sl, Inches(4.85), Inches(1.08), Inches(4.8), Inches(0.3),
   "Execution Agents — Phase 2", 11, bold=True, color=RGBColor(0x00, 0x80, 0x40))
p2_agents = [
    ("Dev",           "bmad-dev-story",           "Implements stories from spec"),
    ("QA",            "bmad-qa-generate-e2e-tests","E2E and API test generation"),
    ("Code Reviewer", "bmad-code-review",          "3-layer adversarial review"),
]
ty = Inches(1.44)
for name, skill, role in p2_agents:
    rrect(sl, Inches(4.85), ty, Inches(4.8), Inches(0.46), C_GREEN_LIGHT, RGBColor(0x00, 0x90, 0x40))
    tb(sl, Inches(5.0), ty + Inches(0.06), Inches(1.2), Inches(0.28),
       name, 9, bold=True, color=RGBColor(0x00, 0x70, 0x30))
    tb(sl, Inches(6.25), ty + Inches(0.06), Inches(3.2), Inches(0.28),
       role, 9, color=C_GRAY)
    ty += Inches(0.52)

ty += Inches(0.1)

# MCPs
tb(sl, Inches(4.85), ty, Inches(4.8), Inches(0.28),
   "Mandatory MCPs (Tool Integrations)", 10, bold=True, color=C_NAVY)
ty += Inches(0.32)
mcps = ["filesystem", "git", "github / gitlab", "jira / linear", "slack"]
for i, mcp in enumerate(mcps):
    lx2 = Inches(4.85) + (i % 3) * Inches(1.62)
    ty2 = ty + (i // 3) * Inches(0.36)
    rrect(sl, lx2, ty2, Inches(1.55), Inches(0.3), C_NAVY, C_NAVY)
    tb(sl, lx2 + Inches(0.08), ty2 + Inches(0.05), Inches(1.4), Inches(0.22),
       mcp, 8, bold=True, color=C_WHITE)

# Utility skills
ty2 = Inches(1.44)
tb(sl, Inches(0.35), Inches(4.22), Inches(4.3), Inches(0.28),
   "Utility Skills (Anytime)", 10, bold=True, color=C_NAVY)
utils = ["bmad-sprint-status", "bmad-correct-course", "bmad-quick-dev", "bmad-checkpoint-preview"]
ty3 = Inches(4.56)
for u in utils:
    rrect(sl, Inches(0.35), ty3, Inches(4.3), Inches(0.26), C_LIGHT_BG, C_GRAY)
    tb(sl, Inches(0.5), ty3 + Inches(0.04), Inches(4.0), Inches(0.2), u, 8, color=C_SLATE)
    ty3 += Inches(0.3)

footer(sl, "For help at any point: /bmad-help")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 10 — LLM Tools + Claude Code
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "LLM Tools and BMad Compatibility",
       "How Claude Code executes BMad — and where other tools fit")

# Left: Claude Code capabilities
tb(sl, Inches(0.35), Inches(1.08), Inches(4.3), Inches(0.3),
   "How Claude Code Executes BMad", 11, bold=True, color=C_NAVY)
capabilities = [
    ("File system access",   "Reads story bundles, writes code, updates sprint YAML directly"),
    ("MCP integrations",     "Connects to git, GitHub, Jira, Slack in a structured, repeatable way"),
    ("Skill invocation",     "/bmad-dev-story, /bmad-code-review — loaded from .claude/skills/"),
    ("Shell execution",      "Runs tests, linters, CI scripts inline — verifies code before review"),
    ("Long context window",  "Loads full story + PRD section + architecture without summarization"),
]
ty = Inches(1.44)
for cap, desc in capabilities:
    rrect(sl, Inches(0.35), ty, Inches(4.3), Inches(0.52), C_NAVY_LIGHT, C_NAVY)
    dot = sl.shapes.add_shape(9, Inches(0.45), ty + Inches(0.18), Inches(0.16), Inches(0.16))
    dot.fill.solid(); dot.fill.fore_color.rgb = C_GREEN; dot.line.fill.background()
    tb(sl, Inches(0.68), ty + Inches(0.05), Inches(3.85), Inches(0.22), cap, 9, bold=True, color=C_NAVY)
    tb(sl, Inches(0.68), ty + Inches(0.27), Inches(3.85), Inches(0.22), desc, 8, color=C_GRAY)
    ty += Inches(0.58)

# Right: compatibility table
tb(sl, Inches(4.85), Inches(1.08), Inches(4.8), Inches(0.3),
   "LLM Tool Compatibility", 11, bold=True, color=C_NAVY)

rect(sl, Inches(4.85), Inches(1.44), Inches(4.8), Inches(0.3), C_NAVY)
for ci, (hdr, cw, cx) in enumerate(zip(
    ["Tool", "File Sys", "MCP", "BMad Fit"],
    [Inches(1.5), Inches(0.8), Inches(0.65), Inches(1.6)],
    [Inches(4.93), Inches(6.43), Inches(7.23), Inches(7.88)])):
    tb(sl, cx, Inches(1.48), cw, Inches(0.22), hdr, 8, bold=True, color=C_WHITE)

tools = [
    ("Claude Code",    "✅ Full",   "✅ Native", "All phases — primary BMad runtime",   C_GREEN_LIGHT, RGBColor(0x00, 0x90, 0x40)),
    ("Cursor",         "✅ Editor", "❌",        "Phase 2 editing; no skill workflow",   C_AMBER_LIGHT, C_AMBER),
    ("Windsurf",       "✅ Editor", "❌",        "Similar to Cursor",                    C_AMBER_LIGHT, C_AMBER),
    ("GitHub Copilot", "⚠️ Limited","❌",        "Autocomplete only",                    C_RED_LIGHT,   C_RED),
    ("Aider",          "✅ CLI",    "❌",        "File editing; no MCP or skills",        C_AMBER_LIGHT, C_AMBER),
    ("ChatGPT",        "❌",        "❌",        "Phase 1 planning conversations only",  C_RED_LIGHT,   C_RED),
    ("Gemini",         "⚠️ Upload", "❌",        "Phase 1 planning; limited files",      C_RED_LIGHT,   C_RED),
]
ty = Inches(1.74)
for name, fs, mcp_s, fit, bg, border in tools:
    rect(sl, Inches(4.85), ty, Inches(4.8), Inches(0.44), bg)
    tb(sl, Inches(4.93), ty + Inches(0.1), Inches(1.42), Inches(0.24), name, 9, bold=True, color=border)
    tb(sl, Inches(6.43), ty + Inches(0.1), Inches(0.72), Inches(0.24), fs,   8, color=C_GRAY, align=PP_ALIGN.CENTER)
    tb(sl, Inches(7.23), ty + Inches(0.1), Inches(0.57), Inches(0.24), mcp_s,8, color=C_GRAY, align=PP_ALIGN.CENTER)
    tb(sl, Inches(7.88), ty + Inches(0.1), Inches(1.68), Inches(0.24), fit,  8, color=border)
    ty += Inches(0.46)

footer(sl, "BMad is designed for Claude Code. Other tools assist specific sub-tasks but cannot replicate the closed-loop skill + MCP + file system integration.")
lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 11 — Session Discipline
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "Session Discipline — The Non-Negotiable Rule")

tb(sl, Inches(0.35), Inches(1.08), Inches(9.3), Inches(0.35),
   "AI agents do not carry memory across sessions. Context lives in your artifacts, not in the conversation.", 12,
   bold=True, color=C_NAVY)

rules = [
    ("Starting a new phase",           "Always start a fresh AI agent session"),
    ("Resuming mid-implementation",     "Load the story file explicitly at session start"),
    ("Architecture question during dev","Reference the architecture doc — do not let the Dev agent improvise"),
    ("Scope question during dev",       "Reference the PRD — do not let the Dev agent decide scope"),
]
ty = Inches(1.55)
for situation, action in rules:
    rrect(sl, Inches(0.35), ty, Inches(9.3), Inches(0.5), C_NAVY_LIGHT, C_NAVY)
    rect(sl, Inches(0.35), ty, Inches(3.4), Inches(0.5), C_NAVY)
    tb(sl, Inches(0.5), ty + Inches(0.12), Inches(3.1), Inches(0.28), situation, 9, bold=True, color=C_WHITE)
    tb(sl, Inches(3.85), ty + Inches(0.12), Inches(5.65), Inches(0.28), action, 10, color=C_NAVY)
    ty += Inches(0.58)

tb(sl, Inches(0.35), Inches(3.98), Inches(9.3), Inches(0.3),
   "What happens when you break this rule:", 10, bold=True, color=C_RED)
consequences = [
    "AI blends assumptions from earlier discussions into new artifacts",
    "The Dev agent makes architecture decisions it should not own",
    "Story acceptance criteria contradict the PRD because the agent 'remembered' an informal discussion",
]
ty = Inches(4.3)
for c in consequences:
    tb(sl, Inches(0.55), ty, Inches(9.0), Inches(0.3), f"✗  {c}", 10, color=C_RED)
    ty += Inches(0.34)

lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 12 — Onboarding + Anti-Patterns
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
header(sl, "Onboarding + Anti-Patterns to Watch For")

# Onboarding left
tb(sl, Inches(0.35), Inches(1.08), Inches(4.3), Inches(0.3),
   "Onboarding as a Developer", 11, bold=True, color=C_NAVY)

onboard = [
    ("Week 1 — Shadow",  "Shadow a senior dev running bmad-dev-story. Observe: story loading, acceptance criteria, review triage, done definition."),
    ("Week 2 — Own",     "Take ownership of one story with a senior reviewer. Catch the most common mistake: treating the Dev agent as a black box."),
    ("Your job",         "1. Load story with full context\n2. Supervise against acceptance criteria\n3. Catch architecture deviations\n4. Triage review findings — never dismiss Patch items"),
]
ty = Inches(1.44)
for title, body in onboard:
    rrect(sl, Inches(0.35), ty, Inches(4.3), Inches(1.1), C_NAVY_LIGHT, C_NAVY)
    rect(sl, Inches(0.35), ty, Inches(4.3), Inches(0.3), C_NAVY)
    tb(sl, Inches(0.5), ty + Inches(0.04), Inches(4.0), Inches(0.24), title, 10, bold=True, color=C_WHITE)
    tb(sl, Inches(0.5), ty + Inches(0.36), Inches(4.0), Inches(0.7), body, 9, color=C_NAVY)
    ty += Inches(1.18)

# Anti-patterns right
tb(sl, Inches(4.85), Inches(1.08), Inches(4.8), Inches(0.3),
   "Anti-Patterns to Watch For", 11, bold=True, color=C_RED)
antipatterns = [
    ("Skipping planning under deadline pressure",
     "Planning phases remove schedule pressure — skipping them creates it"),
    ("Running BMad verbatim without adaptation",
     "Use bmad-quick-dev for small work. Full cycle is for new epics only"),
    ("Treating sharded stories as JIRA tickets",
     "The context in the story file is what makes the Dev agent accurate"),
    ("Dev agent unsupervised on architecture",
     "Dev agent implements — it does not architect. Any unknown tech = human decision first"),
    ("Dismissing code review findings",
     "Every Patch must be fixed. Every Decision needs team input. Defer ≠ ignore"),
]
ty = Inches(1.44)
for title, body in antipatterns:
    rrect(sl, Inches(4.85), ty, Inches(4.8), Inches(0.72), C_RED_LIGHT, C_RED)
    rect(sl, Inches(4.85), ty, Inches(0.18), Inches(0.72), C_RED)
    tb(sl, Inches(5.1), ty + Inches(0.06), Inches(4.4), Inches(0.26), title, 9, bold=True, color=C_RED)
    tb(sl, Inches(5.1), ty + Inches(0.34), Inches(4.4), Inches(0.32), body, 8, color=C_GRAY)
    ty += Inches(0.8)

lf_logo_area(sl)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 13 — DEMO
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
rect(sl, 0, 0, W, H, C_NAVY)
rect(sl, 0, Inches(1.0), W, Inches(0.06), C_GREEN)

tb(sl, Inches(0.5), Inches(0.22), Inches(9.0), Inches(0.6),
   "Demo", 36, bold=True, color=C_WHITE)
tb(sl, Inches(0.5), Inches(0.85), Inches(9.0), Inches(0.3),
   "Live walkthrough — project in action + JIRA board", 13, color=C_GREEN)

# Demo item 1
rrect(sl, Inches(0.4), Inches(1.28), Inches(4.4), Inches(3.9), C_SLATE, C_GREEN)
rect(sl, Inches(0.4), Inches(1.28), Inches(4.4), Inches(0.44), C_GREEN)
tb(sl, Inches(0.6), Inches(1.32), Inches(4.0), Inches(0.36),
   "1 · BMad Project Showcase", 13, bold=True, color=C_NAVY)
demo1_points = [
    "Show the planning artifact chain:\n   PRD → Architecture → Sharded Stories",
    "Open a live story file — show the full bundle\n   (spec, acceptance criteria, arch reference)",
    "Run /bmad-dev-story on a story — show the\n   Dev agent reading and executing the spec",
    "Show code review output with Patch / Decision /\n   Defer categories posted to the PR",
    "Show sprint-status.yaml — the source of truth\n   that drives all status tracking",
]
ty = Inches(1.82)
for pt in demo1_points:
    dot2 = sl.shapes.add_shape(9, Inches(0.55), ty + Inches(0.06),
                                Inches(0.14), Inches(0.14))
    dot2.fill.solid(); dot2.fill.fore_color.rgb = C_GREEN; dot2.line.fill.background()
    tb(sl, Inches(0.78), ty, Inches(3.85), Inches(0.52), pt, 9, color=C_WHITE)
    ty += Inches(0.6)

# Demo item 2
rrect(sl, Inches(5.2), Inches(1.28), Inches(4.4), Inches(3.9), C_SLATE, C_AMBER)
rect(sl, Inches(5.2), Inches(1.28), Inches(4.4), Inches(0.44), C_AMBER)
tb(sl, Inches(5.4), Inches(1.32), Inches(4.0), Inches(0.36),
   "2 · JIRA Board Walkthrough", 13, bold=True, color=C_NAVY)
demo2_points = [
    "Show the JIRA board mirroring sprint-status.yaml\n   — all 42 stories synced across 3 sprints",
    "Demonstrate /jira-sync — live push from\n   local YAML → JIRA in one command",
    "Show a JIRA ticket: full acceptance criteria,\n   implementation notes, dev guidance attached",
    "Show bidirectional sync: PM updates in JIRA,\n   /jira-sync pulls back to local YAML",
    "Show auto PR comment sync — code review\n   findings posted as inline GitHub comments",
]
ty = Inches(1.82)
for pt in demo2_points:
    dot3 = sl.shapes.add_shape(9, Inches(5.35), ty + Inches(0.06),
                                Inches(0.14), Inches(0.14))
    dot3.fill.solid(); dot3.fill.fore_color.rgb = C_AMBER; dot3.line.fill.background()
    tb(sl, Inches(5.58), ty, Inches(3.85), Inches(0.52), pt, 9, color=C_WHITE)
    ty += Inches(0.6)

# Divider dot
dot4 = sl.shapes.add_shape(9, Inches(4.93), Inches(3.1), Inches(0.14), Inches(0.14))
dot4.fill.solid(); dot4.fill.fore_color.rgb = C_GREEN; dot4.line.fill.background()


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 14 — Q&A / Closing
# ═══════════════════════════════════════════════════════════════════════════
sl = add_slide()
rect(sl, 0, 0, W, H, C_NAVY)
rect(sl, 0, Inches(3.5), W, Inches(0.06), C_GREEN)

tb(sl, Inches(1.0), Inches(0.7), Inches(8.0), Inches(1.5),
   "Q & A", 56, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)

tb(sl, Inches(1.0), Inches(2.2), Inches(8.0), Inches(0.42),
   "How a Team Should Run on AI — Proposing BMad as the LFT Engineering Default",
   12, color=C_GREEN, align=PP_ALIGN.CENTER)

summary_items = [
    "Individual AI usage does not align a team — BMad does",
    "Phase 1 makes all decisions. Phase 2 executes them.",
    "Context lives in artifacts, not in conversations",
    "Every story through the gate: spec → dev → review → done",
]
ty = Inches(3.72)
for item in summary_items:
    dot5 = sl.shapes.add_shape(9, Inches(2.8), ty + Inches(0.08),
                                Inches(0.16), Inches(0.16))
    dot5.fill.solid(); dot5.fill.fore_color.rgb = C_GREEN; dot5.line.fill.background()
    tb(sl, Inches(3.08), ty, Inches(5.5), Inches(0.32), item, 10, color=RGBColor(0xB0, 0xC4, 0xF0))
    ty += Inches(0.36)

tb(sl, Inches(1.0), Inches(5.1), Inches(8.0), Inches(0.28),
   "docs/bmad-developer-onboarding-guide.md  ·  2026-05-20",
   9, color=RGBColor(0x55, 0x66, 0x99), align=PP_ALIGN.CENTER)


# ── Save ───────────────────────────────────────────────────────────────────
out = "/Users/nadeeshandevon/Samples/bmad-example/docs/BMad_LFT_Developer_Onboarding.pptx"
prs.save(out)
print(f"Saved: {out}  ({len(prs.slides)} slides)")
