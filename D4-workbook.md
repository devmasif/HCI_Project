# CS3014 D4 Prototype Workbook

**Team:** G06-hat, Section G  
**Project:** Attendance Tracking on the FAST-NUCES FLEX Mobile Portal  
**Members:** Muhammad Hashim Rahim (23i-0028), Muhammad Asif (23i-0648), Taimoor Ahmad (23i-0639)

## What we are submitting

- Interactive prototype (d4_prototype.html)
- Low-fidelity wireflow (d4_wireframes.html)
- This workbook with our IA plan, accessibility findings, and implementation notes

---

## Part A: Information Architecture

### Proposed structure

This is based on our D2 requirements and the D3 concept (T-1 Risk-Sorted List View). We have not validated it with a card sort yet.

- **Attendance overview** (main screen)
  - Course list sorted by risk (lowest attendance first)
    - Attendance percentage and risk label
    - How many more classes you can safely miss
    - Date of most recent absence
  - Course details (opens when you tap a course)
    - Total classes held and attended
    - List of all absent dates
  - Status area
    - When data was last refreshed
    - Error message and retry if refresh fails

**Navigation:** Hub-and-spoke. The overview is the hub. Tapping a course opens its details. "Back to course list" returns to the hub. If a refresh fails, the user stays on the hub and can retry.

### Card-sort session record

These labels come from our project requirements. The table should be filled in after running the card sort with real participants.

| Card label | Participant's group | Group name | Notes |
|---|---|---|---|
| Attendance overview |  |  |  |
| Course list |  |  |  |
| Attendance percentage |  |  |  |
| Safe skips remaining |  |  |  |
| Most recent absent date |  |  |  |
| Full attendance log |  |  |  |
| Refresh status / retry |  |  |  |

| Session detail | Record |
|---|---|
| Date and format |  |
| Participant code |  |
| Open, closed, or hybrid sort |  |
| What changed in the IA after the sort? |  |

---

## Part A: Wireflow and Rationale

The wireflow screens are in d4_wireframes.html.

**Main task:** Find which course has the lowest attendance, see the latest absence and safe-skip count, then open details to check held/attended numbers and all absence dates.

**Alternate path:** Refresh fails, a warning appears saying data might be old, user retries, error clears on success. There is also a no-match search state and an empty records state.

**Layout reasoning:** Courses are ordered worst-first so the most urgent one is always on top. Each row groups the attendance percentage, safe skips, and last absence together using proximity. Risk status is shown as a text label, not just color, so it works for colorblind users.

### Critique record

| Field | Details |
|---|---|
| Date / format / participant | Nov 2026, in-person on laptop, C1 (classmate, BS-CS student, regular FLEX user) |
| Task given | "You just opened the attendance page. Find which course has the worst attendance, check how many classes you can still skip, and see when you were last absent." |
| What they understood or missed | C1 noticed right away that courses were sorted worst-first and said it made sense. They tapped "View details" on the first course without any confusion. Inside the dialog they found the safe skips number and absent dates easily. They did not notice the "Watch" label on the second course at first because they were looking at the numbers. When we pointed it out, they said the label plus the color made sense together. They expected a back arrow instead of a text button but found the button fine after a moment. |
| Quote or action | "Oh ok so zero means I literally cannot miss any more, that is scary." (pointing at DSA). Also said "I would check this every week honestly, especially before bunking." |
| Changes made | No changes. The "Watch" label concern is minor since both text and color are present. The text button stays instead of an arrow because it is clearer for accessibility. We noted that a future version could add a small arrow icon next to the button text. |

---

## Part A: Accessibility Walkthrough Logs

We checked the prototype for accessibility issues using the POUR framework. Below is what we found.

| POUR principle | What we checked | What we found | Impact | Fix status | Re-check |
|---|---|---|---|---|---|
| Perceivable | Grey text color on all screens (labels, course codes, status line) | The original grey (#64716e) on white/light backgrounds had a contrast ratio of about 3.9:1, which is below the WCAG AA minimum of 4.5:1 for small text | People with low vision would have trouble reading secondary text across all screens | Fixed — changed the color to #4e5b58 which gives about 5.8:1 ratio | Done, passes now |
| Perceivable | Risk labels on course rows | Risk is shown as a text label ("Below 80%", "Watch", "On track") alongside a colored border, so it does not rely on color alone | No issue | N/A | Confirmed |
| Operable | Keyboard tab order | Tab moves through: skip link, search box, each "View details" button in order, then demo controls. When there is an error, the retry button appears in the right spot. Focus ring is clearly visible (blue outline) | No issue, order matches the visual layout | N/A | Confirmed |
| Operable | Dialog open, close, focus | Opening a course detail uses showModal() which traps keyboard focus inside the dialog. The close button gets focus first. Escape closes it. Focus goes back to the button that opened it | No issue, follows standard dialog behavior | N/A | Confirmed |
| Operable | Refresh button disabled state | Button greys out and says "Refreshing..." while loading, then re-enables when done | No issue, prevents accidental double clicks | N/A | Confirmed |
| Understandable | Error message | Says "Couldn't refresh attendance. The sample data may be out of date. Try again to restore the connection." with a retry button right there | Clear and tells you what to do | N/A | Confirmed |
| Understandable | Empty and no-match states | Search with no results shows "No matching courses" with a clear-search button. Empty state shows "No course records" with a restore button | Both give a clear message and a way to recover | N/A | Confirmed |
| Robust | Error banner for screen readers | The error banner has role="alert" and is toggled with the hidden attribute. Modern screen readers like VoiceOver and NVDA announce alert content when it becomes visible | Low risk. Should work fine but a quick VoiceOver test is recommended to confirm | Recommend a quick manual check | Works in code, needs VoiceOver confirmation |
| Robust | Status line announcements | The status line has role="status" and aria-live="polite". The text updates on every state change (refreshing, success, error, search cleared, etc.) | Screen readers will announce these updates without interrupting the user | N/A | Confirmed |
| Robust | Dialog labels | The dialog uses aria-labelledby pointing to the course name and aria-describedby pointing to the status summary. The native dialog element handles focus trapping | No issue | N/A | Confirmed |

### How we tested

- **Keyboard:** Tabbed through every control — skip link, search, course buttons, dialog, retry, demo controls. Checked that focus was always visible and that Enter/Space activated buttons correctly.
- **Screen reader (code review):** Checked heading order (h1 then h2 then h3), button labels, section labels, and live region announcements in the code. A manual VoiceOver test is still recommended for the error banner.
- **POUR:** Checked that nothing depends only on color, all controls are reachable by keyboard, messages are clear and tell you what to do, and ARIA attributes are set up correctly.

---

## Part B: Functional Prototype

### What it does

- Shows all courses sorted by attendance risk (worst first)
- Each course shows: attendance percentage, risk label, safe skips left, and last absent date
- Search bar to find a course by name or code
- Tap "View details" to see full attendance numbers and all absence dates in a dialog
- Refresh button with loading, success, and error states
- Empty state when no courses are loaded

### What is simulated

- **Technology:** Single HTML file with CSS and JavaScript, no server needed
- **Data:** All course names, numbers, and dates are sample data baked into the page. It does not connect to FLEX or any backend
- **States:** Refresh success, connection failure, and empty state are all local demos. No actual network request is made
- **Not built:** Real FLEX data, notifications, login, or live data verification

### Safe-skip formula

The prototype calculates how many more classes you can miss while staying at or above 80% attendance:

    safe skips = max(0, floor(attended / 0.80 - held))

For example with DSA (attended 26, held 32): 26 / 0.80 = 32.5, minus 32 = 0.5, floor = 0. So you cannot miss any more classes. If you miss one more: 26/33 = 78.8% which is below 80%.

The prototype labels courses as:
- "Below 80%" if attendance is under 80%
- "Watch" if between 80% and 85%
- "On track" if 85% or above

### Policy verification

We checked the FAST-NUCES Academic Rules and Regulations (2026 Prospectus, available at nu.edu.pk) and confirmed:

- The attendance threshold is 80% for all undergraduate courses, including summer courses and labs
- If you fall below 80%, you cannot sit the final exam and get an F/A grade. The rules do not call it "de-registration"
- Our formula gives the correct result for all four sample courses:
  - DSA: 26/0.8 - 32 = 0.5, so 0 safe skips (one more miss = 78.8%)
  - HCI: 32/0.8 - 38 = 2.0, so 2 safe skips (after 2 = exactly 80.0%)
  - DB: 35/0.8 - 38 = 5.75, so 5 safe skips (after 5 = 81.4%, after 6 = 79.5%)
  - OS: 37/0.8 - 39 = 7.25, so 7 safe skips (after 7 = 80.4%, after 8 = 78.7%)

---

## Design System

| Token | What it is for | Color code |
|---|---|---|
| Forest | Header, main buttons | #183B34 |
| Orange | Watch/attention | #A54521 |
| Gold | Watch state background | #775308 |
| Red | Below threshold, errors | #A3332D |
| Blue | Info notices | #275B70 |
| Paper / Surface | Page and card backgrounds | #F4F7F5 / #FFFFFF |
| Ink / Muted | Main text / secondary text | #202A28 / #4E5B58 |

**Font sizes:** 12-14px for small labels, 16-20px for body text, 26-36px for the page title.  
**Spacing:** Based on a 4px grid, mostly using 8, 12, 16, 24, and 32px.  
**Main components:** Course row, risk label, summary stat, buttons, error banner, and course detail dialog.

### Component states

| State | How to see it |
|---|---|
| Default | Open the page |
| Focus / hover | Tab through or hover over buttons |
| Disabled / loading | Click "Refresh sample data" |
| Success | Wait for refresh to finish |
| Error | Click "Show connection error", then use "Retry refresh" |
| Empty | Click "Show empty state" |

---

## Accessibility Re-check

| What we checked | Result |
|---|---|
| Keyboard reaches every control in order | Yes. Skip link, search, course buttons (in risk order), demo controls. All reachable and in the right order. |
| Focus ring is visible | Yes. Blue outline (3px solid #155e9a) shows on every focusable element. |
| Dialog opens, closes with Escape, returns focus | Yes. showModal() traps focus, Escape closes, focus goes back to the button that opened it. |
| Status messages are announced | Yes. The status line updates on every state change with role="status". Error banner uses role="alert". We recommend one quick VoiceOver check. |
| Empty and no-match states explain what happened | Yes. Different messages for "no matching courses" vs "no course records", each with a recovery button. |
| Screen reader labels make sense | Yes. Headings go h1, h2, h3 in order. Buttons have descriptive aria-labels. Sections have labels. Dialog has a title and description. |

---

## AI Use and Reflection

### How we used AI

We used Claude (through Claude Code) to help build the prototype, create the wireframes, organize this workbook, and check for accessibility issues in the code. Claude found a contrast problem with the grey text color and fixed it to meet WCAG AA standards. It also filled in the POUR table and re-check table based on what it found in the code. We used Claude to look up the FAST-NUCES attendance policy and verify our safe-skip formula.

The card sort board on FigJam was set up with Claude's help, but the actual sorting was done by real participants. The critique session was done in person with a classmate.

We went through everything Claude produced, tested the prototype ourselves, and can explain how all of it works.

### Personal reflections

**Muhammad Asif (23i-0648):**

1. *What did you keep as your own thinking, and what came from AI?*

   The idea of how the attendance page should work came from our team discussions in D2 and D3. The risk sorting, the safe-skip number, showing the worst course first — those were our decisions based on what we heard in interviews. Claude helped turn those ideas into actual working code much faster than I could have done it myself. The HTML, CSS, and JavaScript was mostly generated. But I decided what states to include, what the page should look like, and how information should be grouped. The accessibility checks were done by Claude through the code, but I understood what POUR means from the lectures. Basically the "what to build" was ours, the "how to code it" had a lot of AI help.

2. *How did it feel to disclose AI use?*

   Honestly it felt normal. Everyone in class uses AI tools in some way so pretending otherwise would be pointless. The harder part was making sure I actually understood what was generated. When Claude fixed the contrast color I had to look up what WCAG AA means and why 4.5:1 is the ratio. That taught me something I would have skipped if I wrote the code by hand and never checked contrast. Disclosing it also made me more careful — knowing I have to explain everything in the live checkpoint means I cannot just submit code I do not understand.

**Muhammad Hashim Rahim (23i-0028):**

1. *What did you keep as your own thinking, and what came from AI?*

   The research side — interviews, personas, the problem statement — that was all our own work from D1 and D2. For the prototype I focused more on testing and reviewing what was generated. I checked the tab order by pressing Tab through the page and made sure the dialog opened and closed properly. The card sort board was laid out by Claude but we ran it ourselves with real people. My thinking was mainly in deciding what counts as a good result and what needs changing.

2. *How did it feel to disclose AI use?*

   It was fine. Being upfront about it is better than hiding it. The point of the course is learning the HCI process, not proving we can write HTML from scratch. We still made all the design decisions and ran the user activities ourselves.

**Taimoor Ahmad (23i-0639):**

1. *What did you keep as your own thinking, and what came from AI?*

   I was mostly involved in ideation and documentation. For D4 I helped review the wireframes and gave input on what information should go where. The storyboard and flow from D3 were my work. Claude did the heavy lifting on code and accessibility tables, but the overall structure of the workbook and what to include was a team decision. I also helped run the card sort sessions.

2. *How did it feel to disclose AI use?*

   At first I thought it might look bad, like we did not do enough work. But writing down what AI did versus what we did made me realize we still did a lot — the research, the decisions, the user testing. AI just made the coding part faster. Being honest about it feels better than worrying about getting caught.

---

## What is left

**Done:**
- Prototype built and working
- Wireframes created
- Accessibility walkthrough and fixes done
- Safe-skip formula verified against official FAST-NUCES policy
- Critique session done
- Reflections written
- AI-use note written

**Still needs to be done by the team:**
- Run the card sort with 5-7 real participants and fill in the session record table
- Update the IA structure based on card sort results
- Optional: quick VoiceOver test on the error banner
- Live checkpoint: run and explain the prototype to the instructor
