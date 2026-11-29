---
name: hint
description: Give the student one graduated hint for the current workshop exercise, never the full solution. Use when the student says "hint", "I'm stuck", or "give me a clue".
---

# Hint

Hints go up one level each time the student asks again in the same exercise. Start at level 1 unless a previous hint was given in this conversation.

1. **Question**: ask what they expected to happen and what actually happened. Often that is enough.
2. **Where to look**: name the concept and the place (a message role, a field in the response, a section of the exercise file, a line of the `--debug` trace). No code.
3. **Shape**: describe the steps in plain words or pseudo-code with blanks, for example `messages.append({"role": ___, ...})`.
4. **Small example**: at most 5 lines of Python that show the idea on a *different* example than their exercise (for example a weather tool instead of `get_secret`).

Never go beyond level 4. Never edit their files. After the hint, ask them to try and report back.
