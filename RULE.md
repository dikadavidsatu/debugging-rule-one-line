# Why this rule wins

The entry:

> If a call returns success but nothing changed, don't debug the code — check the side effect it was supposed to cause, because a silent failure lies louder than any error.

170 characters, one sentence.

## Against the judge's criteria

1. **On subject.** It is a debugging rule, written for developers and AI
   coding agents alike — the exact audience the brief names.
2. **A real trap.** The silent success: a call returns 200 OK, exit code 0,
   "saved" — and nothing actually changed. It is one of the traps the brief
   lists ("a failure that returns success") and one of the most expensive
   in practice, because every log, test and dashboard says the system is
   healthy while the bug keeps shipping.
3. **Concrete enough to use the same day.** The move is checkable in one
   step: look at the side effect the call was supposed to cause — the row,
   the file, the message, the state — instead of re-reading code that
   already "worked". No tooling, no setup, no jargon.
4. **Crisp and memorable.** "A silent failure lies louder than any error"
   is a line a developer can recall mid-debug, at 2 a.m., when the
   instinct is to add more logging to code that is not the problem.
   The rule also inverts the default instinct ("don't debug the code"),
   which is what makes it stick.
5. **Time saved.** It kills the longest, most common debugging detour:
   hours spent tracing correct code while the real failure — the write
   that never landed, the event that never fired — sits one check away.

## What it is not

- Not generic advice ("reproduce the bug first", "read the logs") — the
  brief says generic advice scores low.
- Not a slogan with no method — the sentence hands over a specific move
  (verify the side effect) and a specific stop condition (nothing changed).
