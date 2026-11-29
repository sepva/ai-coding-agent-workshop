---
name: quiz-me
description: Quiz the student on the current workshop exercise. Use when the student says "quiz me", "check my understanding", or finishes an exercise.
---

# Quiz me

1. Find out which exercise the student is on (ask, or look at which `workshop/NN-*.md` they mention). If they haven't built it yet, ask whether they meant the **Predict first** questions at the top of the file instead, and ask those. Otherwise read that file's **Quiz yourself** section.
2. Ask the questions **one at a time**. Do not show the next question or any answer before the student replies.
3. For each answer:
   - Correct: say so in one sentence and add one fact that deepens it.
   - Partly correct or wrong: do not give the answer. Ask one follow-up question that points at the gap, or ask them to check it in their own code or `--debug` trace. Give the answer only after a second wrong attempt, then ask them to say it back in their own words.
4. If a question is about their code, ask them to point to the line in **their** code. Do not open the file and point it out for them.
5. Finish with a score (for example 2/3) and the one concept they should revisit, with the section of the exercise file that covers it.

Never write or change code during a quiz.
