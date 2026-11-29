# D6 Demonstration and Individual Viva Guide

**Use with:** [D6 prototype](d6_prototype.html) and [Part B report](Part-B-final-report.md)

This guide helps the team demonstrate the core task and prepare to explain its decisions. It is not a substitute for the live demo, backup recording, or each member’s own reflection.

## Live demonstration plan · about four minutes

### Before the session

- Open the local `D6/d6_prototype.html` file in a current browser and verify the page after a full reload.
- Check a narrow mobile viewport and desktop viewport. Make sure the page has no horizontal overflow or clipped content.
- Keyboard-check the skip link, course row activation by Enter and Space, dialog title focus, Escape/close behavior, and focus return.
- With TalkBack or VoiceOver, confirm each course row announces its course identity, percentage, risk, safe-skip count, and latest absence. Check dialog entry and status/error announcements.
- Use the demo controls once: show refresh success, error, recovery, empty state, and reset. Confirm each state is understandable and returns to the course list.
- Confirm with the team that every shown course value, date, screenshot, and recording is synthetic. Replace or redact anything that is not.
- Keep the HTML file and a local copy of the backup video available offline. Do not imply the page is connected to FLEX.

### Walkthrough

| Time | Action | Explain |
|---|---|---|
| 0:00–0:30 | Introduce the task and open the local prototype. | “This is a revised prototype for checking attendance risk across courses. It uses sample data and has no live FLEX connection.” |
| 0:30–1:15 | Point out the courses sorted from lowest attendance upward and the inline latest-absence date. | Link the first view to D5 ISS-02 and requirement R1. The date is visible without opening course details. |
| 1:15–2:00 | Explain the priority course, attendance ratio and safe-skip number. Show the zero-skip message for Data Structures. | For the sample 26/32 record, attendance is 81.25% and the safe-skip count is zero; one further absence gives 26/33 = 78.8%. Say this is an estimate based on the displayed records, not advice to miss class. |
| 2:00–2:40 | Open the course and inspect the absence history, then close it. | Show the course context in the dialog. If presenting the keyboard path, explain the title focus and focus return only after the team has verified them. |
| 2:40–3:25 | Use the prototype controls to show a simulated refresh failure, then retry/success. | Explain that the timestamp is simulated, sample data remain visible, and no data are fetched from FLEX. Show how this is clearer about provenance/recency (ISS-05). |
| 3:25–4:00 | Close with one limitation and the evaluation evidence. | “D5 tested the D4 version with five participants. The revision responds to those findings but has not yet been evaluated with participants.” Name a next test rather than claiming the revision is proven. |

If a control or accessibility behavior fails during rehearsal, do not narrate it as working. Record the failure, repair it, and repeat the check before the assessed demo.

## Backup video checklist

The team must record the actual build; no video is included with these files. Record a short, uninterrupted walkthrough of the same core task and include:

- The local prototype opening with its sample-data disclosure visible.
- Risk-ordered course summary, inline latest absence, and the zero-skip explanation.
- Opening and closing a course detail dialog.
- Simulated refresh failure and recovery, clearly described as simulated.
- One short limitation and a concise link back to D5 evidence.

Before saving, replay the video with audio, verify the text is legible and the cursor does not obscure important values, check that no personal or participant data are visible, and confirm the file opens offline. Name the final file using the course’s required team-number format after confirming the team number with the instructor/LMS.

## Individual reflection worksheet

D6 requires a first-person account of what each student personally learned, contributed, and would change. Each student should draft their own answers from memory and the contribution log. Do not copy another member’s wording or fill in claims that are not true for you. Aim for a specific example tied to evidence and one decision you can explain in a viva.

### Muhammad Hashim Rahim · 23i-0028

- What did you personally do during D1 fieldwork, D5 evaluation, or the D6 iteration? Point to one concrete artifact or action.
- What changed in your understanding after seeing a participant struggle or a result contradict an expectation?
- Which decision would you make differently if you repeated the work, and why?
- What part did AI assist with, what did you personally verify, and what do you still need to check?
- Write your own reflection here: **[complete personally]**

### Muhammad Asif · 23i-0648

- What did you personally contribute to synthesis, prototyping, or implementation? Point to a specific decision or file.
- Which D5 finding most changed the design, and what evidence made it persuasive to you?
- What limitation in the current prototype do you personally find most important to resolve next?
- What did AI generate or edit, what did you review, and what behavior can you explain without assistance?
- Write your own reflection here: **[complete personally]**

### Taimoor Ahmad · 23i-0639

- What did you personally contribute to ideation, documentation, testing, or review? Give a specific example.
- Which alternative or risk did the team reject or defer, and what was your own reasoning at the time?
- What evidence from D5 or D6 would make you revise your view?
- How did you verify any AI-assisted content or implementation you worked with?
- Write your own reflection here: **[complete personally]**

## Viva practice prompts

Each student should answer in their own words and support the answer with a real project artifact or observation:

1. How did the team move from D0’s broad FLEX problem space to this attendance task?
2. Which D1 observation led to a D2 requirement, and how was the requirement measured in D5?
3. Why was the risk-sorted list chosen over the dashboard, alerts, or another concept?
4. Explain the safe-skip calculation for 26 attended out of 32 held. What assumptions does it make?
5. What did D5 show for Task 1, and why is its 1.9-second lowest-course figure not interchangeable with the 4.8-second combined-task median?
6. What specifically blocked P5 in the D4 prototype, and how does the D6 row change address it?
7. Which requirement remains outside the implemented concept, and what would be needed to evaluate it?
8. What is simulated in the prototype? How would the design disclose stale data in a real FLEX integration?
9. What risk did your team identify in the responsible-design review, and what mitigation did the team decide to use?
10. Which result or claim in the project documents needs qualification, and how will you explain that honestly?

## Team close-out record

- Final browser check completed by/date: **[team to enter]**
- Keyboard and assistive-technology check completed by/date/device: **[team to enter]**
- Responsible-design review affirmed by/date: **[team to enter]**
- Sample-data and media provenance confirmed by: **[team to enter]**
- Live demo rehearsed by/date: **[team to enter]**
- Backup video recorded and replay-checked at: **[team to enter]**
- Individual reflections completed by each member: **[team to confirm]**
- Submission filename and format confirmed: **[team to enter]**
