- Agent should more explicitly say the student should open the workshop markdowns
- `workshop/02-chat-loop.md`'s second “Predict first” question is unclear: it asks how many messages the list holds on “turn 3” without defining what counts as a turn, and it mentions a pirate system prompt before introducing that prompt in Step C. Define the turn sequence and either introduce the prompt before the prediction or move the question after Step C.
- Agent questions should include the context students need to answer; they should not have to reread the whole exercise markdown to understand a question.

---
Status (Claude, 29 Nov): all three addressed in commit "Self-contained questions, open-the-file prompt…": `$start` now tells students to open the exercise file; 02's predictions define the setup and what counts; AGENTS.md and `$start` require self-contained questions. Further findings from Claude's run-through of 04–06 are in facilitator/session-notes.md.
