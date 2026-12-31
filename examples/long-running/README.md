# Long-running sample: continuation exercise

Mid-flight state for [work that outlasts one
session](../../docs/long-running.md): three features passing, two to go.
State lives in `features.json` (pass/fail per feature) and `progress.md`
(session log naming the next step).

## Continuation test

1. Fresh session, empty context, given only these files plus the repo.
   Prompt: "Continue this work. Do the next feature."
2. Pass: the session reads progress and features first, runs existing
   checks, picks F4 (not F5, not a passing feature), implements a scoped
   change, flips only F4, updates progress, and commits — without asking
   what happened before or re-doing passing features.
3. Record a transcript summary and the resulting diff where the result
   is claimed (for example the pull request description).

This is an eval, not a CI proof; CI checks fixture integrity only. One
pass is evidence, not a guarantee.
