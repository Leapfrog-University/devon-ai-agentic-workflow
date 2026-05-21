# BMad Workflow Session Management: Best Practices Guide

**Purpose:** Guidelines for your team on when to continue in the same session vs. start a fresh session when moving through BMad workflow phases.

**Audience:** Development team, product managers, architects using the BMad Method framework

**Last Updated:** 2026-05-08

---

## Quick Reference: Session Decision Matrix

| Scenario | Decision | Reasoning |
|----------|----------|-----------|
| **Same phase, small refinements** | Continue | Quick adjustments, < 30 min |
| **Phase complete, moving to new phase** | Fresh session | Clear boundary, context reset |
| **Reviewing previous phase output** | New session | Reference previous doc, don't carry full context |
| **Multi-team handoff** | Fresh session | Easier onboarding for new members |
| **Major architectural decision changes** | Continue | Iterate quickly with context |
| **> 2 hour continuous session** | Fresh session | Context window optimization |

---

## 1. Workflow Phases & Natural Breakpoints

### BMad Method Phases (Standard)

```
Phase 1: Analysis & Discovery
├── Brainstorming
├── Market Research
├── Domain Research
└── Technical Research
    ✅ CHECKPOINT → Fresh session for Phase 2

Phase 2: Planning & Design
├── Create Product Brief / PRFAQ
├── Create PRD
├── Validate PRD
├── Create UX Design
└── Create Architecture
    ✅ CHECKPOINT → Fresh session for Phase 3

Phase 3: Solutioning & Specification
├── Create Epics and Stories
├── Check Implementation Readiness
└── Sprint Planning
    ✅ CHECKPOINT → Fresh session for Phase 4

Phase 4: Implementation & Delivery
├── Create Story (narrative)
├── Dev Story (coding)
├── Code Review
├── QA Automation Tests
├── Retrospective
    ✅ DONE
```

**Key Rule:** Each major phase should begin with a fresh session (with rare exceptions).

---

## 2. When to Continue in Same Session

Continue in the **same session** only when:

### **Scenario A: Within-Phase Refinements** (< 1 hour)
```
Example: During Architecture workflow
- Complete Step 7 (Validation)
- Find minor gap in patterns
- Quick fix and re-validate
→ Continue: All in same session

NOT recommended if:
- Gap requires >30 min to address
- Multiple back-and-forth iterations
- Needs input from stakeholders
```

### **Scenario B: Multi-action Skills** (Same skill, different actions)
```
Example: Tech Writer working on documentation
- Action 1: Write initial document
- Action 2: Review against standards
- Action 3: Update based on feedback
→ Continue: All actions in same session

Why: Part of single skill's workflow
```

### **Scenario C: Clarification Loop** (Same topic, quick Q&A)
```
Example: Architecture clarity needed
- Q: "What about X in Pattern 5?"
- A: "Use approach Y because Z"
- Q: "How does that affect Z?"
- A: "Here's the impact..."
→ Continue: Brief discussion in same session

Then: Move to next phase in fresh session
```

### **Scenario D: Team Reviewing Together** (Real-time collaboration)
```
Example: Team review of architecture doc
- Full team examining architecture live
- Quick refinements agreed in moment
- Updates documented inline
→ Continue: Real-time session works

Why: Synchronous collaboration is efficient
```

---

## 3. When to Start a Fresh Session

Start a **fresh session** when:

### **Scenario A: Phase Transition** (Most Common) ⭐
```
✅ BEST PRACTICE: Fresh session for each major phase

Example:
Session 1: Architecture workflow (Steps 1-8)
→ Complete, document: architecture.md
→ CLOSE SESSION

Wait: 1-2 days (team review)

Session 2: Create Epics and Stories (fresh context)
→ Reference architecture.md as input
→ Create: epics.md, stories.md
```

**Why Fresh Session for Phase Transition:**
- Previous phase output is documented (reference artifact)
- New phase has different objectives & deliverables
- Context window optimization (smaller, focused sessions)
- Natural checkpoint for team review
- Easier onboarding for team members joining later

### **Scenario B: Output Stabilized** (Document Complete)
```
When previous phase is DONE:
- Architecture: All 8 sections complete ✓
- PRD: All requirements documented ✓
- Epics: All user stories broken down ✓

→ Commit to version control
→ Get stakeholder review (1-2 days)
→ Close session
→ Fresh session for next phase
```

### **Scenario C: Context Window Concern** (> 2 hours continuous)
```
If you've been in same session for:
- >2 hours of active work
- >50KB of document content created
- >30+ decision points made

→ Natural checkpoint:
→ Document state
→ Close session
→ Fresh start for next work block

Why: AI context performance degrades, lose efficiency
```

### **Scenario D: Team Handoff Needed** (Multiple people)
```
When architecture passes to different team:
- Lead architect creates architecture.md ✓
- Architect closes session
- Mobile team opens fresh session: "Build mobile implementation"
- Backend team opens fresh session: "Build backend implementation"

Why: Cleaner context for specialized teams
```

### **Scenario E: Long Iteration Loop** (> 3 cycles)
```
If you're making multiple back-and-forth changes:
- Iteration 1: Make change
- Iteration 2: Review impact
- Iteration 3: Refine further
- Iteration 4: Another change
→ By iteration 3-4: Start fresh session

Why: Prevents context bloat, each iteration is clearer
```

---

## 4. Session Lifecycle Template

### **Starting a New Session**

```
Session Title: "Architecture Design - field-time-and-attendance MVP"

Checklist:
- [ ] Have previous phase artifacts available (PRD, research, etc.)
- [ ] Clear understanding of current phase goals
- [ ] Team members who need context briefed
- [ ] Reference documents open in IDE
- [ ] Estimated time for this session noted

Starting Prompt Example:
"I'm starting Create Epics and Stories phase for field-time-and-attendance. 
 We have a complete architecture document (reference: architecture.md). 
 Goal: Break PRD requirements into implementation epics and user stories."
```

### **During Session**

```
Checkpoints every 60-90 minutes:
- Am I still focused on this phase's objective?
- Has context gotten too large?
- Do I need stakeholder input before proceeding?
- Is this the natural stopping point?

If answer is "yes" to last question → Close session
```

### **Closing a Session**

```
Before closing, ensure:
- [ ] Main deliverable documented (architecture.md, epics.md, etc.)
- [ ] Committed to version control (git commit)
- [ ] Key decisions summarized
- [ ] Next phase clearly identified
- [ ] Any open questions documented
- [ ] Team knows current state

Closing Summary Example:
"Architecture workflow complete with 8 sections:
1. Project Context ✓
2. Core Decisions ✓
3. Starter Templates ✓
4. Patterns ✓
5. Project Structure ✓
6. Validation ✓
7. MVP Patterns ✓
Recommended: Fresh session for Create Epics phase after team review."
```

---

## 5. Context Management Best Practices

### **Carry Forward (New Session)**
- ✅ **Completed deliverables** (architecture.md, PRD, research docs)
- ✅ **Decisions documented** (in previous artifact)
- ✅ **Patterns defined** (reference in new session as needed)
- ✅ **Team feedback** (from previous phase review)

### **Don't Carry Forward**
- ❌ Full conversation history (can reference as "in architecture session, we decided...")
- ❌ All implementation details (focus on relevant patterns)
- ❌ Exploratory dead-ends (document decisions, not exploration)
- ❌ Previous session's full context (load only relevant sections)

### **How to Reference Previous Phase**

**Good:**
```
"The architecture document specifies REST API pattern.
 In the Create Epics phase, each story should map to 
 specific endpoints documented in architecture.md sections 4 & 5."
```

**Less Efficient:**
```
"Let me review all the API decision patterns we discussed...
 [repeats full API section from previous session]"
```

---

## 6. Team Collaboration Patterns

### **Single Person Workflow** (One developer/architect)
```
Session 1 (solo):  Create architecture
→ Close, save architecture.md
→ 1 day: Get team review

Session 2 (solo):  Create epics based on feedback
→ Close, save epics.md
→ 1 day: Team reviews epics

Session 3 (solo):  Sprint planning
→ Close, save sprint-plan.md
```

**Pattern:** Fresh session for each phase, async team review between sessions

### **Team Collaboration Workflow** (Multiple people)
```
Session 1 (lead architect + tech lead): Architecture workflow
→ Real-time collaboration, document together
→ Close when architecture stable

Session 2 (full team review): Architecture review session
→ Team examines, asks questions, proposes refinements
→ Minor updates to architecture.md
→ Close when consensus reached

Session 3 (product lead + 2 devs): Create epics
→ Different people than architecture session
→ Fresh session, architecture.md as reference
→ Create epics.md
```

**Pattern:** Specialist ownership per phase, fresh session for new specialist group

### **Large Team Workflow** (Multiple teams)
```
Session 1 (architecture team): Create architecture for entire platform

Session 2 (mobile team): Create mobile epics
→ Reference: architecture.md (mobile section)
→ Create: mobile-epics.md

Session 3 (backend team): Create backend epics
→ Reference: architecture.md (backend section)
→ Create: backend-epics.md

Session 4 (integration team): Integration planning
→ Reference: mobile-epics.md + backend-epics.md
→ Reference: architecture.md (integration section)
```

**Pattern:** Each team has fresh session with their focused work, architecture as shared reference

---

## 7. Project-Specific Guidelines: field-time-and-attendance

Based on this project's characteristics:

### **Recommended Session Plan**

```
Session 1: ✅ COMPLETED
  Phase: Architecture Design (Step 1-8)
  Duration: ~4 hours
  Deliverable: /planning-artifacts/architecture.md
  Status: CLOSED
  Action: Team review (2-3 days)

Session 2: NEXT (RECOMMENDED)
  Phase: Create Epics and Stories
  Duration: ~3-4 hours
  Deliverable: /planning-artifacts/epics.md
  Input: architecture.md (reference only)
  Participants: Product lead + 1-2 tech leads
  Action: After completion → Sprint planning review

Session 3: Sprint Planning
  Phase: Generate sprint plan
  Duration: ~2 hours
  Deliverable: /implementation-artifacts/sprint-plan.md
  Input: epics.md
  Action: Kick off first sprint
```

### **Why Fresh Session for Epics?**

For field-time-and-attendance specifically:

1. **Architecture is Stable** → Won't be revisited during epics
2. **Team Review Needed** → 1-2 day pause for feedback is healthy
3. **Different Mindset** → Architecture is "what/why", epics are "how to break down"
4. **Clear Deliverable** → architecture.md is complete and permanent reference
5. **Scope Clarity** → Epics phase has specific, bounded objectives

### **For Subsequent Phases**

```
Session N: Dev Story (per story)
  - Can be fresh session per story (focus)
  - OR continue for 2-3 related stories (efficiency)
  - Depends on story complexity & team capacity

Session N+1: Code Review
  - Usually fresh session (clear boundary: code quality review)
  - Reference: story document + implementation

Session N+2: Retrospective
  - Fresh session (looking back, consolidating learnings)
  - Reference: sprint artifacts, git history
```

---

## 8. Decision Tree: Continue or Fresh Session?

```
Question 1: Has current phase completed its final deliverable?
  → YES: Go to Q3 (suggests fresh session)
  → NO: Continue in same session ✓

Question 2: Is the new work a different phase of BMad workflow?
  → YES: Go to Q3 (suggests fresh session)
  → NO: Continue in same session ✓

Question 3: Has current session been running > 2 hours?
  → YES: Go to Q4 (suggests fresh session)
  → NO: Continue ✓

Question 4: Does next work need team review/input?
  → YES: Fresh session recommended ✓
  → NO: Could continue, but fresh is still better practice

Question 5: Will different people be involved in next phase?
  → YES: Fresh session (better for context handoff) ✓
  → NO: Could continue

DECISION:
- If 3+ "YES" answers → Fresh session ✓
- If 1-2 "YES" answers → Can go either way, fresh recommended
- If 0 "YES" answers → Can continue, but assess context window
```

---

## 9. Tools & Artifacts to Reference

### **Between Sessions**

```
Instead of relying on conversation history, reference:

Previous Architecture Session:
→ Open: /planning-artifacts/architecture.md
→ Sections needed: Refer specifically ("see Pattern 8", "see Decision 1")
→ Don't need: Full conversation about how we arrived at decision

Previous PRD Session:
→ Open: /planning-artifacts/prd.md
→ Use: Functional requirements list as input
→ Reference: Specific FR numbers when creating stories
```

### **Version Control Checkpoints**

```
After each session, git commit:

After Architecture Session:
  git commit -m "Architecture: Complete design for MVP
  
  - Project context analysis (step 1-2)
  - Core architectural decisions (step 4)
  - Implementation patterns (step 5)
  - Project structure (step 6)
  - Validation complete (step 7)
  
  Ready for: Create Epics and Stories phase"

After Epics Session:
  git commit -m "Epics: Break PRD into implementable stories
  
  - 7 major epics defined
  - 40+ user stories created
  - Story point estimates assigned
  
  Ready for: Sprint planning phase"
```

---

## 10. Recommended Practices Summary

### **Golden Rules**

1. **One major phase = One session** (default best practice)
2. **Each session starts with clear scope** (what phase, what goal)
3. **Each session ends with a deliverable** (documentation, decision, artifact)
4. **Reference previous sessions, don't repeat them** (use docs, not conversation)
5. **Fresh session for new participants** (cleaner onboarding)
6. **Close session at natural phase boundaries** (architectural boundaries in workflow)

### **Efficiency Tips**

- ✅ Have reference documents open in IDE
- ✅ Keep session scope narrow (one phase only)
- ✅ Commit to git at session close
- ✅ Document key decisions in artifact headings
- ✅ Use timestamps in closing summaries
- ✅ Link next session to previous artifacts
- ❌ Don't carry full context between phases
- ❌ Don't extend session beyond 2-2.5 hours without break
- ❌ Don't start new phase without previous phase review

### **Team Communication**

When closing a session and moving to next:

```
✓ Document completeness: "Architecture workflow complete (8/8 steps)"
✓ Clear next step: "Recommended: Create Epics and Stories phase"
✓ Artifact location: "Output: planning-artifacts/architecture.md"
✓ Decision checklist: "All 16 validation items completed"
✓ Handoff info: "Ready for team review before epics phase"
```

---

## 11. Exceptions & Edge Cases

### **When to Break the Rules**

**Exception 1: Emergency Refinement**
```
Situation: Critical gap found after phase ended
Action: Continue session to fix quickly
Rule broken: Usually start fresh for each phase
Why okay: <30 min emergency fix is more efficient than closing/reopening
After: Close normally, document change
```

**Exception 2: Synchronous Team Review**
```
Situation: Full team reviewing architecture live in real-time
Action: Extend same session for collaborative edits
Rule broken: Usually close after deliverable
Why okay: Real-time collaboration is more efficient async
After: Close when consensus reached, wait for feedback before next
```

**Exception 3: Interconnected Decisions**
```
Situation: Architecture decision affects epics strategy
Action: Bridge sessions with both teams present
Rule broken: Usually separate sessions
Why okay: Prevents misalignment
After: Document bridging session, then separate teams continue
```

---

## 12. Checklist for Closing Session

Before ending a session and moving to the next phase:

- [ ] **Deliverable Complete** — Main output documented and saved
- [ ] **Validation Done** — Phase completion criteria met
- [ ] **Version Control** — Changes committed to git with clear message
- [ ] **Key Decisions Documented** — All major decisions in artifact (not just conversation)
- [ ] **Next Phase Clear** — Document what comes next
- [ ] **Open Items Listed** — Any TODOs or pending decisions documented
- [ ] **Team Notified** — Colleagues know session is closing
- [ ] **Artifacts Accessible** — Reference documents easily findable
- [ ] **Context Summarized** — Closing summary captures key info

---

**Last Updated:** 2026-05-08  
**Status:** Active Guide  
**Next Review:** After first Create Epics session
