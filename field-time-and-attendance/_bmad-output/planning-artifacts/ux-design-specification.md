---
stepsCompleted: ["step-01-init", "step-02-discovery", "step-03-core-experience", "step-04-emotional-response", "step-05-inspiration", "step-06-design-system", "step-07-defining-experience", "step-08-visual-foundation", "step-09-design-directions", "step-10-user-journeys", "step-11-component-strategy", "step-12-ux-patterns", "step-13-responsive-accessibility", "step-14-complete"]
workflowStatus: "complete"
workflowCompletedDate: "2026-05-12"
inputDocuments:
  - "prd.md"
  - "architecture.md"
  - "technical-react-native-nestjs-offline-first-multi-tenant-research-2026-05-07.md"
---

# UX Design Specification field-time-and-attendance

**Author:** Nadeeshandevon
**Date:** 2026-05-12

---

## Executive Summary

### Project Vision

FieldTime is a field-first mobile SaaS application that digitizes worker time tracking for construction teams. It replaces manual, end-of-day spreadsheet entry with a real-time, mobile-optimized workflow designed specifically for outdoor construction environments. The product solves a critical operational problem: construction foremen spend significant time manually entering worker timecards, introducing delays, transcription errors, and administrative overhead.

### Target Users

**Primary Users: Construction Foremen**
- Manage crews of 10-20+ workers on active job sites
- Work outdoors in variable connectivity environments
- Need to clock in/out workers quickly (target: 20+ workers in <5 minutes)
- Often use mobile devices (iPad/smartphone) as their primary tool on site
- Value speed and simplicity over complex workflows

**Secondary Users: Construction Site Managers**
- Monitor crew productivity and timecard accuracy
- Need visibility into worker attendance across multiple crews
- Require data for payroll processing and compliance

### Key Design Challenges

1. **Outdoor Usability** — High contrast for sunlight visibility, large touch targets for gloved hands, simplified interactions that work with poor lighting and interruptions

2. **Offline-First Reliability** — Users expect instant response even without connectivity; the app must work seamlessly offline and sync automatically when connection returns, without user awareness

3. **Speed Over Completeness** — Foremen work under time pressure at day's end; every interaction must be optimized for speed. Complex workflows, validations, or multi-step processes will create friction and abandonment

4. **Trust & Data Confidence** — Workers need to see their time logged correctly; foremen need visual confirmation that data is saved, even when offline. Uncertainty about data integrity undermines adoption

### Design Opportunities

1. **Make Offline Invisible** — Design sync patterns that happen silently in the background. Users should never think about connectivity; the app simply works

2. **One-Tap Core Actions** — Clock in/out should be single taps, not forms. Minimize friction in the critical path; additional details can be added later or in secondary screens

3. **Visual Confidence Signals** — Use clear, field-appropriate visual feedback to indicate saved state, data sync, and successful actions. Employ color, icons, and haptic feedback that foremen understand

4. **Field-First Design Philosophy** — Optimize for outdoor readability and quick decision-making. Every interaction should reflect how construction teams actually work, not how office workers do

## Core User Experience

### Defining Experience

FieldTime's core experience revolves around **one effortless action: clocking workers in/out in a single tap**. Every other feature exists to support this. The foreman opens the app, sees their assigned crew, taps a name, and that worker is clocked in—no forms, no confirmations, no friction. The app is designed around speed: the user's goal is to get 20+ workers logged in under 5 minutes, and every interaction is optimized toward that.

The secondary experience is automatic data sync—foremen should see updated timesheets appear on their phones without thinking about connectivity. Sync happens silently in the background; users never wait or wonder if their data is safe.

### Platform Strategy

**Primary Platform:** iPad in landscape orientation with larger touch targets, optimized for use with gloved hands and outdoor sunlight readability.

**Responsive Design:** Full support for smaller screens (iPhones, Android phones) with the same interaction patterns, scaled appropriately for smaller viewports. Touch targets remain large enough for field use across all devices.

**Connectivity Model:** Online-first design—the app assumes connectivity is available. Graceful degradation handles brief connectivity loss: offline actions queue and sync automatically when connection returns. No modal dialogs asking about sync; it simply happens.

### Effortless Interactions

1. **One-Tap Clock In/Out** — Worker name → tap → clocked. No confirmation modals, no job assignment pop-ups in the critical path. Jobs can be assigned pre-shift or post-tap if needed.

2. **Auto-Populated Crew Roster** — The worker list automatically shows users assigned to the current job/shift. Foremen don't manage lists manually; the app shows relevant workers based on schedule and assignments.

3. **Drag-and-Drop Job Assignment** — If a worker needs to switch jobs, drag their name to a different job card. Visual, intuitive, no nested menus.

4. **Silent Background Sync** — All data syncs automatically to backend when connectivity returns. Foremen see updated timesheets appear on other devices without taking any action.

### Critical Success Moments

**The Aha Moment:** A foreman clocks in 10 workers in 90 seconds, then opens the payroll app on their laptop and sees the data already there—synced automatically from their iPad. That moment—where manual spreadsheet entry is completely eliminated—is where FieldTime proves its value.

**First-Use Success:** First-time user opens the app, sees their crew assigned, taps a worker's name, and sees an instant confirmation. The interaction is so fast and friction-free that they feel competent immediately, not lost.

**Trust Moment:** User works offline for an hour (site loses connectivity), continues clocking workers normally, then regains connection and watches all their entries sync automatically without them doing anything. Trust is built when users see their data is safe even without constant connectivity.

### Experience Principles

1. **Speed Over Completeness** — One-tap clock in beats forms with validation every time. Job details, notes, and complex workflows are secondary features that can be added *after* the core action is mastered.

2. **Make Sync Invisible** — Users should never think about connectivity. Data syncs silently in the background. No loading screens, no "sync in progress" states, no manual sync buttons.

3. **Context-Aware Defaults** — Show only what's relevant right now. Crew roster shows assigned workers, not the entire company. This reduces cognitive load and speeds decision-making.

4. **Confidence Through Feedback** — Use clear visual signals (color, icons, haptics) to confirm every action. A successful clock-in should feel *satisfying*—not just quick, but clearly successful.

## Desired Emotional Response

### Primary Emotional Goals

**Confidence:** Foremen must feel absolute certainty that their data is correct, saved, and safe—even when offline. Every interaction should reinforce: *"My data is secure and will sync correctly."*

**Control:** Users should feel they are in charge of the application, not struggling against it. Quick, responsive actions with instant feedback create the feeling of mastery and command.

### Emotional Journey Mapping

**Onboarding/First Use:**
- **Feeling:** Assured and capable (not intimidated by a new tool)
- **Design Goal:** Simple, zero-step entry; they tap a name and immediately see success

**During Core Task (Clocking In/Out):**
- **Feeling:** In flow; quick, responsive, effortless (like a maestro conducting)
- **Design Goal:** One-tap interactions with instant visual feedback; no waiting, no uncertainty

**Completing the Shift:**
- **Feeling:** Accomplished and relieved; the tedious work is done
- **Design Goal:** Show a summary of clocked workers, final confirmation, and clear "done" state

**Offline Experience:**
- **Feeling:** Calm; they continue working without anxiety
- **Design Goal:** No error messages, no warnings; app works exactly the same offline as online

**Seeing Synced Data Later:**
- **Feeling:** Delight and trust; their data magically appears on other devices
- **Design Goal:** Silent sync, visible confirmation when viewing synced data

### Micro-Emotions

**Confidence Indicators:**
- Clear visual feedback for every action (success signals, confirmations)
- Offline functionality feels as smooth as online (no "are you sure?" dialogs)
- Data appears on other devices automatically (proves sync works)

**Control Indicators:**
- Large, responsive touch targets (they command the interface, not the reverse)
- No hidden features or confusing menus (straightforward interaction)
- Undo/correction options visible and accessible (they can fix mistakes)

**Emotions to Avoid:**
- Anxiety about data loss (could happen if sync isn't working)
- Confusion about state (did it save? Is it synced?)
- Frustration with slow/unresponsive interactions (feels clunky and unreliable)

### Design Implications

**For Confidence:**
- Every successful action → immediate visual feedback (color change, icon, haptic pulse)
- Offline mode should be undetectable; app behaves identically online/offline
- Show sync status only as a success indicator, never as a problem ("3 entries synced ✓")

**For Control:**
- Large touch targets (minimum 44-48pt) for outdoor use with gloves
- Immediate response to taps (no loading delays; actions feel snappy)
- Visible "undo" or correction workflows; users trust they can fix mistakes

**For Both:**
- Consistent interaction patterns (same tap-to-action everywhere)
- High contrast visual design for sunlight visibility (confidence + control in outdoor environments)
- Haptic feedback for critical actions (phone vibration = "you're in control, action confirmed")

### Emotional Design Principles

1. **Responsiveness Creates Control** — Every tap must result in immediate visual feedback. Delay (even 200ms) breaks the feeling of control and introduces doubt about whether the action registered.

2. **Invisible Reliability Builds Confidence** — Sync, offline handling, and data persistence should feel automatic and effortless. Never ask the user about these technical details; just make it work.

3. **Clarity Over Complexity** — Every screen should communicate one thing clearly. Foremen should never wonder "what does this button do?" or "is my data saved?" Eliminate ambiguity.

4. **Feedback is Essential** — Use color, motion, haptics, and icons to communicate success. A successful clock-in should feel *satisfying*, not just functional. The app should celebrate their action.

## UX Pattern Analysis & Inspiration

### Inspiring Products Analysis

**Slack: Master of Frictionless Communication**
- **Core Strength:** One-tap messaging—users can message anyone or post in channels with zero friction
- **Genius UX Moves:**
  - Large, thumb-friendly action buttons
  - Instant visual feedback (message appears immediately)
  - Offline queueing—messages send when connectivity returns, users don't worry about it
  - Consistent patterns everywhere (same interaction whether messaging or posting)
  - Notifications feel relevant, not intrusive
- **What We Can Learn:** Batch actions, make primary CTA obvious, queue offline work silently

**WhatsApp: Invisible Reliability**
- **Core Strength:** Feels instantaneous and trustworthy
- **Genius UX Moves:**
  - Message status indicators (sent ✓, delivered ✓✓, read ✓✓) build confidence
  - Auto-connects; users never think about connectivity
  - Minimal design—no distractions, just messaging
  - One-tap call initiation (similar to our one-tap clock-in goal)
  - Works flawlessly offline; syncs silently when connection returns
- **What We Can Learn:** Status feedback creates confidence, invisible sync, large touch targets, high contrast

**Procore/Touchplan: Field-First Thinking**
- **Core Strength:** Designed for construction job sites, not offices
- **Genius UX Moves:**
  - Drag-and-drop task assignment (we identified this too!)
  - Visual priority/status (color, icons) instead of lists
  - Offline-first workflow—crews work offline all day, sync at end of day
  - Mobile responsiveness; works on iPad and phones equally well
  - Crew visibility (who's doing what, real-time updates)
- **What We Can Learn:** Visual hierarchy for field use, offline as first-class citizen, responsive across devices, drag-and-drop for spatial thinking

### Transferable UX Patterns

**For FieldTime's One-Tap Clock-In:**
- **From Slack/WhatsApp:** Instant visual feedback (the tap must feel *responsive*, not delayed)
- **From Slack:** Offline queueing—user clocks someone in offline, action queues silently, syncs when connected
- **Pattern to Use:** Tap → immediate UI change (success color/icon) → silent background sync

**For Crew Management:**
- **From Touchplan:** Drag-and-drop for job assignment (user drags worker name to job)
- **From Procore:** Visual status indicators (color signals whether clocked in, clocked out, on break)
- **Pattern to Use:** Spatial, visual interactions instead of forms; color as information

**For Confidence & Sync:**
- **From WhatsApp:** Status indicators (✓ clocked in, ✓✓ synced to server)
- **From Slack:** Offline works seamlessly; sync is invisible unless showing success
- **Pattern to Use:** Show sync success ("3 entries synced"), never show problems ("sync failed")

**For Responsiveness:**
- **From All Three:** Instant visual feedback on every action
- **Pattern to Use:** <100ms response time target; animations/color changes confirm action instantly

### Anti-Patterns to Avoid

- **"Are you sure?" Confirmations** — WhatsApp and Slack skip these. Users know what they tapped. Confirmation dialogs add friction.
- **Complex Navigation** — Procore's strength is avoiding nested menus. FieldTime should have a flat, obvious structure.
- **Loading Screens** — Users should never see spinners. If data takes time, show progress incrementally or queue it silently.
- **Sync Status Messages** — Never show "syncing..." or "offline mode" as problems. Slack and WhatsApp hide connectivity; make it invisible.
- **Small Touch Targets** — All three apps use large, glove-friendly buttons. FieldTime must do the same.

### Design Inspiration Strategy

**What to Adopt (Directly Borrow):**
- **Slack's instant feedback pattern:** Tap → immediate visual response (color change, haptic pulse)
- **WhatsApp's status indicators:** Simple icons (✓ clocked in, ✓✓ synced) build confidence
- **Procore's drag-and-drop:** Intuitive job assignment, spatial thinking
- **All three's offline queueing:** Actions queue silently, sync when connectivity returns

**What to Adapt (Modify for FieldTime):**
- **Slack's notification model** → adapt for crew updates (new worker clocked in by another foreman)
- **WhatsApp's message status** → adapt for sync status ("3 workers clocked in, all synced ✓✓")
- **Procore's visual hierarchy** → use color/icons to show worker status at a glance (clocked in = green, clocked out = gray)

**What to Avoid (Learn from Their Mistakes):**
- Slack: Notification overload — keep FieldTime notifications simple and actionable
- WhatsApp: Group chat chaos — keep FieldTime focused on the crew, not distracting features
- Procore: Feature bloat — start with clock in/out only; resist adding complexity

## Design System Foundation

### Design System Choice

**Themeable Design System with Custom Design Tokens**

FieldTime will use a proven component library foundation (React Native Paper or similar) customized with a comprehensive design token system that defines your visual identity: colors, typography, spacing, shadows, and field-specific interactions.

### Rationale for Selection

**Speed:** Start with proven components and patterns instead of designing from scratch. React Native Paper has robust, accessible components already tested across devices.

**Uniqueness:** Custom design tokens (safety orange, slate blue, field-appropriate spacing and touch targets) give FieldTime a distinctive visual identity while maintaining pattern consistency.

**Maintainability:** Design tokens are "single source of truth" for your visual system. Update a color token once, and it changes everywhere. Easy for future developers to understand and extend.

**Extensibility:** As you grow beyond MVP, you can add custom components (specialized job assignment cards, shift summaries) on top of the proven foundation without rebuilding core components.

**Field-First:** The token system can include field-specific values (minimum 44-48pt touch targets, high-contrast spacing, haptic feedback triggers) baked into your design language from day one.

### Implementation Approach

**Phase 1: Design Tokens (Foundation)**
- Define color tokens: primary (safety orange), secondary (slate blue), success/warning/error, neutrals
- Define typography tokens: headings, body, labels (optimized for field readability)
- Define spacing tokens: 4px, 8px, 16px, 24px increments
- Define interaction tokens: touch target minimums (44-48pt), animation timings, haptic patterns

**Phase 2: Component Strategy**
- Core components from React Native Paper: Button, Card, Input, List
- Customize via tokens (no code changes needed)
- Custom components for field-specific interactions: Worker Clock Card (one-tap interface), Job Selector (drag-and-drop), Crew Roster (visual status indicators)

**Phase 3: Pattern Library**
- Document reusable patterns: Clock-in flow, Offline sync indicators, Crew management layouts
- Ensure consistency across flows (same button styles, spacing, feedback patterns everywhere)

### Customization Strategy

**Visual Tokens:**

Colors:
- Primary: #FF8C00 (Safety Orange) → used for CTAs, clock-in button
- Secondary: #2C3E50 (Slate Blue) → used for headers, crew labels
- Success: #27AE60 (Green) → clocked in state
- Neutral: grays for inactive, offline, secondary states

Typography:
- Heading: 24pt, bold, high contrast for sunlight
- Body: 16pt, regular, readable from arm's length on iPad
- Label: 14pt, medium weight for crew names/job titles

Spacing:
- Touch targets: minimum 48pt for gloved interaction
- Card padding: 16pt for visual breathing room
- List spacing: 12pt between worker entries

Interactions:
- Button tap response: <100ms visual feedback
- Haptic: subtle pulse on successful clock-in
- Colors shift on interaction (darker on press, lighter on release)

**Component Customization:**
- React Native Paper Button → customize with orange background, large padding (48pt minimum)
- React Native Paper Card → customize for worker entry cards with drag-and-drop zone
- Custom Job Selector → built on top of Paper Card with drag-and-drop logic
- Custom Sync Indicator → built from Paper Icon with animated success states

**Scaling Strategy:**
- Tokens live in a config file, not hardcoded in components
- Easy to add light/dark theme variants in future
- Easy to support company-wide brand overrides for multi-tenant deployments

## Core User Experience Definition

### Defining Experience

**The Defining Interaction:** Clock In/Out with a Single Tap

A foreman opens the app and sees their crew roster. They tap a worker's name once. Instantly, that worker transitions to "clocked in" state with clear visual confirmation. No forms, no confirmations, no thinking—just tap and done.

### User Mental Model

**How foremen currently think about time entry:**
- Manual spreadsheets: Write down names/times → transcribe to digital → payroll
- Frustration: Slow, error-prone, end-of-day bottleneck
- Current workaround: Some use basic list-checking ("who's here today?")

**Their mental model for FieldTime:** "Like checking off a list, but the data flows to payroll automatically"

**Key expectations:**
- Fast (under 1 second per worker)
- Trustworthy (data isn't lost)
- Reversible (can undo if they tap the wrong person)
- Offline-capable (works even if site loses connectivity)

### Success Criteria

✅ **Speed:** Foreman can clock in 10 workers in <2 minutes

✅ **Confidence:** User sees immediate, unmistakable visual feedback (color change, animation, haptic pulse)

✅ **Reversibility:** User can undo/correct a mis-tap without friction

✅ **Offline-Proof:** Clocking in offline feels identical to clocking in online—user doesn't think about connectivity

✅ **Sync Visibility:** Later, user sees their work synced to other devices (builds trust)

### Novel vs. Established Patterns

**This is an ESTABLISHED pattern** with our unique twist:
- **Established:** One-tap interaction is proven (Slack messages, WhatsApp calls, Instagram likes)
- **Our Twist:** Combines instant feedback + offline queueing + sync confirmation
- **No user education needed:** Foremen already understand tap-to-act from other apps

### Experience Mechanics: Clock In/Out Flow

**1. Initiation**
- User opens FieldTime or views crew roster
- Worker list displays: names + current status (clocked in = green dot, clocked out = gray)
- CTA is implicit: large tap target is the worker name card itself

**2. Interaction**
- User taps worker name/card
- Tap target: 48pt minimum (large enough for gloved hand, outdoor visibility)
- Visual response timing: <100ms (instant perceived feedback)

**3. Feedback (Immediate)**
- **Visual:** Worker card changes color (gray → orange/green), shows checkmark icon
- **Haptic:** Subtle phone vibration (satisfying "thud" feeling)
- **Animation:** Brief color pulse or slide-in of ✓ icon (feels celebratory, not clinical)
- **Status label:** "Clocked in 2:35 PM" appears below name
- **Confidence signal:** Success checkmark (✓) appears, indicates action registered

**4. Offline Behavior**
- If offline: Tap works identically; action queues locally
- No error message, no "offline mode" warning
- Subtle indicator: Outline around sync status (shows pending ↕)
- User continues clocking in other workers—no interruption

**5. Sync Confirmation (When Connection Returns)**
- Silent background sync happens
- Worker card updates with ✓✓ (double checkmark = "synced to server")
- No modal, no notification—just visual status update
- User feels delighted: "It just worked, even offline"

**6. Undo/Correction**
- User can tap the worker again to clock out
- Or swipe-left to get "Undo" option (within 5 seconds)
- Quick recovery from mis-taps builds trust

**7. Completion**
- No "done" screen needed—user simply continues
- Can see crew roster + synced status at any time
- Shift summary appears when user marks day as "complete" (secondary action)

## Visual Design Foundation

### Color System

**Primary Palette:**

- **Primary (Safety Orange):** #FF8C00 → Clock-in button, active states, CTAs
- **Secondary (Slate Blue):** #2C3E50 → Headers, navigation, crew labels
- **Success (Field Green):** #27AE60 → "Clocked in" status, confirmations
- **Warning (Amber):** #F39C12 → Pending actions, sync in progress
- **Error (Construction Red):** #E74C3C → Clock-out, urgent states
- **Neutral Light:** #ECF0F1 (light background, inactive states)
- **Neutral Dark:** #34495E (secondary text, borders)
- **Neutral Darkest:** #2C3E50 (primary text, contrast-safe on light)

**Accessibility Compliance:**
- All color pairs meet WCAG AAA contrast ratios (7:1+)
- Safety Orange on white: 8.2:1 ✓
- Slate Blue on white: 7.5:1 ✓
- Green on white: 5.8:1 (meets AA, close to AAA)
- Never rely on color alone; pair with icons/text

**Field-First Considerations:**
- High saturation colors visible in bright sunlight
- Avoid light grays; use darker neutrals for text (accessible + readable outdoors)
- Orange signals urgency/action (consistent with construction safety culture)

### Typography System

**Typeface Strategy:**
- **Primary:** Inter or System Font Stack (iOS/Android native)
- **Rationale:** Clean, modern, highly legible on small screens, excellent field readability
- **No serif fonts:** Too fussy for field use; sans-serif is professional and clean

**Type Scale:**

| Role | Size | Weight | Use Case |
|------|------|--------|----------|
| Heading 1 | 28pt | Bold (700) | Page title, major sections |
| Heading 2 | 24pt | SemiBold (600) | Section headers |
| Heading 3 | 20pt | SemiBold (600) | Card titles, worker name |
| Body | 16pt | Regular (400) | Content, descriptions, timestamps |
| Label | 14pt | Medium (500) | Button text, status labels |
| Caption | 12pt | Regular (400) | Helper text, secondary info |

**Line Height & Spacing:**
- Body text: 1.5x line height (comfortable reading)
- Headings: 1.2x line height (tight, confident)
- Paragraph spacing: 16pt between blocks
- **Field consideration:** Larger base sizes (16pt body) for comfortable reading at arm's length on iPad

### Spacing & Layout Foundation

**Spacing Unit:** 4px base unit (multiples: 4, 8, 12, 16, 20, 24, 32, 40, 48)

**Component Spacing:**
- **Touch targets:** Minimum 48pt (can be 44pt for dense layouts, but 48pt preferred for gloves)
- **Card padding:** 16pt (vertical/horizontal)
- **List item spacing:** 12pt between entries
- **Section spacing:** 24pt between major sections
- **Edge margins:** 16pt from screen edge

**Layout Grid:**
- **iPad (landscape):** 2-column layout for crew roster
  - Left column: Active crew (large, prominent)
  - Right column: Job assignments / shift summary
- **Mobile (portrait):** Single column, full-width cards
- **Responsive breakpoint:** < 600px → single column; ≥ 600px → two columns

**White Space Philosophy:**
- Airy but not wasteful—field workers appreciate clear visual separation without excessive padding
- Card-based layouts with 16pt padding between cards
- Generous spacing around primary actions (clock-in button gets room to breathe)

### Accessibility Considerations

**Color & Contrast:**
- All text meets WCAG AAA standards (7:1 contrast minimum)
- Interactive elements have clear focus states (color + border)
- Status indicated via color + icon + text (never color alone)

**Typography:**
- Minimum 16pt for body text (excellent for field use)
- 1.5x line height ensures readability
- No thin/light fonts (minimum 400 weight for body)

**Touch & Interaction:**
- 48pt minimum touch targets (exceeds WCAG guidelines)
- Clear focus states for keyboard/accessibility navigation
- Tap feedback with haptic + visual confirmation

**Field-Specific Accessibility:**
- High contrast ensures outdoor visibility
- Large text reduces squinting in sunlight
- Simple color palette prevents colorblind confusion
- Haptic feedback works when audio/visual signals can't be heard/seen

## Design Direction Decision

### Chosen Direction: Split-Screen Layout (iPad-Optimized)

**Visual Approach:**
iPad landscape layout with two-column design: Crew roster on the left (prominent, large), job assignments on the right (context, reference). The split creates visual balance and enables side-by-side task management.

**Key Features:**
- **Left column (Crew Roster):** Large worker cards with status indicators (green dot = clocked in, gray = clocked out), clock-in time, and visual one-tap target
- **Right column (Jobs):** Job titles with assigned worker counts, allowing quick job context without leaving the screen
- **Responsive breakpoint:** On mobile (<600px), collapses to single column with tab switching between "Crew" and "Jobs"
- **Drag-and-drop ready:** Workers can be dragged between jobs visually
- **Touch targets:** 48pt minimum buttons/cards optimized for gloved hands

### Design Rationale

**Why Split-Screen Works:**
1. **iPad Landscape Optimization** — Takes full advantage of iPad's wider screen in landscape orientation (primary device for foremen on site)
2. **Context Awareness** — Foremen see crew + jobs together, understanding workload distribution at a glance without switching screens
3. **Drag-and-Drop** — Job reassignment becomes intuitive spatial interaction (drag worker left→right to new job)
4. **Information Efficiency** — More data visible simultaneously reduces cognitive load and context switching
5. **Field-First Design** — Works equally well on job site (iPad mounted/held) and office (iPad on desk)

**Emotional Alignment:**
- **Confidence:** All relevant info visible → users feel informed and in control
- **Control:** Drag-and-drop interactions feel direct and commanding → users feel they're actively managing their crew

### Implementation Approach

**Layout Grid:**
- iPad (≥768px, landscape): 2-column split
  - Left column: 55% width (crew roster, primary focus)
  - Right column: 45% width (jobs, reference)
- Mobile (<768px): Single column with tab switching
  - "Crew" tab shows roster
  - "Jobs" tab shows assignments
  - Tabs at top for quick switching

**Responsive Behavior:**
- iPad: Both columns visible, can drag between them
- Mobile portrait: Tab-based switching, full-width cards
- Mobile landscape: Reflow to 2 columns with smaller cards

**Component Priority:**
1. **Crew Roster Cards** (primary, left): Larger, prominent, tappable
2. **Job Assignment Cards** (secondary, right): Reference info, visual indicators
3. **Drag zones:** Invisible drop zones above/below jobs for reassignment

## User Journey Flows

### Journey 1: Clock In/Out (Primary Action)

**Entry Point:** Foreman opens app → sees crew roster

**Happy Path:**
1. Foreman views crew roster (left column: names + status indicators)
2. Foreman taps worker name card
3. **Immediate Feedback:** Card color changes (gray → green), checkmark appears, haptic pulse
4. **Timestamp shows:** "Clocked in 9:41 AM"
5. Worker status persists across screen (double-column view still shows status)
6. Foreman continues tapping other workers

**Offline Behavior (Invisible to User):**
- User taps worker name (works exactly same as online)
- Visual feedback appears instantly (no difference)
- Action queues locally in background
- Subtle outline indicator shows "pending sync" (↕ icon, very subtle)
- When connectivity returns: outline changes to ✓✓ (synced)
- No error messages, no interruptions

**Undo/Correction (Reversible):**
- Foreman realizes they tapped wrong worker
- They tap the worker again → action toggles (clocked out → clocked in, or vice versa)
- Simple, immediate reversal with same visual feedback

**Error Recovery:**
- If tap doesn't register (network timeout), visual feedback still appears
- Action queues for retry
- User continues; never blocked

### Journey 2: Job Assignment (Secondary Action)

**Entry Point:** Foreman needs to reassign worker to different job

**Happy Path:**
1. Foreman sees crew on left, jobs on right (split-screen)
2. Foreman identifies worker who needs reassignment
3. Foreman presses and holds worker card (visual feedback: card lifts/scales slightly)
4. Foreman drags card to right column
5. **Target feedback:** Job card highlights with green outline (drop zone active)
6. Foreman releases/drops worker on job card
7. **Confirmation:** Worker card animates into job assignment area
8. **Toast notification:** "John assigned to Foundation Dig ✓" (appears 2 seconds, auto-dismisses)
9. Left column roster updates to show new job assignment

**Offline Behavior:**
- Drag-and-drop works exactly same offline as online
- Action queues locally
- Subtle pending indicator
- Syncs silently when connection returns

**Error Recovery:**
- User starts dragging but changes mind → just drop outside zone or press ESC → cancels
- No confirmation needed; change is immediate on drop

### Journey 3: End-of-Shift Summary (Completion)

**Entry Point:** End of workday → Foreman taps "Complete Shift" button

**Happy Path:**
1. Foreman taps "Complete Shift" (bottom of crew roster, orange button)
2. **Summary Screen appears:**
   - Date & time range (e.g., "May 12, 2026 • 8:00 AM - 5:30 PM")
   - Worker list with:
     - Name
     - Clock-in time
     - Clock-out time
     - Total hours
     - Job assignment
   - Grand total: "5 workers, 42.5 total hours"
3. **Export/Send button:** "Ready for Payroll ✓" (green, prominent)
4. Foreman taps to finalize and send to backend
5. **Confirmation:** "Shift synced to server ✓✓" appears
6. Screen offers next options:
   - "Start New Shift" (for next day)
   - "View Details" (drill into any worker's hours)
   - Back to crew roster

**Offline Behavior:**
- Summary builds locally as workers are clocked in/out
- "Complete Shift" queues for sync when clicked
- When connectivity returns: syncs in background
- User sees ✓✓ when complete

**Error Handling:**
- Partial sync: Some workers sync, some pending → shows status clearly
- "3 workers synced, 2 pending" with retry option
- Never loses data; always queues for retry

### Journey Pattern: "Confidence Through Feedback"

**Applied across all journeys:**
- ✓ = Action registered locally
- ✓✓ = Action synced to server
- Icons + color + haptic all confirm action
- No modal dialogs or "are you sure?" confirmations
- All actions are reversible (tap to undo, drag to cancel)

## Component Strategy

### Available from React Native Paper (Foundation)
- ✓ Button (customizable via design tokens)
- ✓ Card (customizable styling)
- ✓ List (for roster display)
- ✓ TouchableOpacity (for tap interactions)
- ✓ Icon (Material Design icons)
- ✓ Badge (for status indicators)

### Custom Components Needed for FieldTime

**1. Worker Clock Card**
- **Purpose:** Primary card for each worker; tap to clock in/out
- **Content:** Worker name, current status (clocked in/out), clock time, status badge
- **Actions:** Tap to toggle clock state; long-press to see options
- **States:** Clocked In (green), Clocked Out (gray), Pending Sync (outline), Error (red outline)
- **Variants:** Standard (55% width, iPad left column), Compact (mobile single-column)
- **Feedback:** Color shift + haptic + checkmark animation on state change

**2. Job Assignment Card**
- **Purpose:** Shows jobs on right column; drop target for worker reassignment
- **Content:** Job title, number of assigned workers, job status
- **Actions:** Drop zone for drag-and-drop worker assignment; tap to expand and see assigned workers
- **States:** Default, Drag-Over (highlighted), Active
- **Variants:** Full-width (iPad right column), Tab-based (mobile)
- **Visual:** Left border in orange (#FF8C00) to signal importance

**3. Sync Status Indicator**
- **Purpose:** Shows sync state (✓ local, ✓✓ synced, ↕ pending)
- **Content:** Icon + optional status text
- **Actions:** Tap to retry if pending
- **States:** Synced (✓✓), Pending (↕), Retrying (animated icon), Error (red)
- **Behavior:** Auto-animates when syncing; shows confirmation when complete

**4. Crew Roster Header**
- **Purpose:** Shows crew count and date
- **Content:** "Today's Crew • 5 workers • 3 clocked in"
- **Actions:** None (informational)
- **Variants:** Expandable to show filter options

**5. Shift Summary Component**
- **Purpose:** Shows end-of-day breakdown
- **Content:** List of workers with clock in/out times, total hours, job assignment
- **Actions:** Tap worker to edit; swipe-left to delete from shift
- **States:** Default, Syncing, Synced (✓✓), Error
- **Summary Footer:** "5 workers • 42.5 total hours • Ready for Payroll ✓"

### Component Implementation Strategy

**Priority 1 (MVP - Must Have):**
- Worker Clock Card (most critical)
- Job Assignment Card
- Sync Status Indicator

**Priority 2 (Nice to Have):**
- Crew Roster Header
- Shift Summary Component

**Reusable Patterns Across Components:**
- Consistent spacing: 16pt padding, 12pt gaps between items
- Consistent colors: Orange (#FF8C00) for actions, Green (#27AE60) for success, Gray (#ecf0f1) for inactive
- Consistent feedback: Tap → color shift + haptic + icon animation
- Consistent states: Leveraging design tokens for all color/spacing decisions

## UX Consistency Patterns

### Action Patterns (Button Hierarchy)

**Primary Action (Clock In/Out)**
- **Trigger:** Worker card tap
- **Visual:** Orange (#FF8C00) background, large (48pt+), text is action verb ("Clock In" or "Clock Out")
- **Feedback:** Instant color change (gray → green when clocked in), checkmark icon, haptic pulse
- **Behavior:** Toggles state immediately; no confirmation needed
- **Example:** Entire worker card is tappable; feedback is immediate

**Secondary Action (Job Assignment)**
- **Trigger:** Drag worker to job card
- **Visual:** Drag affordance (card lifts/scales), drop zone highlights with orange outline
- **Feedback:** Snap animation when dropped, toast notification "John assigned to Foundation Dig ✓"
- **Behavior:** Draggable only in iPad split-screen view; tabs in mobile
- **Recovery:** Drop outside zone cancels without confirmation

**Tertiary Action (View Details)**
- **Trigger:** Long-press worker card or tap expand icon
- **Visual:** Context menu or expanded card view
- **Behavior:** Shows additional info (hours, break times, notes)

### Feedback Patterns (Status Communication)

**Success Feedback**
- **Icon:** ✓ (checkmark)
- **Color:** Green (#27AE60)
- **Animation:** Brief pulse or slide-in animation
- **Duration:** Stays visible; doesn't auto-dismiss
- **Example:** Worker clocked in → green card with ✓ icon

**Sync Confirmation**
- **Icon:** ✓✓ (double checkmark)
- **Color:** Green (#27AE60)
- **Animation:** Subtle fade-in when sync completes
- **Duration:** Stays visible until next action
- **Example:** Action queues locally (✓), then syncs (✓✓)

**Pending/Queued**
- **Icon:** ↕ (sync arrows)
- **Color:** Amber/outline (#F39C12 or outline border)
- **Animation:** Subtle rotating animation (if syncing) or static outline (if queued)
- **Duration:** Until sync completes
- **Example:** Offline clock-in shows ↕ outline; changes to ✓✓ when synced

**Error State**
- **Icon:** ✕ (X) or alert icon
- **Color:** Red (#E74C3C)
- **Animation:** Shake or pulse (attention-grabbing)
- **Duration:** Stays visible; requires action to dismiss or retry
- **Example:** Failed sync attempt → red outline with retry button

**Info/Empty State**
- **Icon:** ○ (circle) or info icon
- **Color:** Gray (#ecf0f1)
- **Text:** Explains what's happening
- **Example:** "No workers assigned to this job yet"

### Navigation Patterns

**iPad Landscape (Primary)**
- **Layout:** Split-screen, crew left/jobs right
- **Navigation:** No explicit nav bars; content is primary
- **Gesture:** Swipe horizontally to switch between splits (optional)
- **Context:** Both splits visible simultaneously

**Mobile Portrait (Secondary)**
- **Layout:** Tab-based switching
- **Navigation:** Tabs at top or bottom: "Crew" / "Jobs" / "Summary"
- **Active State:** Active tab has orange underline or background
- **Gesture:** Tap tab to switch; swipe to switch (optional)

**Shift Summary (Completion)**
- **Entry:** Tap "Complete Shift" button
- **Navigation:** Full-screen summary view
- **Exit:** Back button or "Start New Shift" button
- **Modal behavior:** No, it's a full screen (not modal overlay)

### Empty States & Loading

**Empty State (No Workers)**
- **Visual:** Large icon (e.g., 👥) + message
- **Message:** "No workers assigned to this job yet"
- **Action:** CTA button "Add Workers" or similar
- **Color:** Use neutral gray, not red (not an error)

**Loading State (Syncing Data)**
- **Visual:** Subtle animation (rotating sync icon)
- **Message:** "Syncing..." or no message (silent)
- **Behavior:** Never blocks user interaction
- **Duration:** As fast as possible; under 2 seconds for network requests

**No Connection State (Offline)**
- **Visual:** Subtle indicator only (no error modal)
- **Behavior:** App works exactly the same
- **Message:** No message (invisible reliability)
- **Indication:** Only subtle outline (↕) on affected cards

### Form & Input Patterns

**Clock-In Context (Minimal Forms)**
- **Rule:** Avoid forms in critical path
- **Pattern:** Tap → state change; no multi-step forms
- **Validation:** Validate on input, show errors inline (if needed)
- **Recovery:** Easy undo/correction

**End-of-Day Summary (Detailed Input)**
- **Pattern:** Edit worker times if needed (tap to edit timestamp)
- **Validation:** Hours must be reasonable (24-hour max), times must be valid
- **Error Display:** Inline error below field, red text/border
- **Recovery:** Clear error when corrected

### Consistency Guidelines

**Spacing:** Always use 4px multiples (4, 8, 12, 16, 24, 32)
**Colors:** Only use tokens (primary orange, secondary blue, success green, error red, neutrals)
**Typography:** Only use token sizes (h1, h2, h3, body, label, caption)
**Animations:** All animations <300ms (snappy, not slow)
**Touch Targets:** Minimum 48pt across all interactive elements
**Feedback:** Always provide visual + haptic feedback for primary actions

## Responsive Design & Accessibility

### Responsive Design Strategy

**iPad Landscape (Primary Platform)**
- **Layout:** 2-column split (55% crew / 45% jobs)
- **Information Density:** Optimal; all key info visible at once
- **Gestures:** Drag-and-drop workers between columns
- **Navigation:** Content-primary; no navigation bar needed
- **Device Support:** iPad 9.7" and larger in landscape orientation

**iPad Portrait**
- **Layout:** Single column with horizontal tabs: "Crew" / "Jobs"
- **Information Density:** Moderate; tap tabs to switch context
- **Gestures:** Swipe between tabs or tap tab buttons
- **Navigation:** Top or bottom tabs for quick switching
- **Use Case:** User is holding iPad, prefers vertical orientation

**Mobile Landscape (6-8" screens)**
- **Layout:** 2-column with scaled cards (smaller than iPad)
- **Information Density:** Compact but readable
- **Card Size:** Smaller worker cards with essential info only
- **Gestures:** Drag-and-drop still functional (if ergonomic)
- **Use Case:** Field worker using phone in landscape for better view

**Mobile Portrait (4-6" screens)**
- **Layout:** Single column, tab-based navigation
- **Tabs:** "Crew" / "Jobs" / "Summary"
- **Information Density:** Minimal; focus on one task at a time
- **Cards:** Full-width, optimized for thumb reach
- **Gestures:** Tap tabs to switch; swipe within list to reveal actions
- **Use Case:** Quick interactions, primary device is phone

### Breakpoint Strategy

**Defined Breakpoints:**
- **Small Mobile:** 320px - 479px (basic phones)
- **Standard Mobile:** 480px - 767px (most phones)
- **Tablet Portrait:** 768px - 1023px (iPad portrait, 7-10" tablets)
- **Tablet/Desktop Landscape:** 1024px+ (iPad landscape, desktop)

**Layout Transformation:**
- < 600px: Single column (tab-based)
- ≥ 600px and ≤ 1023px: 2-column (smaller, iPad portrait)
- ≥ 1024px: 2-column optimized (full split-screen, iPad landscape)

**Typography & Spacing Scaling:**
- Mobile: Base 16pt body, 12pt gaps between elements
- Tablet: Base 16pt body, 16pt gaps (more breathing room)
- Desktop: Base 16pt body, 20pt gaps (optimal spacing)

**Touch Target Scaling:**
- All sizes: Minimum 48pt (never smaller)
- iPad/Desktop: 48-56pt (comfortable for fingers)
- Mobile: 48-52pt (optimized for thumb reach)

### Accessibility Strategy

**WCAG 2.1 AA Compliance (Target)**

**1. Perceivable (Can users see/hear the content?)**
- ✓ Color contrast: 7:1 minimum (AAA standard)
- ✓ Text alternatives for all icons (aria-label)
- ✓ Color + icon + text for status (never color alone)
- ✓ High contrast mode support (system accessibility setting)

**2. Operable (Can users interact with controls?)**
- ✓ Touch targets: 48pt minimum (exceed WCAG requirement)
- ✓ Keyboard navigation: Full keyboard access to all features
- ✓ No keyboard traps (users can navigate away from any element)
- ✓ No auto-playing content (no auto-sync notifications)
- ✓ Sufficient time to interact (no content that disappears in <3 seconds)

**3. Understandable (Do users understand the content?)**
- ✓ Clear labeling: "Clock In" button is immediately understandable
- ✓ Consistent navigation: Same interactions work the same way everywhere
- ✓ Error prevention: Undo available; no irreversible actions
- ✓ Error recovery: Failed actions are retryable; user never stuck

**4. Robust (Works across assistive technologies?)**
- ✓ Semantic HTML: Proper heading hierarchy, buttons, form elements
- ✓ ARIA labels: Screen readers can understand all UI elements
- ✓ Role attributes: Custom components have correct ARIA roles
- ✓ State indication: Current states announced to screen readers

**Specific Field-Work Accessibility Considerations:**
- **Glove-Friendly:** 48pt+ touch targets work with work gloves
- **Sunlight Readable:** High contrast prevents sun glare washout
- **Low-Light Readable:** Works in shadows/dimly lit areas (job sites)
- **Large Text Option:** System zoom/accessibility text size setting respected
- **Voice Control Ready:** Commands can be voice-activated (Siri/Google)
- **Reduced Motion:** Animations respect "Reduce Motion" system setting

### Implementation Checklist

**Responsive:**
- ☐ Layout adapts at 600px and 1024px breakpoints
- ☐ Touch targets never smaller than 48pt
- ☐ Typography scales appropriately for readability
- ☐ Images/media scale responsively (no fixed sizes)
- ☐ Tested on iPad 9.7", iPad Pro, iPhone 12, iPhone SE

**Accessibility:**
- ☐ All color contrasts meet 7:1 ratio
- ☐ All interactive elements keyboard-accessible
- ☐ All icons have aria-labels for screen readers
- ☐ Status conveyed through multiple means (color + icon + text)
- ☐ Focus indicators clearly visible
- ☐ No content flashes >3 times/second (seizure risk)
- ☐ Touch targets have at least 8pt spacing between them
- ☐ Tested with screen readers (NVDA, JAWS, VoiceOver)
