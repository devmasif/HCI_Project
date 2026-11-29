# D6 Demonstration and Individual Viva Guide

**Use with:** [D6 prototype](d6_prototype.html) and [Part B report](Part-B-final-report.md)

This guide helps the team demonstrate the core task and prepare to explain its decisions. It is not a substitute for the live demo, backup recording, or each member’s own reflection.

## Live demonstration plan · about four minutes

### Before the session

- Open the local `D6/d6_prototype.html` file in a current browser and verify the page after a full reload.
- Check a narrow mobile viewport and desktop viewport. Make sure the page has no horizontal overflow or clipped content.
- Keyboard-check the skip link, course row activation by Enter and Space, dialog title focus, Escape/close behavior, and focus return.
- With TalkBack or VoiceOver, confirm each course row announces its course identity, percentage, risk, absences used and remaining, and latest absence. Check dialog entry and status/error announcements.
- Use the demo controls once: show refresh success, error, recovery, empty state, and reset. Confirm each state is understandable and returns to the course list.
- Confirm with the team that every shown course value, date, screenshot, and recording is synthetic. Replace or redact anything that is not.
- Keep the HTML file and a local copy of the backup video available offline. Do not imply the page is connected to FLEX.

### Walkthrough

| Time | Action | Explain |
|---|---|---|
| 0:00–0:30 | Introduce the task and open the local prototype. | “This is a revised prototype for checking attendance risk across courses. It uses sample data and has no live FLEX connection.” |
| 0:30–1:15 | Point out the courses sorted from lowest attendance upward and the inline latest-absence date. | Link the first view to D5 ISS-02 and requirement R1. The date is visible without opening course details. |
| 1:15–2:00 | Explain the priority course, attendance ratio, and absence allowance. Show the 26/32 Data Structures record. | For this 3-credit sample, 32 meetings are scheduled and up to six absences are allowed under the stated 80% minimum. The sample has 26 attended and six absences recorded, so all six allowed absences are used. Do not imply there is a 33rd scheduled meeting. |
| 2:00–2:40 | Open the course and inspect the absence history, then close it. | Show the course context in the dialog. If presenting the keyboard path, explain the title focus and focus return only after the team has verified them. |
| 2:40–3:25 | Use the prototype controls to show a simulated refresh failure, then retry/success. | Explain that the timestamp is simulated, sample data remain visible, and no data are fetched from FLEX. Show how this is clearer about provenance/recency (ISS-05). |
| 3:25–4:00 | Close with one limitation and the evaluation evidence. | “D5 tested the D4 version with five participants. The revision responds to those findings but has not yet been evaluated with participants.” Name a next test rather than claiming the revision is proven. |

If a control or accessibility behavior fails during rehearsal, do not narrate it as working. Record the failure, repair it, and repeat the check before the assessed demo.

## Backup video checklist

The team must record the actual build; no video is included with these files. Record a short, uninterrupted walkthrough of the same core task and include:

- The local prototype opening with its sample-data disclosure visible.
- Risk-ordered course summary, inline latest absence, and absences used versus the six-absence limit.
- Opening and closing a course detail dialog.
- Simulated refresh failure and recovery, clearly described as simulated.
- One short limitation and a concise link back to D5 evidence.

Before saving, replay the video with audio, verify the text is legible and the cursor does not obscure important values, check that no personal or participant data are visible, and confirm the file opens offline. Name the final file using the course’s required team-number format after confirming the team number with the instructor/LMS.

## Individual reflection worksheet

D6 requires a first-person account of what each student personally learned, contributed, and would change. The reflections below were supplied by the team; each member must confirm that their section is their own accurate account and be ready to explain it in the viva. Do not retain claims that are not true for you.

### Muhammad Hashim Rahim · 23i-0028

For D5, I personally led the first independent expert evaluation and coordinated the five usability test sessions. Our interactive in-class walkthroughs really helped me structure the sessions, though I initially expected our risk-sorted list to work seamlessly for everyone since the lowest-attendance course was pinned right at the top. That assumption shifted when P5 tested the prototype with Android TalkBack and stalled because our generic aria-label hid the attendance percentage and safe-skip count. Seeing that happen firsthand reinforced how critical it is to pair strong visual hierarchy with proper semantic labels.

In D6, I helped drive the update to the accessible row label so it reads out all key course metrics, balancing the trade-off of a slightly longer screen-reader announcement to ensure full clarity. Our team subsequently completed and passed the mobile, keyboard, and TalkBack/VoiceOver verification checks (without logging the specific device or version), though we haven't retested with external participants yet. While auditing our D5 data for D6, I also caught and transparently flagged minor reporting discrepancies—like the Task 1 median listed as 4.80s instead of 5.1s and conflicting R3 mis-tap notes. Next time, I’d use an even stricter live logging sheet to capture device metadata and substep timings cleanly, and I’d run a follow-up session with real users to validate our D6 improvements.

### Muhammad Asif · 23i-0648

I personally built the single-file prototype in D4 and engineered its updated layout and logic for D6. Because our classes were so hands-on and encouraged us to critique designs rather than just memorize slides, jumping into code early felt completely natural. I originally tucked absence dates inside a popup dialog to keep the main cards uncluttered, until D5 proved me wrong—P1 noted that tapping a popup just to see one date felt like an extra step, and our test confirmed finding the date required opening details.

For D6, I updated the cards to surface the latest absence date and initially added clearer wording for the zero-safe-skip case. After our team clarified that each sample 3-credit course covers 32 scheduled meetings, we revised the final display to show absences used out of six and the remaining semester allowance rather than predicting a future 33rd meeting. The main design trade-off was fitting more data onto narrow mobile screens without hurting scannability, which I addressed by removing the redundant search bar and checking the responsive layout across viewports. In the earlier D6 iteration, I personally checked the safe-skip formula, inline dates, zero-skip text, and dialog focus behavior in Chrome; the final allowance wording still needs validation with participants. Looking ahead, the next step would be connecting the UI to live FLEX data with real course-specific attendance rules and testing the final build with users.

### Taimoor Ahmad · 23i-0639

I personally led our D3 concept selection analysis, completed my independent D5 expert review, and organized the traceability tables across D5 and D6. The interactive brainstorming activities in class really pushed us to debate multiple directions instead of settling on our first sketch. Early on during D3, I considered automated push alerts and a multi-metric dashboard, but our D1 interviews and scope limits showed push alerts required backend infrastructure and a dense dashboard would shrink mobile buttons too much.

We deliberately rejected the dashboard and deferred alerts, committing to the risk-sorted list because large touch targets sorted worst-first solve the core problem cleanly—even though the trade-off is that it relies on students opening the app. I’d reconsider this if longitudinal testing showed infrequent checkers (like P4) still drop below 80%, or if students with 6–7 courses struggle without the removed search bar. Going forward, I’d implement a strict pre-submission consistency audit across all deliverables so we never leave small gaps—like missing reviewer names on our November 29 responsible-design review or D1B’s no-audio note conflicting with D5’s quotes. Right now, our team is ready to wrap up our live demo rehearsal and backup video.

## Viva practice prompts

Each student should answer in their own words and support the answer with a real project artifact or observation:

1. How did the team move from D0’s broad FLEX problem space to this attendance task?
2. Which D1 observation led to a D2 requirement, and how was the requirement measured in D5?
3. Why was the risk-sorted list chosen over the dashboard, alerts, or another concept?
4. Explain why 26 of 32 meetings meets the 80% minimum and why the sample shows six absences used with none remaining. What policy assumptions does this depend on?
5. What did D5 show for Task 1, and why is its 1.9-second lowest-course figure not interchangeable with the 4.8-second combined-task median?
6. What specifically blocked P5 in the D4 prototype, and how does the D6 row change address it?
7. Which requirement remains outside the implemented concept, and what would be needed to evaluate it?
8. What is simulated in the prototype? How would the design disclose stale data in a real FLEX integration?
9. What risk did your team identify in the responsible-design review, and what mitigation did the team decide to use?
10. Which result or claim in the project documents needs qualification, and how will you explain that honestly?

## Team close-out record

- Final browser check completed by/date: **Automated Chromium checks recorded in the Part A workbook and report; team review of the final build remains recommended.**
- Keyboard and assistive-technology check completed by/date/device: **Team reports completed and passed; device, OS, assistive-technology version, and test date were not recorded.**
- Responsible-design review affirmed by/date: **Team reports affirmed on 2026-11-29; reviewer names were not recorded.**
- Sample-data and media provenance confirmed by: **Team reports all prototype data and media verified synthetic.**
- Live demo rehearsed by/date: **Not recorded yet.**
- Backup video recorded and replay-checked at: **Not recorded yet; required by the D6 brief even when presenting live.**
- Individual reflections completed by each member: **Three drafts supplied, included above, and exported as individual PDFs; each author must confirm their section is accurate and personally theirs, and be ready to defend it in the viva.**
- Submission filename and format confirmed: **Team confirms `TeamNo-D6-TeamName`; confirm LMS file-format requirements.**
