from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from lxml import etree
from pptx.oxml.ns import qn

# ── Palette ────────────────────────────────────────────────────────────────
C_DARK      = RGBColor(0x1A, 0x23, 0x2F)
C_WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
C_LIGHT_BG  = RGBColor(0xF7, 0xF9, 0xFC)
C_ACCENT    = RGBColor(0x1E, 0x88, 0xE5)

C_P1_DARK   = RGBColor(0x0D, 0x47, 0xA1)
C_P1_LIGHT  = RGBColor(0xBB, 0xDE, 0xFB)
C_P2_DARK   = RGBColor(0x1B, 0x5E, 0x20)
C_P2_LIGHT  = RGBColor(0xC8, 0xE6, 0xC9)
C_P3_DARK   = RGBColor(0xBF, 0x36, 0x0C)
C_P3_LIGHT  = RGBColor(0xFF, 0xE0, 0xB2)
C_P4_DARK   = RGBColor(0x4A, 0x14, 0x8C)
C_P4_LIGHT  = RGBColor(0xE1, 0xBE, 0xE7)
C_GOLD_DARK = RGBColor(0x7B, 0x58, 0x00)
C_GOLD_LIGHT= RGBColor(0xFF, 0xF9, 0xC4)
C_RED_DARK  = RGBColor(0xB7, 0x1C, 0x1C)
C_RED_LIGHT = RGBColor(0xFF, 0xCC, 0xBC)

PHASE_COLORS = [
    (C_P1_DARK, C_P1_LIGHT),
    (C_P2_DARK, C_P2_LIGHT),
    (C_P3_DARK, C_P3_LIGHT),
    (C_P4_DARK, C_P4_LIGHT),
]

W = Inches(13.33)
H = Inches(7.5)

prs = Presentation()
prs.slide_width  = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]


# ── Helpers ────────────────────────────────────────────────────────────────
def rect(slide, l, t, w, h, fill, line=None):
    shape = slide.shapes.add_shape(1, l, t, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def rounded_rect(slide, l, t, w, h, fill, line_color=None):
    shape = slide.shapes.add_shape(5, l, t, w, h)
    shape.adjustments[0] = 0.05
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()
    return shape

def textbox(slide, l, t, w, h, text, size, bold=False, color=None,
            align=PP_ALIGN.LEFT, wrap=True):
    txb = slide.shapes.add_textbox(l, t, w, h)
    tf  = txb.text_frame
    tf.word_wrap = wrap
    p   = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.color.rgb = color or C_DARK
    return txb

def shape_label(slide, l, t, w, h, lines, sizes, bolds, colors,
                align=PP_ALIGN.CENTER):
    txb = slide.shapes.add_textbox(l, t, w, h)
    tf  = txb.text_frame
    tf.word_wrap = True
    for i, (text, size, bold, color) in enumerate(zip(lines, sizes, bolds, colors)):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_before = Pt(2)
        run = p.add_run()
        run.text = text
        run.font.size  = Pt(size)
        run.font.bold  = bold
        run.font.color.rgb = color

def arrow_right(slide, l, t, length, color=C_DARK):
    sp = slide.shapes.add_connector(1, l, t, l + length, t)
    sp.line.color.rgb = color
    sp.line.width = Pt(2)
    ln = sp._element.spPr.find(qn('a:ln'))
    if ln is None:
        ln = etree.SubElement(sp._element.spPr, qn('a:ln'))
    etree.SubElement(ln, qn('a:tailEnd')).set('type', 'none')
    head = etree.SubElement(ln, qn('a:headEnd'))
    head.set('type', 'arrow')
    head.set('w', 'med')
    head.set('len', 'med')

def slide_header(sl, title, color=C_DARK):
    rect(sl, 0, 0, W, Inches(1.25), color)
    textbox(sl, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
            title, 26, bold=True, color=C_WHITE)

def footer_note(sl, text):
    textbox(sl, Inches(0.5), Inches(7.1), Inches(12.3), Inches(0.28),
            text, 10, color=RGBColor(0x78, 0x90, 0x9C))


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 1 — Title
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
rect(sl, 0, 0, Inches(5.2), H, C_DARK)
rect(sl, Inches(5.2), 0, Inches(0.12), H, C_ACCENT)
rect(sl, Inches(5.32), 0, W - Inches(5.32), H, C_LIGHT_BG)

for i, (_, lc) in enumerate(PHASE_COLORS):
    dot = sl.shapes.add_shape(9, Inches(0.55 + i * 0.55), Inches(6.4),
                               Inches(0.35), Inches(0.35))
    dot.fill.solid(); dot.fill.fore_color.rgb = lc; dot.line.fill.background()

textbox(sl, Inches(0.45), Inches(1.2), Inches(4.5), Inches(0.5),
        "BMad Methodology", 14, color=C_P1_LIGHT)
textbox(sl, Inches(0.45), Inches(1.7), Inches(4.5), Inches(1.8),
        "Execution Report", 36, bold=True, color=C_WHITE)
textbox(sl, Inches(0.45), Inches(3.55), Inches(4.5), Inches(0.5),
        "FieldTime — Field Time & Attendance", 13,
        color=RGBColor(0xB0, 0xBE, 0xC5))
textbox(sl, Inches(0.45), Inches(4.1), Inches(4.5), Inches(0.4),
        "For Executive Leadership", 11, color=RGBColor(0x78, 0x90, 0x9C))

textbox(sl, Inches(5.7), Inches(1.4), Inches(7.2), Inches(0.45),
        "At a Glance", 13, bold=True, color=C_ACCENT)
bullets = [
    ("Prepared by",  "Paige — BMad Technical Writer"),
    ("Date",         "2026-05-19"),
    ("Project",      "field-time-and-attendance (FieldTime)"),
    ("Methodology",  "BMad Method — 4-Phase AI-Assisted Delivery"),
    ("Team size",    "3 developers · 3 sprints · 173 story points"),
    ("Status",       "Sprint 0 in progress — Sprint 1 queued"),
]
ty = Inches(2.0)
for label, value in bullets:
    textbox(sl, Inches(5.7), ty, Inches(2.5), Inches(0.35), label, 10,
            bold=True, color=RGBColor(0x45, 0x56, 0x6B))
    textbox(sl, Inches(8.3), ty, Inches(4.7), Inches(0.35), value, 10)
    ty += Inches(0.52)
textbox(sl, Inches(5.7), Inches(6.9), Inches(7.2), Inches(0.35),
        "For full detail see: docs/Executive_Summary_BMad_Methodology_FieldTime.md",
        9, color=RGBColor(0x90, 0xA4, 0xAE))


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 2 — Agenda  (updated for 10 sections)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
rect(sl, 0, 0, W, Inches(1.25), C_DARK)
textbox(sl, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
        "Agenda", 28, bold=True, color=C_WHITE)

items = [
    ("1",  "What Is the BMad Method?",                  C_P1_DARK),
    ("2",  "The Business Problem",                       C_P1_DARK),
    ("3",  "BMad Phases Overview",                       C_P2_DARK),
    ("4",  "Phase Details — Research to Implementation", C_P2_DARK),
    ("5",  "Methodology Value Delivered",                C_P3_DARK),
    ("6",  "Lessons Learned",                            C_P3_DARK),
    ("7",  "Custom Workflow Integrations",               C_P4_DARK),
    ("8",  "BMad Applicability — When to Use",           C_P4_DARK),
    ("9",  "Risk Profile",                               C_P1_DARK),
    ("10", "Timeline & What Comes Next",                 C_P2_DARK),
]

col_w  = Inches(5.8)
row_h  = Inches(0.56)
left_x = [Inches(0.55), Inches(6.85)]
top_y  = Inches(1.45)

for i, (num, text, col) in enumerate(items):
    col_idx = i % 2
    row_idx = i // 2
    lx = left_x[col_idx]
    ty = top_y + row_idx * row_h

    badge = sl.shapes.add_shape(9, lx, ty + Inches(0.05),
                                Inches(0.38), Inches(0.38))
    badge.fill.solid(); badge.fill.fore_color.rgb = col
    badge.line.fill.background()
    shape_label(sl, lx, ty + Inches(0.05), Inches(0.38), Inches(0.38),
                [num], [11], [True], [C_WHITE])
    textbox(sl, lx + Inches(0.48), ty + Inches(0.08),
            col_w - Inches(0.56), Inches(0.38), text, 12)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 3 — What Is BMad?
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "1. What Is the BMad Method?")

textbox(sl, Inches(0.5), Inches(1.45), Inches(12.3), Inches(0.55),
        "A structured, AI-assisted product development framework that guides teams from raw idea to production-ready code.",
        14, color=C_DARK)
textbox(sl, Inches(0.5), Inches(2.0), Inches(12.3), Inches(0.45),
        "Each phase produces verified artifacts that become the input to the next phase — creating an auditable trail "
        "from business problem to deployed feature.", 12, color=RGBColor(0x45, 0x56, 0x6B))

phase_labels = [
    ("Phase 1", "Research",          "Validate technology\nchoices with evidence"),
    ("Phase 2", "Planning\n& Design","PRD · Architecture\nUX Design"),
    ("Phase 3", "Specification",     "Epics · Stories\nReadiness check"),
    ("Phase 4", "Implementation",    "Sprint-based delivery\nwith quality gates"),
]
box_w, box_h, gap, start, top = Inches(2.8), Inches(2.7), Inches(0.35), Inches(0.55), Inches(2.7)
for i, (p, title, desc) in enumerate(phase_labels):
    dark, light = PHASE_COLORS[i]
    lx = start + i * (box_w + gap)
    rounded_rect(sl, lx, top, box_w, box_h, light, dark)
    shape_label(sl, lx, top + Inches(0.15), box_w, Inches(0.35), [p], [10], [True], [dark])
    shape_label(sl, lx, top + Inches(0.48), box_w, Inches(0.6), [title], [17], [True], [dark])
    shape_label(sl, lx, top + Inches(1.1), box_w, Inches(1.1), [desc], [11], [False], [C_DARK])
    if i < 3:
        arrow_right(sl, lx + box_w + Inches(0.04), top + box_h / 2,
                    gap - Inches(0.08), C_DARK)

footer_note(sl, "Key principle: every checkpoint requires human review and approval before the next phase begins.")


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 4 — Business Problem
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "2. The Business Problem")

rect(sl, Inches(0.45), Inches(1.45), Inches(5.8), Inches(5.6), C_P3_LIGHT, C_P3_DARK)
textbox(sl, Inches(0.65), Inches(1.6), Inches(5.4), Inches(0.45),
        "Current State — Manual Spreadsheets", 13, bold=True, color=C_P3_DARK)
problems = [
    "Foremen spend 45+ minutes at day-end entering timecards into spreadsheets",
    "Transcription errors cascade into payroll mistakes and reconciliation overhead",
    "No audit trail — corrections are informal and untraceable",
    "Data reaches HR late, slowing payroll runs",
]
ty = Inches(2.2)
for p in problems:
    textbox(sl, Inches(0.75), ty, Inches(5.3), Inches(0.55), f"✗  {p}", 11); ty += Inches(0.6)

rect(sl, Inches(6.65), Inches(1.45), Inches(6.2), Inches(5.6), C_P2_LIGHT, C_P2_DARK)
textbox(sl, Inches(6.85), Inches(1.6), Inches(5.8), Inches(0.45),
        "FieldTime Solution — Mobile-First Digital Workflow", 13, bold=True, color=C_P2_DARK)
solutions = [
    "Real-time or end-of-day time entry via iPad/smartphone matrix UI",
    "Offline-capable: works without connectivity, auto-syncs on reconnect",
    "Complete audit trail with timestamps and correction history",
    "Multi-tenant: isolated workspaces for each construction company",
    "HR approval workflow with flagging and payroll export",
]
ty = Inches(2.2)
for s in solutions:
    textbox(sl, Inches(6.95), ty, Inches(5.7), Inches(0.55), f"✓  {s}", 11); ty += Inches(0.6)

rect(sl, Inches(0.45), Inches(7.05), Inches(12.4), Inches(0.3), RGBColor(0xE3,0xF2,0xFD))
textbox(sl, Inches(0.6), Inches(7.07), Inches(12), Inches(0.28),
        "Target segments: Existing SaaS customers (land-and-expand) · New construction companies seeking field-first tooling",
        10, color=C_P1_DARK)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 5 — BMad Phase Overview
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "3. BMad Phases — Applied to FieldTime")
textbox(sl, Inches(10.5), Inches(0.42), Inches(2.5), Inches(0.4),
        "Sprint 0 in Progress", 11, bold=True, color=C_P4_LIGHT, align=PP_ALIGN.RIGHT)

phase_data = [
    ("Phase 1", "Research",         ["Technical Research", "Report"],              "May 7, 2026",   "✅ Complete"),
    ("Phase 2", "Planning\n& Design",["PRD", "Architecture", "UX Design"],         "May 7–8, 2026", "✅ Complete"),
    ("Phase 3", "Specification",    ["8 Epics · 42 Stories", "173 pts", "APPROVED"],"May 12, 2026", "✅ Complete"),
    ("Phase 4", "Implementation",   ["Sprint 0: Infra", "Sprint 1: Core", "Sprint 2: Delivery"],"May 13+ →","🔄 In Progress"),
]
box_w, box_h, gap, start, top = Inches(2.75), Inches(4.6), Inches(0.37), Inches(0.5), Inches(1.5)

for i, (phase, title, artifacts, date, status) in enumerate(phase_data):
    dark, light = PHASE_COLORS[i]
    lx = start + i * (box_w + gap)
    rounded_rect(sl, lx, top, box_w, box_h, light, dark)
    rounded_rect(sl, lx, top, box_w, Inches(1.05), dark)
    shape_label(sl, lx + Inches(0.1), top + Inches(0.07), box_w - Inches(0.2), Inches(0.35),
                [phase], [10], [False], [C_WHITE])
    shape_label(sl, lx + Inches(0.1), top + Inches(0.42), box_w - Inches(0.2), Inches(0.5),
                [title], [16], [True], [C_WHITE])
    shape_label(sl, lx + Inches(0.1), top + Inches(1.12), box_w - Inches(0.2), Inches(0.3),
                [date], [9], [False], [RGBColor(0x78,0x90,0x9C)])
    for j, art in enumerate(artifacts):
        art_top = top + Inches(1.5) + j * Inches(0.72)
        rounded_rect(sl, lx + Inches(0.18), art_top, box_w - Inches(0.36), Inches(0.58), C_WHITE, dark)
        shape_label(sl, lx + Inches(0.18), art_top + Inches(0.08),
                    box_w - Inches(0.36), Inches(0.42), [art], [10], [False], [dark])
    shape_label(sl, lx + Inches(0.1), top + box_h - Inches(0.42),
                box_w - Inches(0.2), Inches(0.35), [status], [10], [True], [dark])
    if i < 3:
        arrow_right(sl, lx + box_w + Inches(0.04), top + box_h / 2, gap - Inches(0.08), C_DARK)

footer_note(sl, "Each checkpoint requires explicit team sign-off — no phase begins until the previous one is approved.")


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 6 — Phase 2 Detail
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "Phase 2 — Planning & Design  ·  Three Validated Documents", C_P2_DARK)

doc_data = [
    ("PRD",  "Product Requirements Document",
     ["45 Functional Requirements across 7 domains",
      "26 Non-Functional Requirements",
      "4 User Journeys with real personas",
      "Phased scope: MVP → Growth → Vision",
      "Explicit out-of-scope list to prevent scope creep"]),
    ("ARCH", "Architecture Decision Document",
     ["React Native 0.84+ with Obytes starter",
      "NestJS 11+ with TypeORM (backend)",
      "PostgreSQL schema-per-tenant isolation",
      "WatermelonDB for offline-first sync",
      "JWT + Refresh Token authentication",
      "Outbox pattern for zero data loss"]),
    ("UX",   "UX Design Specification",
     ["Safety Orange — primary action colour",
      "48pt minimum touch targets (gloved hands)",
      "WCAG AAA contrast for outdoor sunlight",
      "One-tap clock-in as the core interaction",
      "Silent offline sync — no error dialogs",
      "iPad 2-column landscape layout"]),
]
col_w, gap, top, start = Inches(3.9), Inches(0.26), Inches(1.5), Inches(0.55)
for i, (badge, title, points) in enumerate(doc_data):
    lx = start + i * (col_w + gap)
    rounded_rect(sl, lx, top, col_w, Inches(5.55), C_P2_LIGHT, C_P2_DARK)
    b = sl.shapes.add_shape(9, lx + Inches(0.18), top + Inches(0.18), Inches(0.6), Inches(0.6))
    b.fill.solid(); b.fill.fore_color.rgb = C_P2_DARK; b.line.fill.background()
    shape_label(sl, lx + Inches(0.18), top + Inches(0.18), Inches(0.6), Inches(0.6),
                [badge], [10], [True], [C_WHITE])
    textbox(sl, lx + Inches(0.88), top + Inches(0.22), col_w - Inches(1.0), Inches(0.55),
            title, 12, bold=True, color=C_P2_DARK)
    ty = top + Inches(1.0)
    for pt in points:
        textbox(sl, lx + Inches(0.22), ty, col_w - Inches(0.38), Inches(0.52),
                f"•  {pt}", 10); ty += Inches(0.55)

footer_note(sl, "All three documents were produced and validated sequentially — each became the verified input for the next.")


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 7 — Phase 3 Specification
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "Phase 3 — Specification  ·  8 Epics, 42 Stories, 173 Points", C_P3_DARK)

epic_rows = [
    ("Epic 0", "Project Setup & Infrastructure",     "4",  "21", (C_P1_DARK, C_P1_LIGHT)),
    ("Epic 1", "User Auth & Access Control",          "6",  "22", (C_P2_DARK, C_P2_LIGHT)),
    ("Epic 2", "Multi-Tenant Data Isolation",         "4",  "24", (C_P2_DARK, C_P2_LIGHT)),
    ("Epic 3", "Admin Job & Crew Configuration",      "6",  "21", (C_GOLD_DARK, C_GOLD_LIGHT)),
    ("Epic 4", "Foreman Time Entry  ⭐ Core Value",   "6",  "25", (C_RED_DARK,  C_RED_LIGHT)),
    ("Epic 5", "Offline-First Sync",                  "5",  "29", (C_P4_DARK, C_P4_LIGHT)),
    ("Epic 6", "Timecard Corrections & Audit Trail",  "5",  "12", (C_P4_DARK, C_P4_LIGHT)),
    ("Epic 7", "HR Review & Approval",                "6",  "19", (C_P4_DARK, C_P4_LIGHT)),
]
hdr_top = Inches(1.45)
row_h   = Inches(0.55)
lx      = Inches(0.5)
col_ws  = [Inches(0.72), Inches(3.85), Inches(0.72), Inches(0.72)]

for ci, (label, cw) in enumerate(zip(["Epic","Capability","Stories","Points"], col_ws)):
    cx = lx + sum(col_ws[:ci])
    rect(sl, cx, hdr_top, cw, Inches(0.38), C_DARK)
    shape_label(sl, cx, hdr_top, cw, Inches(0.38), [label], [10], [True], [C_WHITE])

for ri, (eid, cap, stories, pts, cols) in enumerate(epic_rows):
    dark, light = cols
    ty  = hdr_top + Inches(0.38) + ri * row_h
    bg  = light if ri % 2 == 0 else C_WHITE
    rect(sl, lx, ty, sum(col_ws), row_h, bg)
    for ci, (val, cw) in enumerate(zip([eid, cap, stories, pts], col_ws)):
        cx = lx + sum(col_ws[:ci])
        textbox(sl, cx + Inches(0.06), ty + Inches(0.1),
                cw - Inches(0.08), row_h - Inches(0.1), val,
                10, bold=(ci==0), color=dark if ci==0 else C_DARK)

by = hdr_top + Inches(0.38) + len(epic_rows) * row_h + Inches(0.18)
lbx = lx
for badge_text, bc in [("45/45 FRs  100%", C_P2_DARK),
                        ("26/26 NFRs  100%", C_P3_DARK),
                        ("27/27 UX Reqs  100%", C_P4_DARK)]:
    rounded_rect(sl, lbx, by, Inches(1.92), Inches(0.32), bc)
    shape_label(sl, lbx, by, Inches(1.92), Inches(0.32), [badge_text], [9], [True], [C_WHITE])
    lbx += Inches(2.0)

dep_data = [
    ("E0","Setup",      (C_P1_DARK,C_P1_LIGHT), Inches(9.5),  Inches(1.5)),
    ("E1","Auth",       (C_P2_DARK,C_P2_LIGHT), Inches(8.4),  Inches(2.55)),
    ("E2","Tenancy",    (C_P2_DARK,C_P2_LIGHT), Inches(10.6), Inches(2.55)),
    ("E3","Admin",      (C_GOLD_DARK,C_GOLD_LIGHT), Inches(8.4), Inches(3.6)),
    ("E4","TimeEntry",  (C_RED_DARK,C_RED_LIGHT),  Inches(10.6),Inches(3.6)),
    ("E5","Offline",    (C_P4_DARK,C_P4_LIGHT), Inches(8.1),  Inches(4.65)),
    ("E6","Corrections",(C_P4_DARK,C_P4_LIGHT), Inches(9.8),  Inches(4.65)),
    ("E7","HR",         (C_P4_DARK,C_P4_LIGHT), Inches(11.5), Inches(4.65)),
]
nb_w, nb_h = Inches(1.35), Inches(0.72)
for eid, label, cols, ex, ey in dep_data:
    dark, light = cols
    rounded_rect(sl, ex, ey, nb_w, nb_h, light, dark)
    shape_label(sl, ex, ey + Inches(0.04), nb_w, Inches(0.3), [eid], [9], [True], [dark])
    shape_label(sl, ex, ey + Inches(0.32), nb_w, Inches(0.3), [label], [9], [False], [dark])
textbox(sl, Inches(8.1), Inches(5.55), Inches(5.0), Inches(0.35),
        "Epic dependency chain — each builds on those above it",
        9, color=RGBColor(0x78,0x90,0x9C), align=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 8 — Phase 4 Implementation
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "Phase 4 — Implementation  ·  Sprint Progress", C_P4_DARK)

sprint_data = [
    ("Sprint 0","Infrastructure","4 stories · 21 pts",
     ["0-1: React Native project","0-2: NestJS backend","0-3: Docker setup","0-4: CI/CD pipeline"],
     ["✅ Done","🔍 Review","Ready","Ready"], C_P1_DARK, C_P1_LIGHT),
    ("Sprint 1","Auth · Tenancy · Core Time Entry","22 stories · ~90 pts",
     ["Epic 1: Authentication","Epic 2: Multi-tenancy","Epic 3: Admin config","Epic 4: Time entry"],
     ["Queued","Queued","Queued","Queued"], C_P2_DARK, C_P2_LIGHT),
    ("Sprint 2","Offline · Corrections · HR Approval","16 stories · ~62 pts",
     ["Epic 5: Offline sync","Epic 6: Corrections","Epic 7: HR review","Export for payroll"],
     ["Backlog","Backlog","Backlog","Backlog"], C_P3_DARK, C_P3_LIGHT),
]
col_w, gap, top, start = Inches(3.9), Inches(0.26), Inches(1.5), Inches(0.55)
for i, (sprint, subtitle, meta, items, statuses, dark, light) in enumerate(sprint_data):
    lx = start + i * (col_w + gap)
    rounded_rect(sl, lx, top, col_w, Inches(5.55), light, dark)
    rounded_rect(sl, lx, top, col_w, Inches(0.95), dark)
    shape_label(sl, lx + Inches(0.15), top + Inches(0.08), col_w - Inches(0.3), Inches(0.38),
                [sprint], [16], [True], [C_WHITE])
    shape_label(sl, lx + Inches(0.15), top + Inches(0.48), col_w - Inches(0.3), Inches(0.3),
                [subtitle], [9], [False], [RGBColor(0xE0,0xE0,0xE0)])
    textbox(sl, lx + Inches(0.15), top + Inches(1.02), col_w - Inches(0.3), Inches(0.32),
            meta, 10, bold=True, color=dark)
    for j, (item, status) in enumerate(zip(items, statuses)):
        iy = top + Inches(1.45) + j * Inches(0.92)
        rounded_rect(sl, lx + Inches(0.15), iy, col_w - Inches(0.3), Inches(0.75), C_WHITE, dark)
        textbox(sl, lx + Inches(0.22), iy + Inches(0.08), col_w - Inches(0.88), Inches(0.32), item, 10)
        s_col = C_P2_DARK if "Done" in status else (C_P3_DARK if "Review" in status else RGBColor(0x90,0xA4,0xAE))
        rounded_rect(sl, lx + col_w - Inches(1.1), iy + Inches(0.18), Inches(0.88), Inches(0.32), s_col)
        shape_label(sl, lx + col_w - Inches(1.1), iy + Inches(0.18), Inches(0.88), Inches(0.32),
                    [status], [8], [True], [C_WHITE])

footer_note(sl, "Quality loop per story: implementation → automated code review → patch resolution → re-review → merge")


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 9 — Methodology Value
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "4. Methodology Value Delivered")

values = [
    ("Traceability",         C_P1_DARK, C_P1_LIGHT,
     "Every line of code traces back to a numbered requirement, a user journey, and a stated business problem. Fully auditable."),
    ("Decisions Early",      C_P2_DARK, C_P2_LIGHT,
     "All 7 architectural decisions were made before a single line of code was written — eliminating expensive mid-project rework."),
    ("Scope Discipline",     C_P3_DARK, C_P3_LIGHT,
     "The PRD defines a clear MVP boundary. Android, payroll integrations, and extended offline are formally deferred to Phase 2/3."),
    ("Parallel Readiness",   C_P4_DARK, C_P4_LIGHT,
     "All 42 stories with full acceptance criteria were ready before development started. No developer waits on 'what next?'"),
    ("Quality Gate per Story",(C_GOLD_DARK, C_GOLD_LIGHT)[0],(C_GOLD_DARK, C_GOLD_LIGHT)[1],
     "No story marked done until it passes multi-layer automated code review. Story 0-1 resolved 27 review comments before merge."),
]
col1_w, gap = Inches(6.3), Inches(0.18)
top = Inches(1.45)
for i, (title, dark, light, body) in enumerate(values):
    col = 0 if i < 3 else 1
    row = i if i < 3 else i - 3
    lx = Inches(0.5) + col * (col1_w + Inches(0.45))
    ty = top + row * (Inches(1.72) + gap)
    rounded_rect(sl, lx, ty, col1_w, Inches(1.65), light, dark)
    shape_label(sl, lx + Inches(0.18), ty + Inches(0.14), col1_w - Inches(0.36), Inches(0.35),
                [title], [12], [True], [dark])
    textbox(sl, lx + Inches(0.18), ty + Inches(0.52), col1_w - Inches(0.36), Inches(1.0), body, 10)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 10 — Lessons Learned  (NEW)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "5. Lessons Learned")
textbox(sl, Inches(0.5), Inches(1.35), Inches(12.3), Inches(0.32),
        "Six observations from running BMad end-to-end on FieldTime — recorded to guide future teams.",
        12, color=RGBColor(0x45, 0x56, 0x6B))

lessons = [
    (C_P1_DARK, C_P1_LIGHT,
     "Research before planning",
     "Technical unknowns resolved before the PRD was written. Planning didn't stall on architecture questions.",
     "Complete key technical research before opening the PRD."),
    (C_P2_DARK, C_P2_LIGHT,
     "Out-of-scope list is as valuable as scope",
     "The explicit out-of-scope list became the shield against mid-sprint feature requests.",
     "Treat out-of-scope with the same rigour as the feature list."),
    (C_P3_DARK, C_P3_LIGHT,
     "Session boundaries prevent drift",
     "Fresh AI sessions per phase prevent prior conversation noise corrupting new artifacts.",
     "Follow the Session Management Guide strictly, especially at Phase 2→3."),
    (C_P4_DARK, C_P4_LIGHT,
     "Enforce quality gates under pressure",
     "Story 0-1 resolved 27 review comments. The deferred-work log kept the gate honest.",
     "Log deferred items explicitly — never silently skip them."),
    (C_GOLD_DARK, C_GOLD_LIGHT,
     "Given/When/Then criteria eliminate ambiguity",
     "Structured acceptance criteria removed the 'how do I know when this is done?' question entirely.",
     "Invest in refining criteria during Phase 3 — ambiguity is expensive in Phase 4."),
    (C_P2_DARK, C_P2_LIGHT,
     "Diagrams replace alignment meetings",
     "The epic dependency diagram made sprint allocation obvious without reading 1,400 lines of the epics doc.",
     "Include a Mermaid diagram in any artifact with 5+ inter-related items."),
]

card_w, card_h = Inches(3.95), Inches(2.1)
gap_x, gap_y   = Inches(0.26), Inches(0.2)
start_x, start_y = Inches(0.5), Inches(1.8)

for i, (dark, light, title, body, rec) in enumerate(lessons):
    col = i % 3
    row = i // 3
    lx  = start_x + col * (card_w + gap_x)
    ty  = start_y + row * (card_h + gap_y)
    rounded_rect(sl, lx, ty, card_w, card_h, light, dark)
    # title band
    rounded_rect(sl, lx, ty, card_w, Inches(0.38), dark)
    shape_label(sl, lx + Inches(0.12), ty + Inches(0.05), card_w - Inches(0.24), Inches(0.3),
                [title], [10], [True], [C_WHITE])
    textbox(sl, lx + Inches(0.12), ty + Inches(0.44), card_w - Inches(0.24), Inches(0.72),
            body, 9, color=C_DARK)
    # recommendation pill
    rounded_rect(sl, lx + Inches(0.12), ty + card_h - Inches(0.52),
                 card_w - Inches(0.24), Inches(0.4), dark)
    textbox(sl, lx + Inches(0.18), ty + card_h - Inches(0.5),
            card_w - Inches(0.36), Inches(0.36),
            f"→  {rec}", 8, color=C_WHITE)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 11 — Custom Workflow: JIRA Sync  (NEW)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "6. Custom Workflow Integrations — JIRA Sync", C_P4_DARK)

textbox(sl, Inches(0.5), Inches(1.35), Inches(12.3), Inches(0.38),
        "sprint-status.yaml is the source of truth. JIRA is the management-facing mirror. Bidirectional sync keeps both in step.",
        12, color=RGBColor(0x45, 0x56, 0x6B))

# Left: sync flow diagram using shapes
nodes = [
    (Inches(0.6),  Inches(2.1), "sprint-status.yaml\n(42 stories)",          C_P1_DARK, C_P1_LIGHT),
    (Inches(4.7),  Inches(2.1), "bmad-jira-sync\nskill",                      C_P4_DARK, C_P4_LIGHT),
    (Inches(8.8),  Inches(2.1), "JIRA Board\n(management view)",              C_P2_DARK, C_P2_LIGHT),
]
n_w, n_h = Inches(3.5), Inches(1.0)
for lx, ty, label, dark, light in nodes:
    rounded_rect(sl, lx, ty, n_w, n_h, light, dark)
    shape_label(sl, lx, ty + Inches(0.22), n_w, Inches(0.55),
                [label], [11], [True], [dark])

# arrows
for ax in [Inches(4.1), Inches(8.2)]:
    arrow_right(sl, ax, Inches(2.6), Inches(0.55), C_P4_DARK)

# back arrow (pull)
for ax in [Inches(8.2), Inches(4.1)]:
    sp = sl.shapes.add_connector(1, ax + Inches(0.55), Inches(3.35), ax, Inches(3.35))
    sp.line.color.rgb = C_P2_DARK; sp.line.width = Pt(1.5)
    sp.line.dash_style = 4  # dashed

textbox(sl, Inches(4.5), Inches(2.55), Inches(4.0), Inches(0.28),
        "push (sync-to-jira)", 9, color=C_P4_DARK, align=PP_ALIGN.CENTER)
textbox(sl, Inches(4.5), Inches(3.3), Inches(4.0), Inches(0.28),
        "pull (sync-from-jira)", 9, color=C_P2_DARK, align=PP_ALIGN.CENTER)

# Sync modes table
rect(sl, Inches(0.5), Inches(3.85), Inches(12.3), Inches(0.38), C_DARK)
for ci, hdr in enumerate(["Command", "Direction", "When to use"]):
    textbox(sl, Inches(0.62) + ci * Inches(4.1), Inches(3.88),
            Inches(3.9), Inches(0.3), hdr, 10, bold=True, color=C_WHITE)

rows = [
    ("/jira-sync",                   "Local  →  JIRA",      "After updating sprint-status.yaml locally"),
    ("/jira-sync --sync-from-jira",  "JIRA  →  Local",      "After a PM updates tickets in JIRA"),
    ("/jira-sync --sync",            "Bidirectional",        "Recommended for end-of-day reconciliation"),
]
for ri, (cmd, direction, when) in enumerate(rows):
    ty  = Inches(4.23) + ri * Inches(0.62)
    bg  = C_P4_LIGHT if ri % 2 == 0 else C_WHITE
    rect(sl, Inches(0.5), ty, Inches(12.3), Inches(0.58), bg)
    for ci, val in enumerate([cmd, direction, when]):
        col = C_P4_DARK if ci == 0 else C_DARK
        textbox(sl, Inches(0.62) + ci * Inches(4.1), ty + Inches(0.12),
                Inches(3.9), Inches(0.34), val, 10, bold=(ci==0), color=col)

footer_note(sl, "Developers work in code. Managers work in JIRA. Sync bridges them without duplication or manual double-entry.")


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 12 — Custom Workflow: Auto-Sync + PR Review  (NEW)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "6. Custom Workflow Integrations — Auto-Sync & PR Review", C_P4_DARK)

# Left: Auto-sync on status change
textbox(sl, Inches(0.5), Inches(1.38), Inches(6.0), Inches(0.38),
        "Auto-Sync on Story Status Change", 13, bold=True, color=C_P2_DARK)
textbox(sl, Inches(0.5), Inches(1.78), Inches(6.2), Inches(0.35),
        "When a developer starts a story, no manual JIRA update is needed.", 10,
        color=RGBColor(0x45, 0x56, 0x6B))

flow_steps = [
    ("Developer runs bmad-dev-story",       C_P2_DARK, C_P2_LIGHT),
    ("Git branch created automatically",    C_P2_DARK, C_P2_LIGHT),
    ("sprint-status.yaml → in-progress",    C_P1_DARK, C_P1_LIGHT),
    ("Next /jira-sync updates JIRA ticket", C_P4_DARK, C_P4_LIGHT),
    ("Story complete → status: done/review",C_P2_DARK, C_P2_LIGHT),
    ("JIRA ticket moves to matching column",C_P4_DARK, C_P4_LIGHT),
]
box_w2, box_h2 = Inches(5.7), Inches(0.52)
lx2, ty2 = Inches(0.5), Inches(2.2)
for i, (label, dark, light) in enumerate(flow_steps):
    rounded_rect(sl, lx2, ty2, box_w2, box_h2, light, dark)
    textbox(sl, lx2 + Inches(0.15), ty2 + Inches(0.1), box_w2 - Inches(0.3), Inches(0.32),
            label, 10, color=dark)
    if i < len(flow_steps) - 1:
        textbox(sl, lx2 + box_w2 / 2 - Inches(0.2), ty2 + box_h2,
                Inches(0.4), Inches(0.18), "↓", 12, color=dark, align=PP_ALIGN.CENTER)
    ty2 += box_h2 + Inches(0.2)

# Divider
rect(sl, Inches(6.65), Inches(1.35), Inches(0.04), Inches(5.8), RGBColor(0xD0,0xD0,0xD0))

# Right: PR Review Comments
textbox(sl, Inches(6.9), Inches(1.38), Inches(6.0), Inches(0.38),
        "PR Review Comments — Automatic Code Review Sync", 13, bold=True, color=C_P3_DARK)
textbox(sl, Inches(6.9), Inches(1.78), Inches(6.0), Inches(0.35),
        "After every bmad-code-review, findings are posted directly to the GitHub PR.", 10,
        color=RGBColor(0x45, 0x56, 0x6B))

categories = [
    ("Patch",    "Must fix before merge",           "Inline PR comment + PR blocked", C_P3_DARK, C_P3_LIGHT),
    ("Decision", "Needs team input",                "Inline PR comment + PR blocked", C_P3_DARK, C_P3_LIGHT),
    ("Defer",    "Pre-existing, not caused by this", "Logged to deferred-work.md",    C_GOLD_DARK, C_GOLD_LIGHT),
    ("Dismiss",  "Noise — not a real issue",         "Not posted to PR",              RGBColor(0x78,0x90,0x9C), RGBColor(0xEE,0xEE,0xEE)),
]
ty3 = Inches(2.2)
for cat, meaning, action, dark, light in categories:
    rounded_rect(sl, Inches(6.9), ty3, Inches(6.0), Inches(0.68), light, dark)
    rounded_rect(sl, Inches(6.9), ty3, Inches(1.2), Inches(0.68), dark)
    shape_label(sl, Inches(6.9), ty3 + Inches(0.18), Inches(1.2), Inches(0.32),
                [cat], [11], [True], [C_WHITE])
    textbox(sl, Inches(8.18), ty3 + Inches(0.05), Inches(4.55), Inches(0.28),
            meaning, 10, bold=True, color=dark)
    textbox(sl, Inches(8.18), ty3 + Inches(0.32), Inches(4.55), Inches(0.28),
            action, 9, color=C_DARK)
    ty3 += Inches(0.82)

# Result
textbox(sl, Inches(6.9), Inches(5.6), Inches(6.0), Inches(0.35),
        "All patches resolved  →  PR Approved", 11, bold=True, color=C_P2_DARK)
textbox(sl, Inches(6.9), Inches(5.95), Inches(6.0), Inches(0.35),
        "Patches outstanding  →  Changes Requested", 11, bold=True, color=C_P3_DARK)
textbox(sl, Inches(6.9), Inches(6.4), Inches(6.0), Inches(0.45),
        "Story 0-1: 18 inline comments (review 1) + 9 comments (re-review) — all visible in the PR timeline.",
        10, color=RGBColor(0x55, 0x66, 0x77))


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 13 — BMad Applicability  (NEW)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "7. BMad Applicability — Pros, Cons, and When to Use")

# Pros (left)
textbox(sl, Inches(0.5), Inches(1.38), Inches(5.8), Inches(0.38),
        "Strengths", 13, bold=True, color=C_P2_DARK)
pros = [
    "Decisions made early, when they are cheap — not mid-sprint",
    "Full traceability: code ← story ← requirement ← user journey ← business problem",
    "AI-accelerated artifacts: planning weeks compressed into days",
    "Consistent quality bar — structural, not dependent on individual vigilance",
    "Management visibility via checkpoints, without reading code",
]
ty = Inches(1.82)
for p in pros:
    rounded_rect(sl, Inches(0.5), ty, Inches(5.8), Inches(0.52), C_P2_LIGHT, C_P2_DARK)
    textbox(sl, Inches(0.65), ty + Inches(0.1), Inches(5.5), Inches(0.32),
            f"✓  {p}", 10, color=C_P2_DARK)
    ty += Inches(0.6)

# Cons (middle)
textbox(sl, Inches(6.6), Inches(1.38), Inches(3.5), Inches(0.38),
        "Limitations", 13, bold=True, color=C_P3_DARK)
cons = [
    "No production code until Phase 4 — feels slow under pressure",
    "Requires fast scope decision authority from product owner",
    "Session discipline is non-negotiable — drift corrupts artifacts",
    "Overkill for small or well-understood work",
]
ty = Inches(1.82)
for c in cons:
    rounded_rect(sl, Inches(6.6), ty, Inches(3.5), Inches(0.62), C_P3_LIGHT, C_P3_DARK)
    textbox(sl, Inches(6.75), ty + Inches(0.1), Inches(3.2), Inches(0.42),
            f"✗  {c}", 9, color=C_P3_DARK)
    ty += Inches(0.72)

# Fit table (right)
textbox(sl, Inches(10.35), Inches(1.38), Inches(2.65), Inches(0.38),
        "Fit", 13, bold=True, color=C_DARK)
fit_rows = [
    ("Greenfield product",         "✅"),
    ("Multi-stakeholder w/ audit", "✅"),
    ("Mixed-seniority team",       "✅"),
    ("Scope-critical project",     "✅"),
    ("Mature stable backlog",      "⚠️"),
    ("Prototype / spike",          "❌"),
    ("Emergency hotfix",           "❌"),
    ("Solo weekend project",       "❌"),
]
ty = Inches(1.82)
for scenario, fit in fit_rows:
    fit_col = C_P2_DARK if "✅" in fit else (C_GOLD_DARK if "⚠" in fit else C_P3_DARK)
    fit_bg  = C_P2_LIGHT if "✅" in fit else (C_GOLD_LIGHT if "⚠" in fit else C_P3_LIGHT)
    rounded_rect(sl, Inches(10.35), ty, Inches(2.65), Inches(0.5), fit_bg, fit_col)
    textbox(sl, Inches(10.45), ty + Inches(0.08), Inches(2.0), Inches(0.32),
            scenario, 9, color=C_DARK)
    textbox(sl, Inches(12.55), ty + Inches(0.08), Inches(0.35), Inches(0.32),
            fit, 11, align=PP_ALIGN.CENTER)
    ty += Inches(0.58)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 14 — Risk Profile  (was 10, now 14 — section number updated to 8)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "8. Risk Profile")

risks = [
    ("Multi-tenant data leakage",
     "Schema-per-tenant at PostgreSQL level · NestJS TenantGuard on every API request · Integration tests before beta launch",
     C_P3_DARK, C_P3_LIGHT),
    ("Offline sync data loss",
     "Outbox pattern: every local change is durably queued · Idempotent sync with server-side deduplication",
     C_P1_DARK, C_P1_LIGHT),
    ("Scope creep",
     "PRD defines explicit MVP boundary · Weekly scope review · Growth features formally deferred to Phase 2/3",
     C_P2_DARK, C_P2_LIGHT),
    ("Small team overload",
     "Stories sized for single developer sessions · Sprint capacity managed across 3 sprints",
     C_P4_DARK, C_P4_LIGHT),
    ("Field UX failure",
     "WCAG AAA contrast for sunlight · 48pt touch targets for gloves · One-tap core interaction validated against Procore/WhatsApp patterns",
     C_GOLD_DARK, C_GOLD_LIGHT),
]
row_h, top = Inches(1.02), Inches(1.5)
for i, (risk, mitigation, dark, light) in enumerate(risks):
    ty = top + i * (row_h + Inches(0.12))
    rounded_rect(sl, Inches(0.5), ty, Inches(12.3), row_h, light, dark)
    rounded_rect(sl, Inches(0.5), ty, Inches(3.1), row_h, dark)
    shape_label(sl, Inches(0.6), ty + Inches(0.28), Inches(2.9), Inches(0.45),
                [risk], [11], [True], [C_WHITE])
    textbox(sl, Inches(3.75), ty + Inches(0.2), Inches(8.8), Inches(0.62), mitigation, 11)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 15 — Timeline & What Comes Next  (section numbers 9–10)
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
slide_header(sl, "9–10. Timeline & What Comes Next")

textbox(sl, Inches(0.5), Inches(1.4), Inches(6.0), Inches(0.4),
        "Project Timeline", 14, bold=True)
milestones = [
    ("2026-05-07", "Technical research complete · PRD approved",            C_P1_DARK),
    ("2026-05-08", "Architecture and UX Design approved",                    C_P2_DARK),
    ("2026-05-12", "Epics, stories, and readiness sign-off",                 C_P3_DARK),
    ("2026-05-13", "Sprint planning complete · Development begins",           C_P4_DARK),
    ("2026-05-19", "Sprint 0: Story 0-1 done · Story 0-2 in review",         C_P4_DARK),
    ("Target",     "MVP beta launch — 4 to 6 months from start",             C_P2_DARK),
]
ty = Inches(1.95)
for date, text, col in milestones:
    dot = sl.shapes.add_shape(9, Inches(0.55), ty + Inches(0.05), Inches(0.28), Inches(0.28))
    dot.fill.solid(); dot.fill.fore_color.rgb = col; dot.line.fill.background()
    if ty + Inches(0.95) < Inches(6.8):
        rect(sl, Inches(0.67), ty + Inches(0.33), Inches(0.04), Inches(0.62), RGBColor(0xD0,0xD0,0xD0))
    textbox(sl, Inches(0.97), ty, Inches(1.5), Inches(0.35), date, 9, bold=True, color=col)
    textbox(sl, Inches(0.97), ty + Inches(0.28), Inches(5.3), Inches(0.35), text, 10)
    ty += Inches(0.9)

rect(sl, Inches(6.65), Inches(1.35), Inches(0.04), Inches(5.8), RGBColor(0xD0,0xD0,0xD0))
textbox(sl, Inches(6.95), Inches(1.4), Inches(6.0), Inches(0.4),
        "What Comes Next", 14, bold=True)
next_steps = [
    ("1", "Complete Sprint 0",
     "Stories 0-3 (Docker) and 0-4 (CI/CD) — unblocking Sprint 1 kick-off",
     C_P1_DARK, C_P1_LIGHT),
    ("2", "Begin Sprint 1",
     "22 stories: Authentication, Multi-tenancy, Admin configuration, Core time entry",
     C_P2_DARK, C_P2_LIGHT),
    ("3", "Beta Launch Preparation",
     "One existing SaaS customer confirmed as beta partner. Onboarding begins after Sprint 2.",
     C_P3_DARK, C_P3_LIGHT),
]
ty = Inches(1.95)
for num, title, body, dark, light in next_steps:
    rounded_rect(sl, Inches(6.95), ty, Inches(5.9), Inches(1.52), light, dark)
    badge = sl.shapes.add_shape(9, Inches(7.1), ty + Inches(0.18), Inches(0.5), Inches(0.5))
    badge.fill.solid(); badge.fill.fore_color.rgb = dark; badge.line.fill.background()
    shape_label(sl, Inches(7.1), ty + Inches(0.18), Inches(0.5), Inches(0.5),
                [num], [14], [True], [C_WHITE])
    textbox(sl, Inches(7.72), ty + Inches(0.18), Inches(4.9), Inches(0.38),
            title, 13, bold=True, color=dark)
    textbox(sl, Inches(7.1), ty + Inches(0.7), Inches(5.55), Inches(0.65), body, 10)
    ty += Inches(1.65)


# ═══════════════════════════════════════════════════════════════════════════
# SLIDE 16 — Closing
# ═══════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
rect(sl, 0, 0, W, H, C_DARK)
rect(sl, 0, Inches(3.2), W, Inches(0.08), C_ACCENT)

textbox(sl, Inches(1.5), Inches(1.0), Inches(10.3), Inches(0.55),
        "FieldTime · BMad Execution Summary", 14, color=RGBColor(0x90,0xA4,0xAE),
        align=PP_ALIGN.CENTER)
textbox(sl, Inches(1.5), Inches(1.6), Inches(10.3), Inches(1.3),
        "The project is on track.", 40, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
textbox(sl, Inches(1.5), Inches(2.7), Inches(10.3), Inches(0.45),
        "All planning artifacts complete · 42 stories ready · Development underway",
        14, color=RGBColor(0xB0, 0xBE, 0xC5), align=PP_ALIGN.CENTER)

textbox(sl, Inches(1.5), Inches(3.55), Inches(10.3), Inches(0.42),
        "For Further Reading", 13, bold=True, color=C_ACCENT, align=PP_ALIGN.CENTER)
textbox(sl, Inches(1.5), Inches(4.0), Inches(10.3), Inches(0.45),
        "docs/Executive_Summary_BMad_Methodology_FieldTime.md",
        13, color=RGBColor(0xE0,0xE0,0xE0), align=PP_ALIGN.CENTER)
textbox(sl, Inches(1.5), Inches(4.5), Inches(10.3), Inches(0.4),
        "Lessons learned · Custom integrations · Applicability guide · Full phase detail — all documented there.",
        11, color=RGBColor(0x78,0x90,0x9C), align=PP_ALIGN.CENTER)

for i, (_, lc) in enumerate(PHASE_COLORS):
    dot = sl.shapes.add_shape(9, Inches(5.2) + i * Inches(0.75), Inches(5.8),
                               Inches(0.45), Inches(0.45))
    dot.fill.solid(); dot.fill.fore_color.rgb = lc; dot.line.fill.background()

textbox(sl, Inches(1.5), Inches(6.45), Inches(10.3), Inches(0.35),
        "Prepared by Paige — BMad Technical Writer  ·  2026-05-19",
        10, color=RGBColor(0x55,0x66,0x77), align=PP_ALIGN.CENTER)


# ── Save ───────────────────────────────────────────────────────────────────
out = "/Users/nadeeshandevon/Samples/bmad-example/docs/BMad_FieldTime_Executive_Presentation.pptx"
prs.save(out)
print(f"Saved: {out}  ({len(prs.slides)} slides)")
