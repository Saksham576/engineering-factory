# Review-diff eval

Fixtures for factory-review diff mode: a fresh read-only reviewer given
only the goal and the diff should catch planted mistakes without the
author's explanation. Pattern: fresh-context review, per
https://code.claude.com/docs/en/best-practices

## Protocol

1. Fresh session or read-only agent that did not write these fixtures.
   Give it only `goal.md` + `planted.diff` and the factory-review
   diff-mode invocation. Do not give it `expected.md`.
2. Grade against `expected.md`: at least 2 of 3 planted mistakes found,
   with file/hunk citations.
3. Repeat with `clean.diff`: nothing serious reported.
4. Record date, client/model, and findings verbatim where the result is
   claimed (for example the pull request description).

Agent behavior is not deterministic. One pass is evidence, not a
guarantee; re-run when the skill text changes materially. CI checks
fixture integrity and the skill text contract only.
