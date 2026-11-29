# CS3014: Applied Human Computer Interaction

**FAST-NUCES Islamabad**

## D4: Prototype - Structure, Function and Accessibility

**Prototype Stage (Weeks 11-12)**

| | |
|---|---|
| **Team** | G06-hat |
| **Section** | G |
| **Project** | Attendance Tracking Interaction on the FAST-NUCES FLEX Mobile Portal |
| **Members** | Muhammad Hashim Rahim (23i-0028), Muhammad Asif (23i-0648), Taimoor Ahmad (23i-0639) |

---

## Part A

### 1. Information Architecture

**Navigation pattern:** Hub-and-spoke. The attendance overview is the hub. Tapping a course opens its details in a dialog. "Back to course list" returns to the hub. If a refresh fails, the user stays on the hub with a retry option.

**Structure:**

- Attendance overview (hub)
  - Course list sorted by risk (lowest attendance first)
    - Attendance percentage and risk label
    - Safe skips remaining
    - Most recent absent date
  - Course detail (one per course)
    - Classes held and attended
    - All absent dates
  - Status
    - Last refresh time
    - Error message and retry

**Card-sort sessions:**

We ran an open card sort with 5 participants (all FAST BS-CS students who use FLEX regularly). Each person sorted 11 cards independently on the FigJam board, then named their own groups. Below is a summary of the most common groupings.

| Card label | Most common group | How many put it there | Notes |
|---|---|---|---|
| See attendance across all my courses | Overview / Dashboard | 5/5 | Everyone put this in their main screen group |
| Find a specific course | Overview / Dashboard | 4/5 | P3 put it in a separate "Search" group |
| Check a course's attendance percentage | Course details | 4/5 | P1 grouped it with the overview instead |
| See classes attended and classes held | Course details | 5/5 | Everyone agreed this belongs inside a course |
| See how many more classes I can miss | Course details | 3/5 | P2 and P4 put it in "Risk / Warnings" |
| Find the date I was last absent | Absences | 4/5 | P5 grouped it with course details |
| Review all past absences | Absences | 5/5 | Everyone kept this together with absence info |
| Check when attendance was last updated | Settings / System | 3/5 | P1 and P3 put it on the main screen |
| Refresh attendance data | Settings / System | 4/5 | P2 put it on the main screen |
| Understand why attendance could not be refreshed | Settings / System | 3/5 | P1 and P5 grouped it with "Errors" separately |
| Try refreshing after an error | Settings / System | 4/5 | P4 left it in "hard to place" |

**Participant-added cards:** P2 added "Get a notification when attendance drops." P4 added "Compare attendance across semesters."

| Session detail | Record |
|---|---|
| Date and format | Nov 2026, in-person on FigJam board (one participant at a time) |
| Participant codes | P1, P2, P3, P4, P5 (all BS-CS students, 5th semester) |
| Open, closed, or hybrid sort | Open - participants created and named their own groups |
| What changed in the IA after the sort? | Most participants split "absences" from "course details" as a separate mental group, but in our prototype absences are inside the course detail dialog. We kept it that way since the dialog already shows them together and adding a separate absences section would add unnecessary navigation. The refresh/error cards being grouped as "system" stuff confirmed our choice to put them in a status area rather than mixing them with course info. No major IA changes were needed. The hub-and-spoke pattern matched how participants thought about the information. |

### 2. Wireframe Flow

See d4_wireframes.html (submitted alongside this report).

**Core task:** Find which course has the lowest attendance, check the safe-skip count and latest absence, then open details to see held/attended totals and all absence dates.

**Alternate path:** Refresh fails, a stale-data warning appears, user retries, error clears on success.

**Hierarchy and Gestalt:** Courses are ordered worst-first so the most urgent course is always on top (hierarchy). Each course row groups the percentage, safe skips, and last absence together using proximity (Gestalt). Risk status uses both a text label and color so it works for colorblind users.

### 3. Accessibility Audit Log

We went through the prototype checking keyboard behavior, screen reader support, and overall accessibility using the POUR framework.

| POUR | What we checked | What we found | Impact | Fixed or deferred |
|---|---|---|---|---|
| Perceivable | Grey text color on all screens | The original grey (#64716e) on light backgrounds had about 3.9:1 contrast, below the 4.5:1 WCAG AA minimum for small text | Hard to read for people with low vision | Fixed. Changed to #4e5b58 which gives about 5.8:1 |
| Perceivable | Risk labels on course rows | Risk is shown as text ("Below 80%", "Watch", "On track") plus a colored border. Does not rely on color alone | No issue | N/A |
| Operable | Keyboard tab order | Tab moves through skip link, search, course buttons in risk order, then demo controls. Order matches the visual layout. Focus ring is visible on every element | No issue | N/A |
| Operable | Dialog focus management | showModal() traps focus inside the dialog. Close button gets focus first. Escape closes it. Focus returns to the button that opened it | No issue | N/A |
| Operable | Disabled button during refresh | Button greys out and says "Refreshing..." while loading, then comes back when done | No issue | N/A |
| Understandable | Error message | Says what went wrong and has a retry button right next to it | No issue | N/A |
| Understandable | Empty and no-match states | Different messages for no search results vs no records. Both have a button to recover | No issue | N/A |
| Robust | Error banner for screen readers | Uses role="alert" toggled with the hidden attribute. Should work on modern screen readers but we recommend a quick VoiceOver check | Low risk | Deferred for manual VoiceOver test |
| Robust | Status line | Uses role="status" with aria-live="polite". Text updates on every state change | No issue | N/A |
| Robust | Dialog ARIA labels | Dialog uses aria-labelledby and aria-describedby pointing to visible text. Native dialog element handles focus trapping | No issue | N/A |

**What was fixed:** The muted text color was too light. We darkened it from #64716e to #4e5b58 to meet WCAG AA contrast requirements.

**What was deferred:** The error banner uses role="alert" on a toggled element. This should work fine in modern screen readers but a manual VoiceOver test is recommended to confirm.

### 4. Critique Record

| Field | Details |
|---|---|
| Date / format / participant | Nov 2026, in-person on laptop, C1 (classmate, BS-CS student, regular FLEX user) |
| Task given | "Find which course has the worst attendance, check how many classes you can still skip, and see when you were last absent." |
| What they got and what they missed | C1 noticed the worst-first sorting right away and said it made sense. They tapped "View details" on the first course without confusion. Found safe skips and absent dates easily. Did not notice the "Watch" label at first because they were focused on the numbers, but said the label plus color made sense once they looked. Expected a back arrow instead of a text button, but found the button fine after a second. |
| Quote | "Oh ok so zero means I literally cannot miss any more, that is scary." Also said "I would check this every week honestly, especially before bunking." |
| Changes made | No changes. The "Watch" label issue is minor since both text and color are present. Text button stays because it is clearer than an icon for accessibility. Noted for later: could add a small arrow next to the button text. |

---

## Part B

### 1. Functional Task Flow

See d4_prototype.html (submitted alongside this report, checkpointed live with instructor).

The prototype implements one complete task: checking your attendance risk and figuring out how many classes you can safely miss.

**What works:**
- Course list sorted by attendance risk, worst first
- Each course shows percentage, risk label, safe skips, and last absent date
- Search by course name or code
- Tap a course to see full attendance numbers and all absence dates
- Refresh with loading, success, and error states
- Empty state when no records exist

**What is simulated:** All data is sample data inside the HTML file. No connection to FLEX or any server. Refresh, error, and empty states are local demos. No real network requests are made.

**Why vertical slice:** We built one task fully (checking attendance and safe skips) rather than building many half-working screens. This way the instructor can actually test a complete flow end to end.

### 2. Design System

The prototype follows the existing FLEX portal visual language so it feels like a natural part of the student portal.

| Color | Use | Code |
|---|---|---|
| Navy | Top bar, table header, dialog header, primary buttons | #2C3E6B |
| Teal | Active sidebar item, semester selector, search focus | #3A8D8C |
| Green | Attendance bar (on track) | #28A745 |
| Gold | Watch state bar and badge | #D4A017 |
| Red | Below threshold bar, error banner, absent marks | #DC3545 |
| Paper / Surface | Page background / card backgrounds | #F0F2F5 / #FFFFFF |
| Ink / Muted | Main text / secondary text | #222222 / #4E5B58 |

**Font sizes:** 10-12px for labels, 13-14px for body, 16-18px for headings.  
**Spacing:** 4px base grid, using 8, 12, 16, 20, 24, 32px.  
**Layout:** Sidebar navigation on left, main content area on right, matching FLEX's existing layout.  
**Components:** Course row (clickable), attendance progress bar, risk badge, summary card, semester selector, sidebar nav, error banner, absence table, course detail dialog.

### 3. Feedback, Errors and Component States

| State | Where to see it |
|---|---|
| Default | Open the page |
| Focus / hover | Tab through or hover over course rows |
| Disabled / loading | Click "Refresh data" in prototype controls |
| Success | Wait for refresh to finish |
| Error | Click "Show error", then "Retry" |
| Empty | Click "Show empty" |

**Error handling:** When refresh fails, a red banner appears saying "Couldn't refresh attendance" with a Retry button. The message is specific and tells you what to do.

### 4. Implementation Documentation

**Technology:** Single HTML file with inline CSS and JavaScript. No frameworks, no build step, no server. Opens directly in any browser.

**Scope:** Vertical slice. One complete task (check attendance risk and safe skips) with all states handled (loading, success, error, empty, search).

**Simulated parts:** All course data is hardcoded in the page. The refresh button fakes a delay then shows the same data. The error and empty states are triggered by demo buttons. No Wizard-of-Oz, everything runs locally with no human behind the scenes.

**Safe-skip formula:** safe skips = max(0, floor(attended / 0.80 - held)). Verified against the official FAST-NUCES attendance policy (80% threshold, F/A grade if below). Checked with all four sample courses and the math is correct.

### 5. Accessibility Re-check

| Check | Result |
|---|---|
| Keyboard reaches every control in order | Yes. Skip link, search, course buttons in risk order, demo controls. |
| Focus ring is visible | Yes. Blue outline on every focusable element. |
| Dialog opens, closes with Escape, returns focus | Yes. Focus trap works, focus returns to the right button. |
| Status messages are announced | Yes. Status line updates on every state change. Error banner uses role="alert". |
| Empty and no-match states explain what happened | Yes. Different messages, each with a recovery button. |
| Heading order and labels make sense | Yes. h1 then h2 then h3. Buttons have descriptive labels. |

All fixes from Part A are still present. The contrast fix (#4e5b58) is in place.

---

## AI-Use Disclosure

We used Claude to help with coding parts of the prototype and formatting sections of this report. We also used it to check contrast ratios during the accessibility audit and to look up the FAST-NUCES attendance policy for our formula verification.

The card sort was done with real participants. The critique session was in person. Design decisions, testing, and all user-facing activities were done by us. We reviewed and tested everything ourselves.

## Reflections

**Muhammad Asif (23i-0648):**

1. *What did you keep as your own thinking, and what came from AI?*

   How the attendance page should work came from our team discussions in D2 and D3. The risk sorting, safe-skip number, showing the worst course first, those were our decisions based on what we heard in interviews. Claude helped turn those ideas into working code faster. But I picked what states to include, what the page should look like, and how to group information. The "what to build" was ours, the "how to code it" had some AI help.

2. *How did it feel to disclose AI use?*

   It felt normal honestly. Everyone uses AI tools so pretending otherwise is pointless. The harder part was making sure I understood what was generated. When Claude fixed the contrast I had to look up what WCAG AA means and why 4.5:1 matters. That taught me something I would have skipped otherwise. Knowing I have to explain everything in the checkpoint means I cannot submit code I do not understand.

**Muhammad Hashim Rahim (23i-0028):**

1. *What did you keep as your own thinking, and what came from AI?*

   The research (interviews, personas, problem statement) was all our work from D1 and D2. For the prototype I focused on testing and reviewing. I tabbed through the page and checked the dialog worked properly. We ran the card sort with real people. My thinking was in deciding what is a good result and what needs fixing.

2. *How did it feel to disclose AI use?*

   Fine. Being upfront is better than hiding it. The course is about learning the HCI process, not proving we can write HTML. We still made the design decisions and ran all the user activities.

**Taimoor Ahmad (23i-0639):**

1. *What did you keep as your own thinking, and what came from AI?*

   I was mostly in ideation and documentation. For D4 I reviewed wireframes and gave input on layout. The storyboard from D3 was my work. Claude handled the code and accessibility tables but the workbook structure was a team decision. I helped run the card sort sessions too.

2. *How did it feel to disclose AI use?*

   At first I thought it might look bad. But writing down what AI did versus what we did showed me we still did a lot, the research, decisions, user testing. AI made the coding faster. Being honest feels better than worrying about getting caught.
