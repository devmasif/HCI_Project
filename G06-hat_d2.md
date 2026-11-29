# G06-hat_d2

## Page 1

CS3014 — Applied Human Computer Interaction
D2 — Synthesis Report, Problem Statement and
Requirements
FAST-NUCES Islamabad Section G

Course:CS3014-Applied Human Computer Interaction
Team: G06-hat
Project:Attendance Tracking Interaction on the FAST-NUCES FLEX Mobile Portal
Members:Muhammad Hashim Rahim (23i-0028)
Muhammad Asif (23i-0648)
Taimoor Ahmad (23i-0639)

1 Synthesis

1.1 Affinity Map
The physical affinity diagram was constructed using raw notes derived directly from
our D1B fieldwork. The continuous process video capturing the raw notes, grouping,
regrouping, naming, and laddering stages is submitted alongside this document.

1

## Page 2

Theme 1: Interface Navigation Friction
Insight:Students experience physical and structural friction when navigating the mobile
portal, relying on repeated refreshing and multiple taps on small targets to find updates.
Need:Users need clear, immediate visibility of daily attendance updates without requir-
ing multiple interactions or deep navigation.

Theme 2: Cognitive Load of Tracking
Insight:Students waste cognitive effort and experience stress manually calculating at-
tendance fractions and maintaining mental tallies of their safety margins.
Need:Users need automatic, reliable calculation of their remaining safe skips based on
currently held classes.

Theme 3: Absence of Proactive Feedback
Insight:The complete lack of automated alerts forces students into hyper-vigilant check-
ing behaviors (up to 50 times a week) and leaves them vulnerable to unexpected drops.
Need:Users need proactive push notifications or alerts when their attendance nears the
critical threshold.

1.2 Persona: The Anxious Tracker
Demographics:3rd/4th-year Computer Science/Data Science undergraduate at FAST-
NUCES.
Behaviors:Checks FLEX between 10 to 50 times a week purely to monitor attendance.
Calculates margins manually by dividing attended classes by held classes.
Pain Points:Gets caught off guard by delayed bulk uploads and proxy reversals. Strug-
gles with the small touch targets on the mobile site.
Goals:Maintain at least an 80% attendance safety margin to avoid de-registration with-
out having to obsessively check the portal.

1.3 Journey Map: Checking Safe Skip Margin
•Stage 1: Login & Navigate.Actions: Opens mobile browser, taps Attendance,
taps into specific course. Thoughts: ”I hope my morning class updated.” Emo-
tions: Annoyed by small buttons. Pain Point: UI requires too many precise taps.
Opportunity: Need larger touch targets and a centralized dashboard.

•Stage 2: Data Extraction.Actions: Expands the course log, scrolls to find ab-
sent dates. Thoughts: ”When did I miss that class?” Emotions: Frustration. Pain
Point: Absent dates are buried inside individual course dropdowns. Opportunity:
Need missed dates highlighted at the top level.

•Stage 3: Computation.Actions: Counts total held vs. attended, does mental
math to find the percentage. Thoughts: ”Am I below 80% yet?” Emotions: Stressed
by the math and delayed uploads. Pain Point: No explicit ”skips remaining” indi-
cator. Opportunity: Need automatic calculation of remaining safe skips.

2

## Page 3

2 Problem Framing

2.1 Hierarchical Task Analysis (HTA)
Goal:Determine the safe skip margin for a specific course.
•Sub-goal 1: Access course data.Action: Log into FLEX, navigate to atten-
dance, select course.

•Sub-goal 2: Extract absence history. Action: Expand dropdown, isolate
missed dates.

•Sub-goal 3: Compute risk.Action: Calculate (Attended/Held)*100, compare
against the 80% threshold, determine remaining buffer.
Plan:Do 1, then 2, then 3. If 1 fails (site down), abort.

2.2 Point-of-View (POV) Statement
A FAST-NUCES student needs automatic, reliable calculation of their remaining safe
skips because they currently experience severe stress manually tracking fractions and
checking the portal up to 50 times a week to avoid sudden de-registration.

2.3 How-Might-We (HMW) Question
How might we display a student’s available skips directly on the mobile dashboard so
they never have to manually calculate their margin of safety?

3 Requirements

3.1 User Stories
•User Story 1:As an Anxious Tracker, I want to see my allowed skips remaining for
each course directly on the main screen, so that I don’t have to expand individual
logs and do the math myself.
•User Story 2:As an Anxious Tracker, I want an aggregated summary of my
attendance across all courses, so that I can quickly assess my overall academic risk
in a single glance.

•User Story 3:As an Anxious Tracker, I want to receive an automated notification
when a course drops near the 80% limit, so that I can stop checking the portal
manually every day.

3.2 Measurable Requirements
1.Usability (Navigation):The mobile interface must allow users to view their
missed dates without expanding secondary menus.
Success Criterion:≥90% of users can locate their most recent absent date in
under 5 seconds (Traces to P2: ”Expands individual course details to view absent
dates”).

3

## Page 4

2.UX (Cognitive Load):The interface must compute and display the integer num-
ber of ”safe skips remaining”.
Success Criterion:100% of users can state how many classes they can skip with-
out doing mental math (Traces to P5: ”Computes exact 20% margin based on total
classes held”).

3.Usability (Touch Targets):Primary navigation and course expansion buttons
must be sized appropriately for mobile tap targets.
Success Criterion:≥95% of first-time users complete course switching without
mis-taps (Traces to P3: ”Buttons were too small, requiring multiple taps”).

4.Accessibility (Visual Hierarchy):The overarching attendance summary must
visually distinguish high-risk courses from safe courses without relying solely on
reading text percentages.
Success Criterion:Users can identify their lowest-attendance course in under 3
seconds (Traces to P1: ”Checked courses tab-by-tab”).

4
