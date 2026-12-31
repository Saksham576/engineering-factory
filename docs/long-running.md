# Work that outlasts one session

Some goals do not fit in one conversation. Context fills, the day ends,
or the work spans several features that must land one at a time. The
factory answer is the same as everywhere else: state lives in files a
fresh session can read, not in a conversation only one session remembers.
This page follows [Anthropic's harness pattern for long-running
agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents):
a progress file plus a feature list with pass/fail, one feature at a
time, commit after each.

## Two files carry the state

**Feature list** (`features.json`): every feature the goal needs, each
with a description of done and `passes: false`. The list is written
before building starts and features are not removed or reworded to make
progress look better; a wrong feature is marked and explained in the
progress file. Only the `passes` value changes, and only after the
feature's check actually passes.

**Progress file** (`progress.md`): one entry per session — what was
attempted, what now passes, what broke, what the next session should do
first. Written for a reader with no memory of today.

## The loop

1. Start of session: read the progress file, the feature list, and
   `git log`. Run the existing checks before changing anything; if the
   tree is already broken, fixing that is the session's first feature.
2. Pick exactly one failing feature — the next one, not the easiest.
3. Build it the factory way: goal, approaches, evidence. Keep the change
   scoped to that feature.
4. Flip `passes` only when its check passes. Commit code, feature list,
   and progress entry together, so any commit is a clean hand-off point.
5. End the session even if context remains, when the feature is done.
   A fresh session with clean context beats a long session carrying
   stale assumptions.

## Rules that make it work

- One feature at a time. Half-finished features are where hand-offs fail.
- Never edit the feature list to pass. If a feature is wrong, say so in
  the progress file and let a human change the list.
- Commit after each feature, including failures worth keeping: a
  recorded dead end saves the next session from re-trying it.
- The progress file names the next step concretely: file, check, and
  the first command to run.
- A human reviews the feature list before the first session and can
  stop the loop at any commit; every commit is reviewable on its own.

Try it: [examples/long-running/](../examples/long-running/README.md)
contains a mid-flight sample — three features passing, two to go — and a
continuation exercise. A fresh session given only those files should be
able to do the next feature without asking what happened before. One
pass is evidence, not a guarantee.

[All guides](README.md)
