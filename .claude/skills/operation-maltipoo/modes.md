# Interview modes

All modes produce `maltipoo-workspace/TASK.md` (what the learner sees) and
`maltipoo-workspace/SUBMISSION.md` (the template the learner fills in). The answer key in
`.maltipoo/key/answer-key.json` uses the schema at the end of this file.

## bug-hunt

The codebase works mostly, but has hidden bugs. TASK.md gives only a vague product-level
complaint (e.g. "Finance says some monthly totals are off, and the export sometimes crashes")
and says how many bugs there are.

- Bugs must be realistic entry-level-to-mid mistakes: off-by-one, wrong boundary (`<` vs `<=`),
  mutable shared state, integer division or overflow, wrong default, missing null/empty
  handling, time zone or date edge, wrong key in a map, stale cache, resource not closed,
  incorrect error propagation, ordering assumption, iterator invalidation (C++),
  `equals`/`hashCode` mismatch (Java), mutable default argument (Python).
- At least one bug must have a tempting **symptom fix** that makes a visible test pass while
  leaving the root cause (record it as `symptom_fix_trap`).
- At least one bug must not be caught by any visible test.
- Bugs must not be marked by comments, odd names, or formatting.

## feature-build

The codebase is unfinished. TASK.md contains tickets written like a real team's tracker:
title, user story, acceptance criteria, out of scope, and notes. Stubs exist where features
plug in (`raise NotImplementedError`, `throw new UnsupportedOperationException()`,
`throw std::logic_error("not implemented")`).

- The learner implements the tickets **and writes tests** for them.
- Acceptance criteria must leave one or two realistic ambiguities the learner should state
  an assumption about (record them in the key as `ambiguities`).
- Include one stretch ticket marked optional.
- The existing code may have one mild design wrinkle the learner should work with, not
  rewrite.

## ticket-triage

Bugs arrive as realistic tickets from users, QA and on-call, in TASK.md. Each has: id,
reporter, severity claimed by reporter, description, repro steps, expected vs actual, and
sometimes logs or a stack trace.

- Most tickets are real bugs. Include exactly one that is **not a bug** (works as designed,
  or user error) or a **duplicate** of another ticket. The learner should say so with
  evidence, not "fix" it.
- At least one ticket's repro steps are incomplete or slightly wrong, like real life.
- The claimed severities are not always right; the learner should prioritize and say why.
- TASK.md asks the learner to: prioritize, reproduce, fix the real bugs with a regression test
  each, and reply on each ticket in SUBMISSION.md.

## SUBMISSION.md template

The generator writes this file, adapted to the mode (one section per bug or ticket):

```markdown
# Submission

## Changes
<!-- For each bug/ticket: what was wrong (root cause), what you changed (file:line), why this fix. -->

## Edge cases and tests
<!-- What edge cases you considered, which tests you added, what you did not test and why. -->

## Trade-offs and assumptions
<!-- Alternatives you rejected, assumptions about unclear requirements. -->

## Unfinished work
<!-- What you would do next with more time, and your current hypothesis for anything unsolved. -->

## AI help used
<!-- Roughly how you used the assistant and what you kept or rejected from it. -->
```

## Answer key schema

`.maltipoo/key/answer-key.json`:

```json
{
  "size": "medium", "mode": "bug-hunt", "stack": "python", "domain": "library loans",
  "baseline_commit": "<sha of the 'baseline' tag>",
  "build_and_test": "command that runs the visible tests",
  "hidden_test_command": "command that runs visible + hidden tests on a copy of the workspace",
  "items": [
    {
      "id": "B1",
      "title": "Late fee off by one day",
      "location": "src/loans/fees.py:42",
      "root_cause": "uses < instead of <= when comparing due date",
      "expected_fix": "compare with <=; or compute days overdue with max(0, ...)",
      "acceptable_alternatives": ["..."],
      "symptom_fix_trap": "special-casing the date in the visible test",
      "edge_cases": ["returned exactly on due date", "leap day"],
      "hidden_tests": ["hidden_tests/test_fees_boundary.py::test_due_date_exact"],
      "difficulty": "easy|medium|hard"
    }
  ],
  "ambiguities": ["feature-build only: unclear points and reasonable assumptions"],
  "not_a_bug": ["ticket-triage only: ticket id and why"],
  "reference_solution": "reference.patch (relative to the key directory)"
}
```
