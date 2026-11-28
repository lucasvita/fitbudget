---
layout: post
title: "How to Log Workouts and Track PRs"
description: "What to write in a workout log, how to mark real personal records, and how to read a month of training without turning one heavy day into the whole story."
pin_description: "How to log workouts and track PRs: the columns to keep, what counts as a personal record, and a summary that reads the log for you."
date: 2026-11-23
tags:
  - workouts
  - personal-records
  - training
image:
  path: /assets/images/pins/workout-log-prs.png
  width: 1000
  height: 1500
  alt: "Pinterest graphic reading How to log workouts and track PRs, from FitBudgetPrints."
faqs:
  - q: "What should a workout log include?"
    a: "Date, the session name, the exercise, sets, reps, load, the unit, whether the set was a warm-up or a working set, and a short note. Conditioning can use distance and time instead of load. Write numbers, not the word heavy."
  - q: "What counts as a personal record?"
    a: "Define the category first. A load PR is a heavier working weight for the same exercise and the same rep count. A rep PR is more reps at the same load. Compare a conditioning effort only on the same route or the same machine setting."
  - q: "Do I need to test a one-rep max?"
    a: "No. A true max test adds injury risk you do not need for a useful log. If you use a formula to estimate a max, label it estimated and keep it out of the load PR column. It is a footnote, not a challenge."
  - q: "How do I keep warm-up sets out of my records?"
    a: "Add a column for set type and mark warm-up or work. Point any MAXIFS or filter at the work rows only. A light first set should never become the heaviest mark in the summary."
---

A workout you cannot remember in any detail did not quite happen, at least not for the version of you who wants to do it again. A log is a memory you can search. A personal record is the best mark you have in a category you defined ahead of time. It is not a judgment of the whole person, and it is not a training program. Nothing on this page tells you which exercises to do or how much to lift.

> A log records what you did. It is not a training plan, and a personal record is not a reason to skip the warm-up.

The row below is an illustration of how a line looks, not a session anyone is assigned:

`Nov 12 | strength | goblet squat | 3 sets | 8 reps | 35 lb | work | same dumbbell as last week`

Your numbers will be different. The point is that every part of the line is filled with something you could repeat next month without guessing.

## The row to write every session

Keep these columns, in whatever order matches how you think while you are still in the room.

- **Date.**
- **Session name.** Push, walk, class, full body: your labels, used the same way each week.
- **Exercise.** Specific enough to set up again. "Press" is weaker than "dumbbell bench" if you also do an overhead press.
- **Sets and reps.**
- **Load,** with a unit column of lb or kg. Pick one unit and stay with it.
- **Set type.** Warm-up or work.
- **Note.** Equipment changes, "felt easy," "cut the session short," or pain that is unusual for you.

If you train conditioning, do not force a walk into a squat template full of blank load cells. Use distance and time, or write `20 min easy walk` in the note and leave the load blank on purpose. A second block of columns is fine if you do both kinds of sessions in one month. Blank cells should mean "not that kind of session," which your set-type column already helps explain.

Log the sessions that felt ordinary, not only the ones that felt good. A log of highlights cannot show a plateau or a planned lighter week. It can only show a highlight reel.

## What counts as a PR

Define the category before you celebrate the cell.

A **load PR** is a heavier working weight for the same exercise and the same rep count. Eight reps at a heavier load is not the same record as three reps at a heavier load. Keep the rep count in the definition.

A **rep PR** is more completed reps at the same load, same exercise, working sets only.

A **conditioning mark** is a longer distance, or a shorter time for a distance you repeat, on the same route or the same machine setting. A windy day on a different path is a note, not a record.

An estimated one-rep max from a formula can live in a footnote column labeled `estimated`. Treat it as math, not as a challenge to test a true max. Testing a max has real injury risk. You can keep a useful log for years without that test. Do not mix the estimate into the load PR column or you will start comparing a formula with a barbell.

Volume, sets times reps times load, can show that a day was busier. It is not automatically a PR. An extra sloppy set is not the same as a cleaner triple at the same load. Use the note for quality when the numbers do not capture it. "Same 35 lb, full depth today" is a real kind of progress. You can mark it in the note even when no PR column changes.

When a row is a record under your definition, type `PR` in the note. Your eye needs that when you scroll. The summary formula does not, as long as it reads the log directly.

## How to find the record later

A short log can be sorted and scanned. When the tab gets long, stop retyping records into a second list that will drift. Let a summary cell read the log.

With load in column F, exercise in column C, reps in column E, and set type in column H:

```
=MAXIFS(F:F,C:C,"goblet squat",E:E,8,H:H,"work")
```

MAXIFS returns the largest load where the exercise, the rep count, and the set type all match. Change the exercise name and the rep count for each record you care about. If you would rather see the row than a single number, FILTER can pull the matching lines onto a summary tab. The exact function matters less than the rule: the summary reads the log. You do not keep a second handwritten list of "current PRs" unless you enjoy finding contradictions.

Warm-up rows stay out because of the set-type condition. This is the whole reason that column exists. A first set at a light load should not be able to become the record, and a careless extra-heavy warm-up should not either, if you marked it warm-up.

## How to read a month

Look for exercises that show up often enough to compare. A load or a rep count that edges up is easy to see. A note that says the same load felt easier is also a comparison, if you wrote it. Sessions you planned versus sessions you logged is the habit half of the same month, which is why a short checklist still helps. [Habit tracker ideas for fitness]({{ '/blog/habit-tracker-ideas-for-fitness/' | relative_url }}) is that half. The log is the detail.

A lighter week you planned should say "lighter on purpose" so December-you does not read it as a slump. A week you skipped should stay blank, not get filled with sessions you meant to do.

Pain notes are for noticing a pattern. They are not a diagnosis. Recurring pain, joint pain, or a note you keep writing and then ignoring is a reason to get a person to assess it, not a reason to add a column called "push through."

The scale can stay flat while the log moves. That is one reason [the scale is not the only progress metric]({{ '/blog/why-the-scale-isnt-the-only-progress-metric/' | relative_url }}). A circumference taken the same way, from [how to take body measurements]({{ '/blog/how-to-take-body-measurements-for-progress-tracking/' | relative_url }}), gives the month a third column if you want it. Strength changing while weight does not is easier to trust when the tape is in the same file as the dates.

{% include product-callout.html id="habits" %}

{% include product-callout.html id="measurements" %}

The habit and workout file is the home for the session rows and the PR summary. The measurement file is optional and separate, so a tape day does not have to live inside a set of squats.

## Mistakes that invent fake records

Logging only the good days. Counting warm-ups as PRs. Changing the setup, the seat height, the range of motion, or the machine, and still calling it the same record. Switching between pounds and kilograms. Writing "heavy" instead of a number. Chasing a mark by skipping the warm-up or by adding weight you cannot lower under control.

A record you cannot repeat with a range of motion you would accept on an ordinary day is a story. The baseline is the version you can set up again. Write that version down. Leave the rest in the note, if you write it at all.
