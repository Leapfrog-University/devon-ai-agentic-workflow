#!/usr/bin/env python3
"""
Generate executive PowerPoint for AI-Assisted Agentic Development with Claude Code.
9-slide infographic deck — concise, at-a-glance comprehension for top management.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

# Color palette
NAVY   = RGBColor(30,  58,  95)
BLUE   = RGBColor(0,  120, 212)
GREEN  = RGBColor(39, 174,  96)
RED    = RGBColor(231,  76,  60)
AMBER  = RGBColor(243, 156,  18)
PURPLE = RGBColor(142,  68, 173)
TEAL   = RGBColor(0,  172, 193)
LIGHT_GRAY = RGBColor(245, 246, 250)
DARK_GRAY  = RGBColor(44,   62,  80)
MID_GRAY   = RGBColor(85,   85,  85)
WHITE      = RGBColor(255, 255, 255)

RED_LIGHT    = RGBColor(253, 235, 232)
GREEN_LIGHT  = RGBColor(232, 245, 233)
BLUE_LIGHT   = RGBColor(225, 242, 255)
PURPLE_LIGHT = RGBColor(243, 229, 245)
AMBER_LIGHT  = RGBColor(255, 248, 225)
TEAL_LIGHT   = RGBColor(224, 247, 250)
NAVY_LIGHT   = RGBColor(225, 230, 245)


def _rect(slide, l, t, w, h, fill, border=None, bw=0):
    shape = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = border or fill
    shape.line.width = Pt(bw)
    return shape


def _text(slide, l, t, w, h, content, size=11, color=DARK_GRAY, bold=False, align=PP_ALIGN.LEFT):
    shape = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = content
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = align
    return shape


def _lines(slide, l, t, w, h, lines, size=10, color=DARK_GRAY, bold=False, sp=3):
    shape = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color
        p.space_before = Pt(sp)
    return shape


def _header(slide, title, subtitle=None):
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    _rect(slide, 0, 0, 10, 0.55, NAVY)
    _text(slide, 0.25, 0.08, 9.5, 0.42, title, 22, WHITE, True)
    if subtitle:
        _text(slide, 0.25, 0.57, 9.5, 0.28, subtitle, 10, MID_GRAY)


def _kpi(slide, l, t, w, value, label, color):
    _rect(slide, l, t, w, 0.22, color)
    _rect(slide, l, t + 0.22, w, 0.78, WHITE, color, 2)
    _text(slide, l + 0.05, t + 0.22, w - 0.1, 0.48, value, 17, color, True, PP_ALIGN.CENTER)
    _text(slide, l + 0.05, t + 0.70, w - 0.1, 0.25, label, 9, MID_GRAY, align=PP_ALIGN.CENTER)


# ========== SLIDE 1: TITLE ==========
def slide_title(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background; bg.fill.solid(); bg.fill.fore_color.rgb = NAVY
    _rect(slide, 0, 0, 10, 0.28, BLUE)
    _text(slide, 0.6, 1.4, 8.8, 1.8,
          "AI-Powered Development\nwith Claude Code",
          42, WHITE, True, PP_ALIGN.CENTER)
    _text(slide, 0.6, 3.35, 8.8, 0.55,
          "Context + Spec Driven Agentic Development",
          20, RGBColor(180, 210, 255), align=PP_ALIGN.CENTER)
    _rect(slide, 1.5, 4.1, 7, 0.5, BLUE)
    _text(slide, 1.5, 4.16, 7, 0.38,
          "Faster  ·  Safer  ·  Smarter  ·  Auditable",
          14, WHITE, True, PP_ALIGN.CENTER)
    _text(slide, 0.5, 6.85, 9, 0.3,
          "AI Solution Architecture  ·  May 2026",
          11, RGBColor(140, 165, 200), align=PP_ALIGN.RIGHT)


# ========== SLIDE 2: EXECUTIVE SUMMARY ==========
def slide_exec_summary(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "Executive Summary: The Business Case")

    _rect(slide, 0.3, 0.92, 4.35, 4.05, RED_LIGHT, RED, 2)
    _rect(slide, 0.3, 0.92, 4.35, 0.38, RED)
    _text(slide, 0.4, 0.95, 4.15, 0.3, "TODAY'S CHALLENGES", 11, WHITE, True, PP_ALIGN.CENTER)
    _lines(slide, 0.45, 1.37, 4.15, 3.45, [
        "•  Planning bottlenecks slow every sprint",
        "•  Inconsistent code quality across engineers",
        "•  Architecture decisions scattered in emails",
        "•  3-6 months to onboard new team members",
        "•  AI tools (Copilot, ChatGPT) ignore project context",
        '•  "Vibe coding" produces unpredictable results',
    ], 10, RGBColor(120, 20, 20), sp=3)

    _text(slide, 4.70, 2.55, 0.6, 0.5, "→", 26, NAVY, True, PP_ALIGN.CENTER)

    _rect(slide, 5.35, 0.92, 4.35, 4.05, GREEN_LIGHT, GREEN, 2)
    _rect(slide, 5.35, 0.92, 4.35, 0.38, GREEN)
    _text(slide, 5.45, 0.95, 4.15, 0.3, "CLAUDE CODE SOLUTION", 11, WHITE, True, PP_ALIGN.CENTER)
    _lines(slide, 5.50, 1.37, 4.15, 3.45, [
        "✓  Context Layer: architecture + patterns loaded once",
        "✓  Spec Layer: requirements + criteria per task",
        "✓  AI knows HOW to build AND WHAT to build",
        "✓  Automated quality gates verify all criteria",
        "✓  Full audit trail: spec → plan → code → review",
        "✓  Junior engineers deliver senior-quality work",
    ], 10, RGBColor(20, 80, 30), sp=3)

    kpis = [
        ("30-40%\nFaster",   "Velocity",      BLUE),
        ("85%+\nCoverage",   "Quality Gates", GREEN),
        ("2-3 wks\nOnboard", "Team Scale",    AMBER),
        ("4-6 wks\nPayback", "ROI",           PURPLE),
        ("200+ hrs\nYear 1", "Savings/Eng",   TEAL),
    ]
    x = 0.3
    for val, lbl, clr in kpis:
        _kpi(slide, x, 5.1, 1.84, val, lbl, clr)
        x += 1.88


# ========== SLIDE 3: TOOL COMPARISON ==========
def slide_tool_comparison(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "Why Claude Code vs. Alternative AI Tools",
            "The shift: from code autocomplete to spec-driven development")

    tools = [
        {"name": "GitHub Copilot",      "tag": "Line-by-line Autocomplete",
         "hdr": RGBColor(183, 28, 28),  "fill": RED_LIGHT,
         "score": "Context-Aware: 3/10",
         "sections": [
             ("PROS", [("✓", "Fast autocomplete"), ("✓", "Great for boilerplate")]),
             ("CONS", [("✗", "No project context"), ("✗", "No architecture awareness"),
                       ("✗", "No acceptance criteria check"), ("✗", "No audit trail")]),
         ]},
        {"name": "Gemini CLI / ChatGPT", "tag": "One-Off Queries",
         "hdr": RGBColor(13, 71, 161),  "fill": BLUE_LIGHT,
         "score": "Context-Aware: 2/10",
         "sections": [
             ("PROS", [("✓", "Quick answers"), ("✓", "General programming help")]),
             ("CONS", [("✗", "No memory between sessions"), ("✗", "Inconsistent results"),
                       ("✗", "No scope enforcement"), ("✗", "Knowledge lost after chat")]),
         ]},
        {"name": "Claude Code",          "tag": "Spec-Driven Development",
         "hdr": RGBColor(27, 94, 32),   "fill": GREEN_LIGHT,
         "score": "Context-Aware: 10/10",
         "sections": [
             ("STRENGTHS", [
                 ("✓", "Full project context (arch + guidelines)"),
                 ("✓", "Spec contract: goal, criteria, scope, metrics"),
                 ("✓", "Automated quality gates enforced"),
                 ("✓", "Full audit trail in git"),
                 ("✓", "Bounded, reproducible, enterprise-safe"),
             ]),
         ]},
    ]

    cw, cl = 3.1, 0.25
    for tool in tools:
        _rect(slide, cl, 0.9, cw, 6.05, tool["fill"], tool["hdr"], 3)
        _rect(slide, cl, 0.9, cw, 0.45, tool["hdr"])
        _text(slide, cl + 0.1, 0.92, cw - 0.2, 0.22, tool["name"], 13, WHITE, True, PP_ALIGN.CENTER)
        _text(slide, cl + 0.1, 1.14, cw - 0.2, 0.18, tool["tag"], 9, RGBColor(210, 210, 210), align=PP_ALIGN.CENTER)
        _rect(slide, cl + 0.18, 1.42, cw - 0.36, 0.28, tool["hdr"])
        _text(slide, cl + 0.18, 1.46, cw - 0.36, 0.22, tool["score"], 10, WHITE, True, PP_ALIGN.CENTER)
        y = 1.78
        for section, items in tool["sections"]:
            lbl_color = GREEN if section == "STRENGTHS" else (RED if section == "CONS" else tool["hdr"])
            _text(slide, cl + 0.1, y, cw - 0.2, 0.22, section, 10, lbl_color, True)
            y += 0.26
            for sym, item in items:
                _text(slide, cl + 0.13, y, cw - 0.26, 0.28, f"{sym}  {item}", 9, DARK_GRAY)
                y += 0.3
            y += 0.05
        cl += cw + 0.2


# ========== SLIDE 4: TWO-LAYER ARCHITECTURE ==========
def slide_two_layer_arch(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "The Two-Layer Architecture: HOW + WHAT",
            "Neither layer alone is enough — both together = correct first time")

    _rect(slide, 0.25, 0.9, 4.4, 5.0, BLUE_LIGHT, BLUE, 3)
    _rect(slide, 0.25, 0.9, 4.4, 0.42, BLUE)
    _text(slide, 0.35, 0.92, 4.2, 0.2, "LAYER 1 — CONTEXT", 12, WHITE, True, PP_ALIGN.CENTER)
    _text(slide, 0.35, 1.12, 4.2, 0.18, 'The "HOW" Layer — Loaded Once Per Session', 9,
          RGBColor(200, 228, 255), align=PP_ALIGN.CENTER)
    _lines(slide, 0.4, 1.4, 4.2, 4.3, [
        "Files loaded at session start:",
        "  product.md — scope + user flows",
        "  architecture.md — service map + data model",
        "  coding_guidelines.md — patterns + conventions",
        "  decisions_log.md — why each pattern chosen",
        "",
        "Sets the DECISION BOUNDARY:",
        "  Every AI decision respects your architecture",
        "  Every plan follows your coding conventions",
        '  "Which DB?" "Which pattern?" → answered here',
        "",
        "Stable: written once, reused in every future task",
    ], 10, RGBColor(10, 55, 110), sp=2)

    _text(slide, 4.68, 3.2, 0.64, 0.4, "+", 30, NAVY, True, PP_ALIGN.CENTER)

    _rect(slide, 5.35, 0.9, 4.4, 5.0, PURPLE_LIGHT, PURPLE, 3)
    _rect(slide, 5.35, 0.9, 4.4, 0.42, PURPLE)
    _text(slide, 5.45, 0.92, 4.2, 0.2, "LAYER 2 — SPEC", 12, WHITE, True, PP_ALIGN.CENTER)
    _text(slide, 5.45, 1.12, 4.2, 0.18, 'The "WHAT + DONE" Layer — Per Task', 9,
          RGBColor(228, 200, 255), align=PP_ALIGN.CENTER)
    _lines(slide, 5.5, 1.4, 4.2, 4.3, [
        "Written once per task (task_NNN.md):",
        "  Goal — one sentence: what + why",
        "  Acceptance Criteria — measurable checkboxes",
        "  Scope — INCLUDED / EXCLUDED list",
        "  Constraints — performance + compatibility",
        "  Success Metrics — business outcomes",
        "",
        "Sets the ACCEPTANCE BOUNDARY:",
        "  AI plans toward spec’s acceptance criteria",
        '  "Is it done?" "What’s in scope?" → spec',
        "",
        "Per-task: written once, used in plan + review",
    ], 10, RGBColor(60, 10, 110), sp=2)

    _rect(slide, 0.25, 6.0, 9.5, 0.62, NAVY)
    _text(slide, 0.4, 6.1, 9.2, 0.42,
          "Context + Spec   →   AI knows HOW to build AND WHAT to build   →   Correct on first implementation",
          12, WHITE, True, PP_ALIGN.CENTER)


# ========== SLIDE 5: PROCESS FLOW ==========
def slide_process(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "Four-Phase Task-to-Deployment Workflow",
            "Spec drives every phase · Human approvals at plan and sign-off")

    phases = [
        {"title": "LOAD\nCONTEXT",  "time": "5 min",      "who": "Engineer",
         "color": GREEN,  "pts": ["product.md", "architecture.md", "guidelines.md", "decisions.md", "→ HOW layer ready"]},
        {"title": "WRITE\nSPEC",    "time": "5-30 min",   "who": "Team Lead",
         "color": AMBER,  "pts": ["Goal (1 sentence)", "Acceptance Criteria", "Scope (in/out)", "Constraints", "→ WHAT defined"]},
        {"title": "PLAN",           "time": "30-45 min",  "who": "AI + Human",
         "color": BLUE,   "pts": ["AI reads both layers", "Generates step plan", "Human APPROVES", "Decision logged", "→ Strategy set"]},
        {"title": "IMPLEMENT",      "time": "1-2 days",   "who": "AI + Engineer",
         "color": RED,    "pts": ["Follow context patterns", "Satisfy spec criteria", "Run tests each step", "Engineer reviews", "→ Code in git"]},
        {"title": "REVIEW\nGATES",  "time": "15-30 min",  "who": "Automated",
         "color": PURPLE, "pts": ["Spec criteria ✓", "Context standards ✓", "Coverage >80% ✓", "No breaking changes", "→ Pass / Fail"]},
        {"title": "DEPLOY",         "time": "",           "who": "PRODUCTION",
         "color": TEAL,   "pts": ["All gates pass", "Git commit made", "Deploy to prod", "\U0001f680"]},
    ]

    bw, bl, gap = 1.46, 0.2, 0.18

    for i, p in enumerate(phases):
        _rect(slide, bl, 0.88, bw, 5.55, WHITE, p["color"], 2)
        _rect(slide, bl, 0.88, bw, 0.55, p["color"])
        _text(slide, bl + 0.05, 0.9, bw - 0.1, 0.32, p["title"], 8, WHITE, True, PP_ALIGN.CENTER)
        if p["time"]:
            _text(slide, bl + 0.05, 1.44, bw - 0.1, 0.2, p["time"], 8, p["color"], True, PP_ALIGN.CENTER)
            _text(slide, bl + 0.05, 1.66, bw - 0.1, 0.2, p["who"], 8, MID_GRAY, align=PP_ALIGN.CENTER)
        else:
            _text(slide, bl + 0.05, 1.44, bw - 0.1, 0.28, p["who"], 10, p["color"], True, PP_ALIGN.CENTER)
        _lines(slide, bl + 0.08, 1.92, bw - 0.16, 4.3, ["• " + pt for pt in p["pts"]], 8.5, DARK_GRAY, sp=2)
        if i < len(phases) - 1:
            _text(slide, bl + bw + 0.04, 3.3, 0.10, 0.3, "→", 10, NAVY, True, PP_ALIGN.CENTER)
        bl += bw + gap

    _rect(slide, 0.2, 6.52, 9.6, 0.45, NAVY)
    _text(slide, 0.35, 6.6, 9.3, 0.3,
          "Spec is the contract at every stage  ·  Human approval at Plan & Sign-off  ·  All decisions in git",
          10, WHITE, True, PP_ALIGN.CENTER)


# ========== SLIDE 6: ENTERPRISE SAFEGUARDS ==========
def slide_safeguards(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "5 Enterprise-Grade Safeguards",
            "Built-in controls that make spec-driven AI safe for production")

    safeguards = [
        {"n": "1", "title": "Controlled\nExecution",     "hdr": RED,    "light": RED_LIGHT,
         "items": ["Work stays within spec scope", "No unplanned side effects",
                   "Graceful stop on failure", "Cost + time bounded"],
         "tag": "Prevents: Runaway Changes"},
        {"n": "2", "title": "Reproducible\nDecisions",   "hdr": AMBER,  "light": AMBER_LIGHT,
         "items": ["Same spec + context = same plan", "No guesswork or variation",
                   "Decisions traceable to inputs", "Easy to audit and replay"],
         "tag": "Prevents: Inconsistent Outcomes"},
        {"n": "3", "title": "Input\nValidation",         "hdr": PURPLE, "light": PURPLE_LIGHT,
         "items": ["Validate spec completeness", "Check scope boundaries",
                   "Verify constraints met", "Reject incomplete inputs"],
         "tag": "Prevents: Bad Inputs Propagating"},
        {"n": "4", "title": "Structured\nError Handling","hdr": TEAL,   "light": TEAL_LIGHT,
         "items": ["Clear pass / fail outcomes", "Fallback path documented",
                   "No silent failures", "Human notified on block"],
         "tag": "Prevents: Silent Failures"},
        {"n": "5", "title": "Full\nAudit Trail",         "hdr": NAVY,   "light": NAVY_LIGHT,
         "items": ["Spec → Plan → Code → Review", "Who approved what + when",
                   "Searchable in git history", "Replayable at any point"],
         "tag": "Enables: Compliance + Debug"},
    ]

    tw, tl, gap = 1.75, 0.22, 0.20

    for sg in safeguards:
        _rect(slide, tl, 0.88, tw, 5.6, sg["light"], sg["hdr"], 2)
        _rect(slide, tl, 0.88, tw, 1.0, sg["hdr"])
        _text(slide, tl + 0.08, 0.9, tw - 0.16, 0.38, sg["n"], 28, WHITE, True, PP_ALIGN.CENTER)
        _text(slide, tl + 0.06, 1.28, tw - 0.12, 0.55, sg["title"], 10, WHITE, True, PP_ALIGN.CENTER)
        y = 1.98
        for item in sg["items"]:
            _text(slide, tl + 0.1, y, tw - 0.2, 0.3, "• " + item, 9, DARK_GRAY)
            y += 0.32
        _text(slide, tl + 0.08, y + 0.1, tw - 0.16, 0.38, sg["tag"], 9, sg["hdr"], True)
        tl += tw + gap


# ========== SLIDE 7: IMPLEMENTATION ROADMAP ==========
def slide_roadmap(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "Implementation Roadmap: 3 Phases, 4-6 Week Payback",
            "No disruption — start with context files, then specs, then scale")

    phases = [
        {"label": "Phase 1: Foundation", "weeks": "Week 1-2", "color": BLUE,
         "tasks": ["Write product.md + architecture.md",
                   "Write coding_guidelines.md + decisions_log.md",
                   "Create CLAUDE.md (orchestration workflow)",
                   "Build spec template (5-field task file)",
                   "Run 30-min spec-writing workshop with team"]},
        {"label": "Phase 2: Pilot", "weeks": "Week 3-4", "color": PURPLE,
         "tasks": ["Pick 2-3 low-risk tasks with clear specs",
                   "Run full spec → plan → implement → review cycle",
                   "Gather team feedback on spec quality",
                   "Iterate spec template based on results",
                   "Validate: good spec = correct first time"]},
        {"label": "Phase 3: Scale", "weeks": "Month 2+", "color": GREEN,
         "tasks": ["Expand to all new features + bug fixes",
                   "Monitor spec quality (target: 80%+ with 5 fields)",
                   "AI iterations per task ↓ 30%",
                   "Task velocity ↑ 25%, coverage → 85%+",
                   "Compound ROI as spec + context library grows"]},
    ]

    pw, pl = 3.08, 0.28
    for p in phases:
        _rect(slide, pl, 0.88, pw, 4.65, LIGHT_GRAY, p["color"], 2)
        _rect(slide, pl, 0.88, pw, 0.52, p["color"])
        _text(slide, pl + 0.1, 0.9, pw - 0.2, 0.22, p["label"], 12, WHITE, True)
        _text(slide, pl + 0.1, 1.12, pw - 0.2, 0.22, p["weeks"], 10, RGBColor(210, 210, 210))
        _lines(slide, pl + 0.15, 1.5, pw - 0.3, 3.8, ["• " + t for t in p["tasks"]], 10, DARK_GRAY, sp=3)
        pl += pw + 0.09

    roi = [
        ("Week 1-2",  "Setup\n(40 hrs)",         BLUE),
        ("Week 3-4",  "Pilot\n(20 hrs)",          PURPLE),
        ("Month 2",   "Velocity ↑25%\n(50 hrs saved)", AMBER),
        ("Month 3",   "ROI Positive\n(Payback done)",       GREEN),
        ("Month 4-12","30-40% faster\n(200+ hrs/eng)",      GREEN),
    ]
    _rect(slide, 0.28, 5.65, 9.44, 0.2, LIGHT_GRAY)
    x = 0.28
    for lbl, val, clr in roi:
        _rect(slide, x, 5.58, 1.84, 0.28, clr)
        _text(slide, x + 0.05, 5.6, 1.74, 0.22, lbl, 8, WHITE, True, PP_ALIGN.CENTER)
        _text(slide, x + 0.05, 5.88, 1.74, 0.38, val, 8, DARK_GRAY, align=PP_ALIGN.CENTER)
        x += 1.86


# ========== SLIDE 8: BUSINESS CASE ==========
def slide_business_case(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "Why Companies Adopt Spec-Driven Development",
            "Before vs. After — the metrics that matter to leadership")

    _rect(slide, 0.28, 0.9, 4.38, 4.3, RED_LIGHT, RED, 2)
    _rect(slide, 0.28, 0.9, 4.38, 0.36, RED)
    _text(slide, 0.38, 0.92, 4.18, 0.28, "BEFORE", 12, WHITE, True, PP_ALIGN.CENTER)
    _lines(slide, 0.42, 1.33, 4.2, 3.65, [
        '✗  "What are we building?" → scattered in emails',
        '✗  "Is it done?" → subjective, 2-3 review rounds',
        '✗  "Why was this built?" → unknown, decays over time',
        "✗  Junior onboarding: 3-6 months per domain",
        "✗  Test coverage: 60-80% (varies by team)",
        "✗  Breaking changes slip to production regularly",
        "✗  Knowledge lost when engineers leave",
    ], 9.5, RGBColor(120, 20, 20), sp=3)

    _text(slide, 4.70, 2.6, 0.6, 0.5, "→", 26, NAVY, True, PP_ALIGN.CENTER)

    _rect(slide, 5.34, 0.9, 4.38, 4.3, GREEN_LIGHT, GREEN, 2)
    _rect(slide, 5.34, 0.9, 4.38, 0.36, GREEN)
    _text(slide, 5.44, 0.92, 4.18, 0.28, "AFTER  (Spec-Driven with Claude Code)", 12, WHITE, True, PP_ALIGN.CENTER)
    _lines(slide, 5.48, 1.33, 4.2, 3.65, [
        "✓  Written as spec, read by AI, verified in review",
        "✓  Acceptance criteria in spec; review automated",
        "✓  Spec in git; full trail of decisions searchable",
        "✓  Junior onboarding: 2-3 weeks via spec trail",
        "✓  Test coverage: 85%+ enforced via review gates",
        "✓  Breaking changes: significantly fewer (gates block)",
        "✓  Specs + context = institutional memory in git",
    ], 9.5, RGBColor(20, 80, 30), sp=3)

    _rect(slide, 0.28, 5.32, 9.44, 0.52, NAVY)
    _text(slide, 0.38, 5.36, 9.24, 0.24, "Common Enterprise Questions — Answered", 10, WHITE, True, PP_ALIGN.CENTER)

    concerns = [
        ("AI writes all code?",  "No — AI assists planning + review. Humans decide."),
        ("New tools needed?",    "No — works with existing LLM providers."),
        ("Can we start small?",  "Yes — 2-3 pilot tasks, then scale gradually."),
        ("IP / security risk?",  "Code stays in your git repo. Only prompts reach LLM API."),
    ]
    cx = 0.28
    for q, a in concerns:
        _text(slide, cx, 5.9, 2.35, 0.22, q, 8.5, AMBER, True)
        _text(slide, cx, 6.13, 2.35, 0.22, a, 8, WHITE)
        cx += 2.38


# ========== SLIDE 9: CLOSING ==========
def slide_closing(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background; bg.fill.solid(); bg.fill.fore_color.rgb = NAVY
    _rect(slide, 0, 0, 10, 0.28, BLUE)

    _text(slide, 0.5, 0.45, 9, 0.55, "Ready to Start?", 36, WHITE, True, PP_ALIGN.CENTER)
    _text(slide, 0.5, 1.05, 9, 0.3,
          "Five steps to your first spec-driven implementation",
          14, RGBColor(180, 210, 255), align=PP_ALIGN.CENTER)

    steps = [
        ("Week 1",  "Review this deck with engineering leadership"),
        ("Week 2",  "Write context files: product.md, architecture.md, coding_guidelines.md, CLAUDE.md"),
        ("Week 3",  "Create spec template; run 1 pilot task with a well-formed 5-field spec"),
        ("Week 4",  "Gather team feedback; iterate on the spec template"),
        ("Month 2", "Full rollout; monitor spec quality score and AI iterations per task"),
    ]
    colors = [BLUE, PURPLE, GREEN, AMBER, TEAL]
    y = 1.5
    for (week, desc), clr in zip(steps, colors):
        _rect(slide, 0.6, y, 1.1, 0.4, clr)
        _text(slide, 0.65, y + 0.08, 1.0, 0.24, week, 9.5, WHITE, True, PP_ALIGN.CENTER)
        _text(slide, 1.82, y + 0.07, 7.8, 0.27, desc, 10.5, WHITE)
        y += 0.48

    _rect(slide, 0.6, 4.45, 8.8, 1.35, RGBColor(18, 40, 75), BLUE, 2)
    _text(slide, 0.8, 4.53, 8.4, 0.28, "Further Reading — Full Document", 12, BLUE, True)
    _text(slide, 0.8, 4.83, 8.4, 0.28,
          "ai/presentations/AI_Agentic_Development_Generic_Executive_Brief.md",
          11, RGBColor(180, 210, 255))
    _text(slide, 0.8, 5.13, 8.4, 0.5,
          "Covers: detailed slide content  ·  Mermaid diagrams  ·  Real-world scenarios  ·  Q&A  ·  Reference glossary",
          10, RGBColor(140, 175, 220))

    _text(slide, 0.5, 6.88, 9, 0.28,
          "AI Solution Architecture  ·  Context + Spec Driven Development  ·  May 2026",
          10, RGBColor(110, 145, 185), align=PP_ALIGN.CENTER)


# ========== MAIN ==========
def main():
    print("Generating executive PowerPoint presentation (9 slides)...")

    template_file = "ai/presentations/Leapfrog Template - For Internal.pptx"
    output_file   = "ai/presentations/AI_Agentic_Development_Claude_Code.pptx"

    if os.path.exists(template_file):
        prs = Presentation(template_file)
        while len(prs.slides) > 0:
            rId = prs.slides._sldIdLst[0].rId
            prs.part.drop_rel(rId)
            del prs.slides._sldIdLst[0]
        print(f"  Using template: {template_file}")
    else:
        prs = Presentation()
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)
        print("  Template not found — using blank presentation")

    print("  Slide 1: Title")
    slide_title(prs)
    print("  Slide 2: Executive Summary")
    slide_exec_summary(prs)
    print("  Slide 3: Tool Comparison")
    slide_tool_comparison(prs)
    print("  Slide 4: Two-Layer Architecture")
    slide_two_layer_arch(prs)
    print("  Slide 5: Four-Phase Process")
    slide_process(prs)
    print("  Slide 6: Enterprise Safeguards")
    slide_safeguards(prs)
    print("  Slide 7: Implementation Roadmap")
    slide_roadmap(prs)
    print("  Slide 8: Business Case")
    slide_business_case(prs)
    print("  Slide 9: Closing")
    slide_closing(prs)

    prs.save(output_file)
    size = os.path.getsize(output_file) / 1024
    print(f"\nPresentation saved: {output_file}")
    print(f"File size: {size:.1f} KB  |  9 slides  |  Ready to present")


if __name__ == "__main__":
    main()
