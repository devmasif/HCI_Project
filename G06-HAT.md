# G06-HAT

## Page 1

CS3014: Applied Human Computer Interaction
FAST-NUCES Islamabad

D3: Alternatives, Selection
Rationale and Storyboard

Ideate Stage (Weeks 9-10)

Team G06-hat
Section G
Project Attendance Tracking Interaction on the
FAST-NUCES FLEX Mobile Portal

Members Muhammad Hashim Rahim (23i-0028)
Muhammad Asif (23i-0648)
Taimoor Ahmad (23i-0639)

Contents

1. Individually-Generated Alternatives
2. Team Convergence Record
3. Storyboard
4. Design Rationale
AI-Use Disclosure

## Page 2

1. Individually-Generated Alternatives

Each team member came up with five different ideas on their own before we discussed anything as a group. Each idea is
linked to the requirements we defined in D2:

• R1 (Navigation): Users should be able to see their missed dates without expanding menus. 90% should find their last
absent date in under 5 seconds.
• R2 (Cognitive Load): The system should automatically calculate and show how many classes you can still skip. No
mental math needed.
• R3 (Touch Targets): Buttons and rows should be big enough to tap easily on a phone. 95% of users should not mis-tap.
• R4 (Visual Hierarchy): High-risk courses should stand out visually from safe ones. Users should spot their worst course
in under 3 seconds.

Muhammad Hashim Rahim (23i-0028)

H-1: Dashboard-First Redesign
Instead of the current course-by-course tabs, show a single dashboard right after login. Every course appears in one list with
its attendance percentage, skips remaining, most recent absent date, and a color bar showing risk level. You see everything
without tapping into individual courses.
Addresses R1, R2, R4

H-2: Push Notification Alert System
Keep the FLEX interface mostly the same but add push notifications. Students get a notification on their phone when any
course drops below 85%, and a more urgent one at 80%. This way you don't even need to open FLEX to know you're in
trouble.
Addresses R2

H-3: Traffic Light Course Cards
Show each course as a big card on the attendance page. Cards are colored green (safe, above 85%), yellow (warning,
80-85%), or red (critical, below 80%). They are sorted so the worst course shows up first. Each card shows the percentage
and your last three absent dates. Tap to see full details.
Addresses R1, R3, R4

H-4: Conversational Attendance Bot
Add a chatbot to the FLEX mobile site. You type something like "Can I skip DSA today?" and it replies with your current
percentage, how many skips you have left, and whether it's safe. No navigation at all, just ask and get an answer.
Addresses R1, R2

## Page 3

H-5: Weekly Email Digest
Instead of changing the app, send students a weekly email every Sunday. The email has a table showing each course's
percentage, number of absences, and skips remaining. Courses that are at risk are shown in bold. You don't need to open
FLEX at all.
Addresses R2, R4

Muhammad Asif (23i-0648)

A-1: Swipeable Course Carousel
A full-screen horizontal carousel. Each course takes up the whole screen and shows a big radial gauge with your attendance
percentage, how many skips you have left, and your last three absent dates. Swipe left or right to go to the next course. Big
touch areas, no tiny buttons.
Addresses R1, R2, R3

A-2: Calendar Heatmap View
Replace the attendance list with a monthly calendar. Each day is color-coded: green if you attended everything, yellow if you
missed some classes, red if you missed one, grey if there were no classes. Tap any day to see which courses you missed. You
can see your patterns across the whole month at a glance.
Addresses R1, R4

A-3: Progressive Disclosure Summary
A two-level layout. The first level is a compact grid showing all your courses at once with the name, percentage bar, risk
indicator, and skips remaining. Tap any course to expand into the second level which shows the full attendance log with
dates. Everything is reachable in one tap. Rows are at least 48px tall for easy tapping.
Addresses R1, R3, R4

A-4: Home Screen Widget
A widget that sits on your phone's home screen (like a weather widget). It shows your most at-risk course, its percentage,
and how many skips you have left, all without opening FLEX. Tapping the widget takes you into the full attendance page
inside the app.
Addresses R2, R4

## Page 4

A-5: Gamified Streak Tracker
Frame attendance like a game. Show an attendance streak counter (how many days in a row you've attended all classes) and
a progress bar toward the 80% safety floor. Skips remaining are shown as "lives remaining" like in a game. The idea is to
make tracking feel motivating rather than stressful.
Addresses R2, R4

Taimoor Ahmad (23i-0639)

T-1: Risk-Sorted List View
Replace the current alphabetical course list with one that is sorted by risk, so the course with the lowest attendance shows
up first. Each row is tall (at least 56px) so it's easy to tap, and it shows the course name, attendance percentage, how many
classes you can still skip, and the date you were last absent. A colored stripe on the left edge (green/yellow/red) makes it
easy to see which courses are fine and which are in danger.
Addresses R1, R2, R3, R4

T-2: Floating Quick-Check Overlay
Add a floating button (like a chat bubble) that appears on every page of FLEX. When you tap it, a bottom sheet slides up
showing a quick summary of all your courses with percentage and skips remaining. You can check your attendance from
anywhere in the portal without navigating to the attendance section. Swipe down to dismiss.
Addresses R1, R2, R3

T-3: SMS Threshold Alert
Skip the portal entirely for warnings. When your attendance in any course drops below a threshold (default 85%), the system
sends you an SMS. Works on any phone, even without internet. No changes to the FLEX interface.
Addresses R2

T-4: Donut Chart Overview
Show each course as a donut chart on a summary screen. The ring fills up based on your attendance (green for attended, red
for missed). The number in the center of each donut shows how many classes you can still skip. Six donuts fit on one phone
screen in a 2x3 grid. The color shifts from green to red as your attendance drops.
Addresses R2, R4

## Page 5

T-5: Split-Screen Course Comparison
A side-by-side view where you can compare two courses at once. Each half shows the course name, percentage, skips
remaining, and a list of dates. Dropdowns at the top let you pick which courses to compare. Useful when you're deciding
which class to skip today.
Addresses R1, R4

## Page 6

2. Team Convergence Record

After everyone came up with their ideas separately, we sat down together and went through all 15 alternatives one by one.
For each idea, we noted one thing that was good about it, one concern, and which requirement it fits best. The selected
concept is highlighted at the end.

H-1: Dashboard-First Redesign
Strength: Puts everything (percentage, skips, absent dates) on one screen right after login. Removes the multi-tap problem
completely.
Concern: Would need a big overhaul of the existing FLEX page structure. A lot of development work.
Best fits: R1

H-2: Push Notification Alerts
Strength: You don't even need to open FLEX to know you're at risk. Directly solves User Story 3 (proactive alerts).
Concern: Doesn't fix anything inside the portal itself. If a student does open FLEX, all the old problems are still there.
Best fits: R2

H-3: Traffic Light Cards
Strength: The color-coding makes risk very obvious, and large cards are easy to tap on a phone.
Concern: Full-width cards mean a lot of scrolling for students with 6 courses. Also, this concept doesn't show skips remaining
explicitly.
Best fits: R4

H-4: Conversational Bot
Strength: Zero navigation needed. You just ask a question and get an answer.
Concern: Chatbots can misunderstand what you type. Also, you can't see all your courses at once since you have to ask about
each one individually.
Best fits: R1

H-5: Weekly Email Digest
Strength: Completely passive. Information comes to you without any effort.
Concern: The data can be up to a week old. Doesn't help when you need to decide right now whether to skip today's class.
Best fits: R2

## Page 7

A-1: Swipeable Carousel
Strength: Very natural on mobile (swiping is something everyone knows). Big cards with easy touch targets.
Concern: You can only see one course at a time, so you can't get an overall picture at a glance. User Story 2 specifically asks
for an aggregated view.
Best fits: R3

A-2: Calendar Heatmap
Strength: Great for spotting patterns over time. The calendar layout is intuitive and familiar.
Concern: It doesn't directly show how many skips you have left. Also, on a small phone screen, the day cells would be tiny,
making them hard to tap.
Best fits: R4

A-3: Progressive Disclosure
Strength: Good information architecture with summary first and details on tap. Balances overview with depth.
Concern: You still need to tap once to see absent dates. Also, it might feel like a slightly improved version of what FLEX
already does, not a genuinely different concept.
Best fits: R1

A-4: Home Screen Widget
Strength: Lowest friction possible. You can see your attendance without even opening an app.
Concern: FLEX is a web portal, not a native app. Building a home screen widget would require native Android/iOS
development, which is outside our prototyping scope.
Best fits: R2

A-5: Gamified Streak Tracker
Strength: Makes attendance feel motivating instead of scary. The "lives" metaphor for skips is easy to understand.
Concern: Gamification could come across as trivializing a serious issue (de-registration). Also, streaks don't map cleanly to
per-course tracking. R1 and R3 are not addressed.
Best fits: R2

T-1: Risk-Sorted List View [SELECTED]
Strength: This is the only concept that covers all four requirements at the same time. Risk-sorting handles R4, inline skips
remaining handles R2, inline last-absent date handles R1, and tall rows handle R3. The list pattern is familiar to everyone.
Concern: It doesn't address proactive notifications (User Story 3). Also, the sort order changes as data updates, which might
confuse students who remember a course being in a certain position.
Best fits: All four (R1, R2, R3, R4)

## Page 8

T-2: Floating Quick-Check
Strength: You can check attendance from any page in FLEX without navigating away. The floating button pattern is
well-known on mobile.
Concern: It's an overlay on top of the existing UI, not a replacement. The underlying attendance page still has all its problems.
Best fits: R1

T-3: SMS Threshold Alert
Strength: Works on any phone, even without internet. Very low barrier.
Concern: It's one-way. The SMS tells you there's a problem but you still have to open FLEX to see which dates you missed or
verify the data.
Best fits: R2

T-4: Donut Chart Overview
Strength: Looks good and the center number (skips remaining) is immediately readable.
Concern: Doesn't show absent dates anywhere (R1 partially missed). On a small screen, donut segments are hard to read
precisely.
Best fits: R4

T-5: Split-Screen Comparison
Strength: Directly helps with the specific decision of "which course should I skip today?" by putting two side by side.
Concern: A phone screen is about 400px wide. Splitting that in half gives you 200px per course, which is way too narrow.
Would only work on tablets.
Best fits: R1

Why We Picked T-1

After going through all 15 ideas, T-1 (Risk-Sorted List View) was the clear choice because it was the only one that addressed
all four of our D2 requirements in a single design. The closest competitor was H-1 (Dashboard-First Redesign), which covered
R1, R2, and R4 but didn't specifically handle touch target sizing (R3). The list format naturally creates tall, easy-to-tap rows,
which gives it an edge on mobile. It's also a pattern everyone already knows since sorted lists are how contacts, emails, and
files work, so there's nothing new to learn.

## Page 9

3. Storyboard

Below are six panels showing our persona ("The Anxious Tracker", a 3rd/4th-year CS student at FAST-NUCES) using the
Risk-Sorted List View to check if they can skip a class today.

Panel 1: Trigger

SCENE: Student's room, 7:45 AM. Alarm ringing.
CHARACTER: The Anxious Tracker, in bed, looking at phone.
THOUGHT: "I feel terrible... can I skip DSA today?"
MOOD: Uncertain, anxious.

The student wakes up feeling sick and wonders if they can afford to miss DSA today. Right now, answering this means
opening FLEX, navigating to attendance, finding the DSA tab, expanding the log, and doing math in their head. That whole
process is what makes attendance checking stressful.

Panel 2: Open FLEX

SCENE: Phone screen showing the redesigned FLEX attendance page.
VISUAL: A vertical list of courses sorted by risk:
[Red stripe] DSA, 81%, 1 skip left, Last absent: Oct 15
[Yellow stripe] HCI, 85%, 3 skips left, Last absent: Oct 10
[Green stripe] DB, 92%, 6 skips left, Last absent: Sep 28
[Green stripe] OS, 95%, 8 skips left, Last absent: Sep 5

They open FLEX on their phone. Instead of the old tab-by-tab layout, the Risk-Sorted List loads right away. DSA is at the top
because it has the lowest attendance. They can see everything they need without tapping anything.

Panel 3: Scan Risk

SCENE: Close-up of the DSA row on the phone screen.
VISUAL: Red stripe on left, bold text showing:
DSA | 81% | 1 skip left | Last absent: Oct 15
EYE MOVEMENT: Arrow showing a left-to-right scan.
TIME: Under 3 seconds.

The red stripe and "1 skip left" catch their eye immediately. They can also see that their last absence was Oct 15 without
expanding any dropdown. The whole thing takes less than 3 seconds to read.

## Page 10

Panel 4: Check Detail (One Tap)

SCENE: Phone screen showing DSA detail view.
VISUAL:
Held: 32 | Attended: 26 | Absent: 6
Skips Remaining: 1
Absent Dates: Oct 15, Oct 8, Sep 28, Sep 20, Sep 12, Sep 3
[Back to List] button at bottom.

They tap the DSA row to double-check. The detail view shows all the numbers: 32 classes held, 26 attended, 6 missed. Skips
remaining is already calculated, so no math is needed. All absent dates are listed out clearly. One tap on "Back" returns to
the list.

Panel 5: Decision

SCENE: Student sitting up in bed, putting phone down.
EXPRESSION: Calm, decided.
THOUGHT: "Only 1 skip left. I should go to class."
TIME: Entire check took about 15 seconds.

The answer is clear: only 1 skip left, so it's not safe to miss DSA. The student decides to go to class. The whole check took
about 15 seconds and no mental math. They put the phone away feeling sure about the decision.

Panel 6: Resolution

SCENE: Before/After comparison.
BEFORE: Student at desk, stressed:
- Manual math
- Multiple taps and dropdowns
- Checking 50 times a week
- Constant anxiety
AFTER: Student walking to class, relaxed:
- Automatic calculation
- Everything on one screen
- Quick check only when needed
- Informed, calm decisions

The Anxious Tracker no longer needs to check FLEX 50 times a week. The risk-sorted list gives them the answer in one
screen, with no math and no stress. Checking attendance goes from being an anxious daily ritual to a quick 15-second
glance.

## Page 11

4. Design Rationale

4.1 What the Concept Is

The Risk-Sorted List View replaces the current alphabetical attendance page with a single list of all your courses, sorted by
attendance risk (worst first). Each row shows the course name, your current attendance percentage, how many classes you
can still safely skip (auto-calculated), and the date you were last absent. All of this is visible without tapping or expanding
anything.

Rows have a colored stripe on the left edge: green if you're above 85%, yellow if you're between 80-85%, and red if you're
below 80%. Each row is at least 56px tall, which makes them easy to tap on a phone. Tapping a row opens a detail view with
the full attendance log.

4.2 How It Meets the Requirements

• R1 (Navigation): Your last absent date is shown right there on each row (e.g. "Last absent: Oct 15"). You don't need to
expand anything or go into a submenu. This means students should be able to find their most recent absence in under 5
seconds.
• R2 (Cognitive Load): The number of safe skips remaining is calculated automatically and displayed as a plain number
on each row. Nobody has to divide attended by held and compare to 80% in their head anymore.
• R3 (Touch Targets): Each row is at least 56px tall, which is above the 48px minimum that Material Design recommends
for mobile tap targets. There are no small expand buttons or secondary controls to mis-tap.
• R4 (Visual Hierarchy): Courses are sorted by risk, so the one you need to worry about is always at the top. The color
stripes make it easy to tell at a glance which courses are safe and which are in danger. You should be able to spot your
worst course in under 3 seconds.

4.3 The Alternative We Almost Went With

H-1: Dashboard-First Redesign (Not Selected)
This was our second choice. It proposed a dashboard that shows all courses with their percentages, skips remaining, and risk
bars on one screen. It covered R1, R2, and R4 well.

We didn't go with it because it didn't specifically design for mobile touch targets (R3). A grid-style dashboard with multiple
data points per course could end up with small, hard-to-tap areas on a phone screen. The list view's vertical stacking
naturally creates large rows, which is a structural advantage for mobile. The dashboard would also require a bigger overhaul
of the FLEX page architecture, while the list view is closer to what FLEX already has (a course list), just sorted differently and
with more info shown inline.

4.4 Why We Selected T-1

We picked T-1 because it's the only idea that covers all four requirements at the same time. The decision is based on what
we found in our D1B interviews, not personal preference:

• P1 and P2 both described checking courses one by one to find absent dates. The inline "Last absent" label removes
this completely (R1).
• P5 talked about manually counting attended vs held classes and computing the 20% margin. The auto-calculated skips
remaining number eliminates this (R2).
• P3 complained about small buttons that needed multiple taps. The 56px row height fixes this directly (R3).
• P1 said they checked courses "tab-by-tab" to find the worst one. Sorting by risk puts it at the top instantly (R4).

## Page 12

Beyond the requirements, a sorted list is a pattern everyone already uses (contacts, emails, files). There's nothing new to
learn. It's also straightforward to prototype in Figma, which matters for our D4A wireframes and D5B usability testing.

4.5 Open Risks

Risk 1: Proactive notifications are not covered.
User Story 3 asks for automated alerts when attendance drops near 80%. Our concept still requires the student to open
FLEX. We know this is a gap. A notification feature (like H-2 or T-3) could be added later, but right now the D2 requirements
are scoped to what happens inside the portal, and this concept fully handles that.

Risk 2: Stale data is still a problem.
P4 and P5 told us that faculty sometimes upload attendance late, or do bulk uploads that change the numbers suddenly. Our
UI can only show what FLEX has in its database. If that data is delayed, the "skips remaining" calculation will be wrong. This is
a backend problem, not something we can fix with a UI change, but it's still a real risk for the concept's usefulness.

Risk 3: The sort order changes.
Since courses are sorted by risk, the order shifts when data updates. A student who's used to seeing DSA third in the list
might be confused when it suddenly jumps to first after a missed class. We'll need to test this in D5B to see if the color
stripes provide enough context, or if students find the changing order disorienting.

AI-Use Disclosure

Component 1 (Individual Alternatives)
No AI tools were used. All five alternatives per team member were conceived, sketched, and written individually before any group
discussion.

Component 2 (Convergence Record)
Tool: Claude. Used after the team completed the verbal critique session to help organize and format the notes into the written
record. The strengths, concerns, and requirement mappings come from our actual group discussion. No AI-generated alternatives
were added to the pool.

Component 3 (Storyboard)
Tool: Claude. Used to clean up and polish the written panel descriptions. The scenario, panel sequence, persona actions, and
narrative were designed by the team.

Component 4 (Design Rationale)
Tool: Claude. Used to edit wording for clarity. The reasoning, evidence tracing to D1B fieldwork, selection logic, and risk
identification are the team's own analysis.
