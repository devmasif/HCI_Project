# G06-HAT · D6 Part A

**Project:** Attendance Tracking on the FAST-NUCES FLEX Mobile Portal  
**Artifact:** [Revised prototype](d6_prototype.html)  
**Status:** The team reports that it discussed and affirmed the responsible-design analysis on 2026-11-29 and verified the prototype data and media as synthetic. Reviewer names and accessibility device/version details were not recorded.

## 1. Revised prototype

The prototype is based on the D4 build and responds to D5B’s findings. It uses hard-coded demonstration records and has no FLEX connection. Course cards are ordered from lowest attendance upward; selecting a card opens its absence history.

## 2. Iteration log

| Change | D5B finding and evidence | What changed in the prototype | Implementation check |
|---|---|---|---|
| Show the most recent absence inline | **ISS-02 / DED-01; D2 R1.** Participants had to open course details to find the date; P1 described the extra step. | Each course card shows the most recent date from that course’s sample absence list. | Confirmed in the desktop Chrome view; participant follow-up remains open. |
| Give each course control a useful accessible name | **ISS-01 / DED-02.** P5 using TalkBack heard a generic action and needed a prompt to identify the course information. | The interactive course row’s accessible name includes course code/name, attendance percentage, risk, absences used and remaining, and last absence. | Chromium accessibility snapshot exposes the full name; team reports TalkBack/VoiceOver verification passed, but device/version details were not recorded. |
| Clarify zero remaining absences | **ISS-03.** D5 observed hesitation and concern about what a zero meant. | Cards show absences used versus the 6-absence limit, and state when all allowed absences have been used. | Policy-limit wording confirmed in Chromium; comprehension follow-up remains open. |
| Explain dialog relationship and orient focus | **ISS-04.** The dialog initially announced its close control before the course context. | Course rows declare a dialog relationship; opening details focuses the course title; closing returns focus to the opener. | Automated Chromium check confirmed title focus on open and focus returned to the row after Escape; full keyboard and screen-reader verification remains open. |
| Show refresh recency and honest data source | **ISS-05.** Participants could not tell how current cached values were after a refresh error. | The error and status messages report the last *simulated* refresh and explicitly say sample data remain and no live FLEX data are available. | Simulated error message and timestamp confirmed in desktop Chrome; no real cache or network was tested. |
| Remove fixed-list search and give course risk more room | **ISS-06.** Search was unnecessary screen debt for the fixed four-course semester list. | Removed the search input. Reworked the hierarchy around summary counts, a lowest-attendance priority panel, and responsive course cards ordered by attendance. | A 320px Chromium viewport exposed horizontal overflow from the body minimum width; removing that minimum fixed it. Rechecked at 320, 375, 390, 768 and 1280 CSS-pixel widths with no horizontal overflow; this is viewport emulation, not a physical-device check. |
| Strengthen the warning badge boundary | **ISS-07.** D5 measured the watch badge boundary/background contrast at approximately 2.8:1 against white. | Added a darker border to the watch badge while retaining its text label and warm background. | Chromium re-render confirmed the 1px border; calculated contrast is 4.59:1 for border/background and 6.99:1 for text/background. |
| Avoid exposing a named identity in a sample-data demo | **D5B ISS-05 (transparency); Part A privacy review.** Extending D5’s concern that users may mistake displayed records for current account data, the personal greeting made a demo account look more identifiable than necessary. This privacy implication is an inference from that finding. | Replaced the named greeting and matching initials with generic “Student view”/“ST”; the page and refresh states label the data as a demo. | Source text checked; confirm all screenshots/recordings and sample records are synthetic before sharing. |
| Handle an already-below-threshold priority course honestly | **ISS-03.** The zero-skip finding shows that threshold wording affects interpretation; a “remaining before falling below” message is misleading once already below. | Priority panel now states that the course is already below 80% and directs the student to official FLEX records and course policy. | Conditional message is present; browser verification still needed. |
| Align sample totals with the confirmed 3-credit schedule | **Team policy clarification, not a D5B finding:** the team states that these 3-credit courses have two 1.5-hour meetings per week for 16 weeks, a 32-meeting semester, an 80% minimum, and at most six absences. | All four synthetic course records now use 32 meetings. Attended counts match their absence-date lists; the UI shows the total allowance and absences used rather than projecting classes beyond the semester. | Chromium confirmed 26/32, 26/32, 29/32, and 30/32 attendance; 6/6, 6/6, 3/6, and 2/6 absences used; corresponding remaining allowances of 0, 0, 3, and 4; priority message and six-row dialog history. No horizontal overflow at a 320 CSS-pixel viewport. |

## 3. Responsible-design impact analysis

**Scope reviewed:** the attendance overview, attendance percentage and 80% absence allowance, inline absence dates and course details, simulated refresh/error states, sample records, and AI-assisted implementation/documentation. This prototype is a demonstration, not a connected student-information system. The statements below identify risks from the design; **the team must discuss, amend where needed, and affirm these judgments itself before submission.**

| Dimension | Project-specific impact and risk identified | Mitigation implemented or required |
|---|---|---|
| **Privacy** | Attendance history is sensitive education information. A personally named greeting was present even though the prototype uses sample data. If any sample value, date, screenshot, or recording came from a real student, the demo could disclose identifiable information. | The greeting and initials have been generalized. Keep the demo disconnected from FLEX; verify every record and artifact is synthetic before sharing. Minimize access to research notes and use participant codes. Do not send participant notes or identifiable attendance data to AI tools. |
| **Agency** | An absence allowance can sound like advice to miss class, and a prominent lowest-course panel may pressure or alarm a student. A count detached from the semester schedule could mislead students about the absences they have left. | Show absences used against the six-absence semester limit, explain the total-semester policy and already-below-threshold case, and avoid prescribing attendance decisions. Ask participants whether they understand the displayed allowance as policy information rather than advice. |
| **Transparency** | This is not connected to FLEX. A current-looking timestamp, sample values, or institutional styling could nevertheless be taken as live account information. The exact course policy/formula may differ. | Label the view and timestamp as demo/simulated; disclose the absence of a live source. Before any real deployment, state the source, formula, update time, stale-data state, and applicable policy clearly. |
| **Bias** | A single threshold and formula may not represent different course rules, labs, excused absences, corrections, or delayed faculty uploads. The four fixed sample courses do not establish that the design works for all course types or students. | Treat the displayed calculation as an estimate. Validate course-specific rules with the institution and test with a broader range of students and course types before real use. Provide a way to identify missing/corrected records in a production system. |
| **Fairness** | Incorrect or delayed records can affect students differently. A screen-reader user may receive less information if the accessible name, dialog focus, or keyboard behavior does not work as intended. | Preserve equivalent key information in the accessible name and keyboard interaction; verify with assistive technology and disabled users. Do not use this prototype or its estimate to determine grades, eligibility, or disciplinary outcomes. |
| **Potential harms** | A stale or wrong count could create false reassurance, anxiety, or a student relying on an estimate that causes them to cross a course threshold. An already-below-threshold status may be distressing. | Keep the demo clearly identified. In a real system, show recency and data-quality warnings, explain the boundary and calculation, and direct students to official FLEX records/course policy. Review tone with students and avoid presenting the estimate as a guarantee. |

### Team confirmation record — required before submission

The D6 brief requires the impact analysis to reflect the team’s own genuine review. The authoring assistant cannot provide or attest to that team judgment. Complete this record after the team discusses all six rows:

- Team reviewer(s): **Team reports review affirmed; reviewer names were not recorded.**
- Review date: **2026-11-29**
- Confirm each risk and mitigation above, or record the team’s edits here: **Team reports affirmation; no edits were supplied.**
- Confirm all prototype records, screenshots, and recordings are synthetic and contain no participant or real student data: **Team confirms verified synthetic.**
- Confirm what participant data, if any, were shared with AI tools: **[team to state accurately]**

## AI-use note

ChatGPT (Codex) was used to inspect project materials, revise the HTML/CSS/JavaScript prototype, and draft this change log and responsible-design analysis. The prototype changes are traceable to the listed D5B findings; the team must check that trace against its submitted D5B, verify the running interface, confirm data provenance, and make/affirm the final impact-analysis judgments. No participant data were intentionally supplied to the AI during this work. Each team member must write their own Part B reflection and prepare their own viva answers.

## Remaining Part A sign-off

- [x] Revised prototype source includes the prioritized D5-linked changes.
- [x] Iteration log maps each recorded change to a D5B finding and states what changed.
- [x] All six impact dimensions have project-specific risks and mitigations for team review.
- [x] Team reports that it reviewed and affirmed the impact analysis and synthetic-data provenance on 2026-11-29; reviewer names were not recorded.
- [x] Inline JavaScript passes `node --check`; this confirms syntax only, not interaction behavior.
- [x] Desktop Chrome review covered the dashboard, inline data, course dialog, title focus, Escape close/focus return, and simulated error message before the final layout/contrast adjustments.
- [x] Re-render after the course-history cue overlap and warning-badge contrast fixes; confirm desktop spacing and badge appearance.
- [x] Responsive Chromium viewport check at 320, 375, 390, 768 and 1280 CSS pixels; no horizontal overflow after removing the 320px body minimum.
- [x] Chromium policy check: all four sample courses have 32 meetings; attendance and absence-allowance figures agree with the synthetic absence dates; detail dialog shows the selected course’s metrics and history.
- [x] Team reports physical mobile, keyboard, and TalkBack/VoiceOver checks completed and passed; device, OS, assistive-technology version, and test date were not recorded.
