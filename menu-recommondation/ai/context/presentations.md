# Presentations & Stakeholder Communication

Guide for creating, customizing, and delivering executive presentations about the project and AI development methodology.

---

## Overview

This directory contains presentation materials for communicating with stakeholders, leadership, and external audiences:

- **Executive decks** — High-level business case overviews
- **Technical deep-dives** — Architecture and methodology details
- **Proposal materials** — Pitching new initiatives to decision-makers

All presentations are built programmatically using `python-pptx` for consistency and easy updates.

---

## Existing Presentations

### AI-Assisted Agentic Development with Claude Code

**File**: `AI_Agentic_Development_Claude_Code.pptx`  
**Source**: `AI_Agentic_Development_Generic_Executive_Brief.md`  
**Generator**: `generate_pptx.py`

**Audience**: Executive leadership, engineering directors, tech leads  
**Duration**: 10-15 minutes + Q&A  
**Format**: 9 slides, infographic-rich, designed for at-a-glance comprehension

**Slide breakdown**:
1. **Title** — Headline, tagline strip, branding footer
2. **Executive Summary** — Problem card (red) + Solution card (green) + 5 KPI tiles (velocity, quality, onboarding, ROI, savings/eng)
3. **Tool Comparison** — 3 color-coded cards: GitHub Copilot (red), Gemini/ChatGPT (blue), Claude Code (green) with PROS/CONS/STRENGTHS
4. **Two-Layer Architecture** — Context Layer (HOW, blue box) + Spec Layer (WHAT/DONE, purple box) + result bar
5. **Four-Phase Process** — 6 color-coded boxes with arrows: Load Context → Write Spec → Plan → Implement → Review Gates → Deploy
6. **Enterprise Safeguards** — 5 numbered infographic tiles (Controlled Execution, Reproducible Decisions, Input Validation, Error Handling, Audit Trail)
7. **Implementation Roadmap** — 3-phase cards (Foundation / Pilot / Scale) + ROI timeline bar
8. **Business Case** — Before/After comparison columns + Enterprise Q&A footer strip
9. **Closing** — 5 next steps + "Further Reading" box with link to full markdown document

**Key themes**:
- Context + Spec Driven Development (two complementary layers)
- Context Layer (HOW): architecture, patterns, decisions — loaded once per session
- Spec Layer (WHAT/DONE): goal, acceptance criteria, scope, constraints, metrics — per task
- Enterprise safety: bounded, reproducible, auditable, human-controlled
- Business impact: 30-40% faster, 85%+ test coverage, 4-6 week payback

---

## How to Update a Presentation

### Step 1: Edit the Markdown Source

Edit `AI_Agentic_Development_Generic_Executive_Brief.md`:
- Update problem/solution statements
- Revise metrics or timelines
- Add new sections or slides
- Refer to the "DECK STRUCTURE FOR POWERPOINT" section at the bottom for slide-by-slide mapping

### Step 2: Regenerate the PowerPoint

```bash
python3 ai/presentations/generate_pptx.py
```

**Expected output**:
```
Generating executive PowerPoint presentation (9 slides)...
  Template not found — using blank presentation
  Slide 1: Title
  Slide 2: Executive Summary
  Slide 3: Tool Comparison
  Slide 4: Two-Layer Architecture
  Slide 5: Four-Phase Process
  Slide 6: Enterprise Safeguards
  Slide 7: Implementation Roadmap
  Slide 8: Business Case
  Slide 9: Closing

Presentation saved: ai/presentations/AI_Agentic_Development_Claude_Code.pptx
File size: 48.0 KB  |  9 slides  |  Ready to present
```

> **Note**: If the Leapfrog template file (`Leapfrog Template - For Internal.pptx`) is present in `ai/presentations/`, it will be used as the base. If not, the generator creates a blank 10"×7.5" presentation. The output is identical in either case since all styling is applied programmatically.

### Step 3: Verify and Commit

```bash
# Check the updated presentation
file ai/presentations/AI_Agentic_Development_Claude_Code.pptx

# Stage and commit
git add ai/presentations/
git commit -m "docs: update AI development presentation"
```

---

## Creating a New Presentation

### Approach 1: Add Slides to the Existing Generator

1. **Write a new slide function** in `generate_pptx.py`:

```python
def slide_my_new_content(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header(slide, "My New Slide Title", "Optional subtitle")
    # Use _rect, _text, _lines, _kpi helpers below
```

2. **Call it in `main()`**:

```python
print("  Slide 10: My New Content")
slide_my_new_content(prs)
```

3. **Run the generator**:

```bash
python3 ai/presentations/generate_pptx.py
```

### Approach 2: Create a Separate Generator

For an entirely different presentation:

1. Copy `generate_pptx.py` to `generate_my_presentation.py`
2. Change the `output_file` path in `main()`
3. Replace or extend the slide functions
4. Create a matching markdown source for the content

---

## Helper Functions Reference

The generator exposes four low-level drawing helpers and two layout helpers:

### Drawing Primitives

**`_rect(slide, l, t, w, h, fill, border=None, bw=0)`**  
Adds a solid colored rectangle. `l/t/w/h` in inches. `bw` is border width in Pt. When `border` is omitted the border color matches the fill (invisible).

**`_text(slide, l, t, w, h, content, size, color, bold, align)`**  
Adds a single-paragraph text box. `align` is a `PP_ALIGN` constant.

**`_lines(slide, l, t, w, h, lines, size, color, bold, sp)`**  
Adds a multi-line text box from a list of strings. `sp` controls `space_before` in Pt.

**`_kpi(slide, l, t, w, value, label, color)`**  
Draws a KPI tile: colored top band + white body with large value + small label underneath.

### Layout Helpers

**`_header(slide, title, subtitle=None)`**  
Applies white background + navy header bar with title and optional subtitle. Call at the top of every content slide.

### Usage Examples

```python
# Solid colored card with border
_rect(slide, 0.3, 1.0, 4.0, 3.5, BLUE_LIGHT, BLUE, 2)

# Centered bold title in white
_text(slide, 0.3, 1.0, 4.0, 0.4, "MY TITLE", 14, WHITE, True, PP_ALIGN.CENTER)

# Bulleted list
_lines(slide, 0.4, 1.5, 3.8, 2.8, [
    "• First point",
    "• Second point",
], size=10, color=DARK_GRAY, sp=3)

# KPI tile
_kpi(slide, 0.3, 5.1, 1.8, "30-40%\nFaster", "Velocity", BLUE)
```

---

## Color Palette & Branding

| Role | Name | Hex | RGB |
|------|------|-----|-----|
| Dark background | `NAVY` | `#1E3A5F` | (30, 58, 95) |
| Primary / CTA | `BLUE` | `#0078D4` | (0, 120, 212) |
| Success / After | `GREEN` | `#27AE60` | (39, 174, 96) |
| Problem / Before | `RED` | `#E74C3C` | (231, 76, 60) |
| Warning / Phase | `AMBER` | `#F39C12` | (243, 156, 18) |
| Spec Layer | `PURPLE` | `#8E44AD` | (142, 68, 173) |
| Deploy / Teal | `TEAL` | `#00ACC1` | (0, 172, 193) |
| Card backgrounds | `*_LIGHT` variants | — | Each color + ~180 brightness |

**Light fill variants** (`RED_LIGHT`, `GREEN_LIGHT`, `BLUE_LIGHT`, `PURPLE_LIGHT`, `AMBER_LIGHT`, `TEAL_LIGHT`, `NAVY_LIGHT`) are used for card body fills. Borders use the full-saturation color.

To change the theme, edit the color constants at the top of `generate_pptx.py`.

---

## Infographic Patterns Used in the Deck

### Problem/Solution Cards (Slide 2, Slide 8)
- Left card: light red fill + red border + red header band
- Right card: light green fill + green border + green header band
- Arrow `→` between cards

### KPI Tiles (Slide 2)
- Colored top band (header) + white body
- Large value (e.g. "30-40%") + small label below
- 5 tiles arranged horizontally

### Comparison Cards (Slide 3)
- Three equal-width cards, one per tool
- Colored header band with tool name + tag
- Score badge below header
- PROS / CONS / STRENGTHS sections with ✓/✗ symbols

### Two-Box Layout (Slide 4)
- Two large boxes side-by-side (blue left, purple right)
- Bold colored header bands
- Bulleted content in matching dark tones
- Result summary bar (navy) spanning full width at bottom

### Phase Flow (Slide 5)
- Six boxes with `→` arrows between them
- Each box: colored header + time + owner label + detail bullets
- Result bar at bottom

### Numbered Tiles (Slide 6)
- Five equal-width tiles, one per safeguard
- Colored header with large number + title
- Bullet content in light fill body
- "Prevents/Enables" tag in bold at bottom

### Timeline (Slide 7)
- Three phase cards side-by-side (each with colored header + light body)
- ROI timeline bar below: 5 colored strips with label + value

---

## When to Present

| Audience | Presentation | Format | Duration |
|----------|--------------|--------|----------|
| **Executive leadership** | AI-Assisted Agentic Development | PowerPoint | 10-15 min |
| **Engineering directors** | Full methodology review | Markdown walk-through | 30-45 min |
| **Tech leads** | Implementation roadmap | Slides + Q&A | 20-30 min |
| **New team members** | Onboarding overview | Guided presentation | 15-20 min |
| **External stakeholders** | Business case & ROI | Formal deck | 10-15 min |

**Best practices**:
- Have recent task/plan/review examples ready to show as live proof
- Update metrics (velocity, coverage) before presenting to leadership
- Link audience to the full markdown doc for detailed reading after the session
- The closing slide already contains the markdown file path for self-service

---

## Troubleshooting

### Generator crashes on import

```bash
pip3 install python-pptx
```

### Text overlaps or is cut off

Adjust the `l`, `t`, `w`, `h` Inch values for the affected `_text` or `_lines` call. Total width is 10", total height is 7.5". Keep content within 0.2" margins.

### Slide content exceeds slide height

Each content slide uses a `_header` at the top (0–0.55") and optionally a footer bar (~6.5–7.1"). Keep all card/tile content between 0.88" and 6.4".

### Fonts render incorrectly on target system

`python-pptx` inherits system fonts. The script uses no custom fonts — Arial/Calibri are the fallbacks. No action required.

### Need to manually edit the generated file

1. Regenerate the base presentation first
2. Open in PowerPoint / Google Slides / LibreOffice
3. Make manual adjustments
4. Document those changes as code additions to `generate_pptx.py` so they survive the next regeneration

---

## Best Practices

**DO**:
- Edit the markdown source first, then regenerate — never hand-edit the `.pptx`
- Version-control both the markdown source and the generated `.pptx`
- Test the generator locally before committing
- Update metrics/timelines before each presentation
- Keep slide content concise — top management reads in < 30 seconds per slide

**DON'T**:
- Manually edit `AI_Agentic_Development_Claude_Code.pptx` — changes will be lost on next regeneration
- Commit large image assets — use programmatic shapes instead
- Add more than 7 bullet points to any single region — readability drops sharply
- Change slide count in code without updating this context file

---

## Related Files & Resources

- [CLAUDE.md](../../CLAUDE.md) — Quick reference for presentations section
- [AI_Agentic_Development_Generic_Executive_Brief.md](../presentations/AI_Agentic_Development_Generic_Executive_Brief.md) — Editable markdown source (full 9-slide content with Mermaid diagrams)
- [generate_pptx.py](../presentations/generate_pptx.py) — Generator script
- [ai/context/product.md](product.md) — Product overview (context for content)
- [ai/context/architecture.md](architecture.md) — Technical architecture (context for technical slides)

---

**Last Updated**: May 2026  
**Maintained by**: AI Solution Architecture  
**Related Decision**: Part of the AI-Assisted Development Methodology framework
