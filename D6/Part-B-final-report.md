# Attendance Tracking on FLEX
## D6 Final Report

**CS3014 Applied Human Computer Interaction · FAST-NUCES Islamabad**  
**Team:** G06-hat · **Section:** G  
**Team members:** Muhammad Hashim Rahim (23i-0028), Muhammad Asif (23i-0648), Taimoor Ahmad (23i-0639)

### Project summary

This project narrowed a broad concern about FLEX usability to one recurring student task: checking attendance risk across courses. Five student interviews described repeated course-by-course checking, buried absence dates, mental calculation, and uncertainty when attendance records updated late. We selected a risk-sorted course list, built a working single-file prototype, and evaluated it with expert inspection and five usability participants. D5 found strong task performance for safe-skip calculation and risk identification, alongside a critical screen-reader information barrier and missing inline absence dates. The D6 prototype responds to those findings. It remains a simulated, unconnected prototype; the D6 revision has not yet been evaluated with users.

## 1. Problem and evidence

The initial D0 brief considered several FLEX interactions, including registration and the academic dashboard. D1 narrowed the research to how undergraduate students monitor attendance risk across courses and discover when they approach the 80% threshold. That narrowing matters: this report concerns the attendance experience, not FLEX as a whole.

D1B records five semi-structured interviews conducted on 1 and 3 October 2026 with FAST-NUCES CS and DS undergraduates from the 3rd, 5th, and 7th semesters. The team used participant codes P1–P5. Three sessions were in person and two were remote; P4 and P5 could not share their phone screens, so their interactions were narrated. The interview notes describe students checking courses individually, calculating attendance or maintaining a mental buffer, and refreshing when attendance uploads were delayed. P5 distinguished keeping track of classes attended from tracking the safety margin. P1 described discovering a sudden 77% value after a delayed upload. These accounts grounded the problem; they do not estimate how common each behavior is across the full student population.

The synthesis in D2 grouped the evidence into navigation friction, cognitive effort in tracking attendance, and lack of proactive feedback. We therefore framed a focused need: students need an at-a-glance view of course risk, recent absence information, and an understandable estimate of their margin, based on the records available to them. The interviews also exposed an important limit to an interface-only solution: when faculty uploads are late or corrected, a clear display cannot make the underlying record current.

## 2. Synthesis and requirements

D2 translated the interview themes into four measurable requirements and three user stories. The requirements guided the selected concept and evaluation:

| Requirement | D2 success criterion | Design response |
|---|---|---|
| R1 · Navigation | At least 90% locate the most recent absent date in under 5 seconds without expanding a secondary menu. | Show the latest absence on each course card. |
| R2 · Cognitive load | All users can state the safe-skip count without mental arithmetic. | For the 32-meeting demo, show absences used out of the six-absence limit and how many remain; avoid implying future classes beyond the semester. |
| R3 · Touch targets | At least 95% complete course switching without a mis-tap. | Use large, full-row course controls. |
| R4 · Visual hierarchy | Users identify the lowest-attendance course in under 3 seconds. | Sort courses from lowest attendance upward and pair text risk labels with visual status. |

D2 also included a user story for an automated near-threshold notification. Notifications remained outside the selected concept and prototype scope. The prototype helps students who open the attendance view; it does not proactively contact them.

The sample numbers evolved across artifacts. D3’s storyboard shows DSA at 81% with one skip left, while D4/D5 use 26/32 (81.25%) and zero safe skips. The latter is internally consistent with the stated formula; the storyboard value should be treated as an illustrative draft, not the final calculation.

The D4/D5 prototype estimated additional absences with `max(0, floor(attended / 0.80 - held))`. The team later clarified that all four D6 demo courses are 3-credit courses with two 1.5-hour meetings per week for 16 weeks: 32 scheduled meetings, an 80% minimum, and a maximum of six absences. The D6 sample records now show 32 meetings each; at least 26 must be attended, and the interface shows absences used out of six and the remaining allowance. This is a total-semester policy allowance, not a prediction that more meetings remain. Chromium checks confirmed the displayed attendance and remaining allowance for each course, the priority message, and the course-history dialog. These sample records and the policy interpretation are based on the team’s clarification, are not connected to FLEX, and have not been retested with participants. Before use with real student records, verify the policy, course-specific counting rules, and handling of excused or corrected attendance with the institution.

## 3. Concept and rationale

In D3 the team selected T-1, the risk-sorted list, from 15 individually generated concepts. Its rationale was that it could serve R1–R4 in a familiar vertical list: the lowest-attendance course appears first, each card provides the key summary, and opening a course reveals the full absence history. The team preferred it to a dashboard grid because a vertical list supports larger mobile targets, and to the alternatives because they either hid absence dates or safe-skip information, required a separate app/service, or divided a phone screen too narrowly.

D4 turned that concept into a single-file HTML/CSS/JavaScript prototype. It includes the course overview, detail dialog, safe-skip calculation, and local loading, success, error, and empty demonstrations. All course values are embedded sample records; refresh does not contact FLEX or a server. D6 carries that build forward and improves the visual hierarchy with a responsive overview, course cards, inline absence dates, an at-risk priority panel, a stronger warning-badge boundary, and clearer demo-data messaging. The revised source is [the D6 prototype](d6_prototype.html). A desktop Chrome review confirmed the dashboard, inline data, dialog contents, title focus, Escape close and focus return, and simulated error messaging. That visual review also caught an overlap between the course-history cue and metric tiles; a later desktop render showed the cue on its own line beneath the tiles and the darker border around the Watch badge. Mobile layout and TalkBack/VoiceOver checks remain outstanding.

## 4. Evaluation evidence

### Expert inspection

D5A reports three independent team inspections using Nielsen’s heuristics, Shneiderman’s rules, cognitive walkthrough, and an accessibility review. The reconciled register contains seven issues. The highest-severity issue was ISS-01: a generic row label hid course metrics from screen-reader users. ISS-02 found that the inline card omitted the latest absence date. ISS-03 found that “0 safe skips” could be read as already below the threshold. ISS-04 concerned dialog semantics and initial focus. ISS-05 concerned stale-data recency after refresh failure. ISS-06 identified search as unnecessary screen debt for a fixed four-course list. ISS-07 noted low contrast on the warning badge.

### Usability test

D5B reports five participants and four goal-based tasks. Its recorded cohort results were:

| Task | Mean time | Median time | Unassisted completion | What the result indicates |
|---|---:|---:|---:|---|
| T1 · identify the lowest course and its recent absence | 5.28 s | 4.80 s (reported) | 4/5 (80%) | P5, using TalkBack, needed a prompt because the row’s accessible name omitted the percentage and safe-skip count. The absence date also required opening details. |
| T2 · determine the safe-skip margin | 3.78 s | 3.40 s | 5/5 (100%) | The displayed calculation reduced mental arithmetic for this sample. |
| T3 · inspect a course record | 7.58 s | 7.10 s | 5/5 (100%) | All participants completed the detail-history task in the recorded test. |
| T4 · understand and recover from a refresh error | 5.48 s | 5.40 s | 5/5 (100%) | All participants completed the simulated error-recovery task. |

The report gives a mean Single Ease Question score of 6.5/7 and a mean System Usability Scale score of 83.5/100. These are descriptive results from five participants, not population estimates. The qualitative evidence supports the need for iteration: P1 described opening a popup just to see one date as an extra step; P5 reported that the screen reader announced “View details” without the percentage or skips; and participants hesitated over what zero safe skips meant.

D5 marks R2 and R4 met and R1 partially met. Its task table records 100% first-tap activation for R3, while its error analysis also records one self-corrected adjacent-row slip in Task 1. The report does not reconcile those two R3 statements, so this report does not claim a verified zero-mis-tap rate.

D5 Tables 2 and 3 report a 4.80-second median for the combined risk-and-date task. Sorting the five times in Table 2 gives 4.2, 4.8, 5.1, 5.6 and 6.7 seconds, with 5.1 seconds in the middle. Table 5 separately reports a 1.9-second median for identifying the lowest course. Individual times for that substep are unavailable. The clearest result for the combined task is that four of five participants completed it without assistance.

## 5. Iteration and responsible design

The D6 revision implements the four D5B recommendations and addresses ISS-04 and ISS-06. It adds the latest absence to each card, exposes course metrics in the row’s accessible name, explains the zero-allowance case, gives the dialog a declared relationship and title focus, and labels refresh recency as simulated because no cache or live FLEX source exists. It removes fixed-list search and reworks the hierarchy around risk-ordered course cards. Following a team policy clarification, the synthetic examples now reflect 32 meetings and a six-absence maximum for 3-credit courses. The personal greeting was also replaced with a generic student label during the privacy review. The full change-to-finding record and six-dimension analysis are in the [Part A workbook](Part-A-workbook.md).

The design has education-data privacy implications even without a live integration. The prototype must remain clearly identified as a demo, its records and media must be confirmed synthetic before sharing, and the estimate must not be presented as an official academic decision. Agency is supported by showing the basis and consequence of the estimate without directing students to skip. Bias and fairness risks remain if a single threshold or counting formula does not fit a course, if records are late or corrected, or if assistive-technology behavior fails. Production use would require verified policy, reliable source and update metadata, accessible equivalent information, and broader student testing.

The team must discuss and affirm the responsible-design judgments itself before submission, as D6 requires. The D6 changes have not been retested with participants; their success is not established by the D5 results.

## 6. Limitations and future work

The evidence base is small and purposively recruited from one university. D1B interviewed five CS/DS students; D5B tested five student archetypes, with one TalkBack participant. Neither sample supports statistical generalization. Remote D1B participants could not share their phones, and D5 describes an artificial, seated test context and a simulated refresh failure. The reports do not consistently document device models, browser versions, or a complete audit trail for each accessibility check. The prototype uses four fixed sample courses, has no live FLEX data, has no notifications, and cannot represent delayed, corrected, excused, or course-specific attendance rules.

The project records also need a provenance pass before the final submission: D1B states that interviews were summarized from written notes with no audio, while D5 refers to think-aloud transcripts and verbatim quotations. The team should confirm each quotation against its contemporaneous notes and label it accurately as verbatim or paraphrased. Similarly, reconcile the R3 slip/activation statements and document whether the 1.9-second figure measures a substep rather than the full T1 task. These are reporting limitations, not evidence that the underlying sessions did or did not occur.

D5 justified removing search for a fixed four-course prototype, but D1B reports participants with four and six courses. The four-card demo therefore does not establish that search is unnecessary for students managing a larger real course load; test that decision with realistic course counts before treating it as a production choice.

Next, the team should verify the revised desktop and mobile layouts, keyboard operation, dialog focus and return, accessible names, and announcements with a screen reader. Then run a small follow-up usability session focused on the D5 issues, recording the same task definitions and substep timing consistently. Broader testing should include more course types, users with different access needs, and late/corrected records. A production design would need a verified data connection and policy rules, a truthful stale-data state, and a separately evaluated opt-in alert feature.

### AI-use note

ChatGPT (Codex) was used to inspect the project files, draft this integrated report and the demo/viva guide, and make final HTML/CSS refinements to the D6 prototype. Codex also prepared the presentation and PDF export, checked the reported T1 median against the five listed times, and captured the current dashboard. The team must check each historical claim against the submitted artifacts, verify the final build and data provenance, and revise any statement that does not match its own records. Earlier deliverables disclose their use of Claude or Antigravity where applicable. The three individual reflection texts were supplied by the team and inserted into the guide; AI did not draft their substantive content. Each student must confirm their own account and be ready to defend it in the viva.

### Part B readiness

The D6 prototype source and report narrative are prepared. Inline JavaScript passes a syntax check. Chromium checks covered the dashboard, simulated error and recovery, empty/reset states, dialog title focus, Escape close, and focus return. Responsive viewport checks at 320, 375, 390, 768 and 1280 CSS pixels found and then verified the fix for horizontal overflow at 320 pixels. The rendered course cards and Watch badge were reviewed; calculated badge contrast is 4.59:1 for border/background and 6.99:1 for text/background. The team reports that physical mobile, keyboard, and TalkBack/VoiceOver checks were completed and passed, but device, OS, assistive-technology version, and test date were not recorded. The team also reports that it affirmed the responsible-design analysis and verified the sample data/media as synthetic on 2026-11-29; reviewer names were not recorded. Three individual reflection drafts are included in the demo/viva guide and exported as individual PDFs; each author should confirm their section is accurate and personally theirs, and be ready to discuss it in the viva. Before submission, document the accessibility-test details, rehearse and record the live demonstration, and create and check the required backup video. The report already discloses the unresolved D5 median and R3-record inconsistencies; do not replace them with an unsupported explanation. The D6 brief asks that submitted artifacts use the course’s `TeamNo-D6-TeamName` naming convention; confirm the LMS file-format requirements before export.

## Evidence base

- D0 team charter and problem-space brief: `G_i230028_HAT.docx.md`.
- D1A research question and protocol: `G_i230028_HAT.md`.
- D1B interview evidence: `G06-hat (1).md`.
- D2 synthesis, problem framing, and requirements: `G06-hat_d2.md`.
- D3 alternatives and rationale: `G06-HAT.md`.
- D4 prototype report and implementation workbook: `D4-report.md`, `D4-workbook.md`, `d4_prototype.html`.
- D5 expert inspection and usability evaluation: `G06-hat_d5.pdf` (10 pages).
- D6 requirements and submission guidance: `D6.md`.
