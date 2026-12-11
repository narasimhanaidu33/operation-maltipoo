# Operation Maltipoo grading rubric

Scale for every dimension:

| Score | Verdict |
| :- | :- |
| 1 | Strong no hire |
| 2 | Lean no hire |
| 3 | Lean hire |
| 4 | Strong hire |

## Dimensions and anchors

### Problem solving (root cause, not symptoms)

- **1:** Patched symptoms or changed tests to pass. No evidence of locating the cause.
- **2:** Found some causes but at least one fix is a symptom patch, or the diagnosis is wrong.
- **3:** Found the root cause of most items, with a mostly correct explanation of why it happened.
- **4:** Found the root cause of every attempted item and explained the mechanism; spotted related risks.

### Correctness (works, handles edge cases)

- **1:** Code fails to build, or visible tests fail, or fixes introduce regressions.
- **2:** Visible tests pass but hidden tests reveal broken or missing edge cases.
- **3:** Most hidden tests pass; any misses are minor edge cases.
- **4:** All attempted items pass visible and hidden tests, including edge cases, with no regressions.

### Code quality (readable, minimal, tested)

- **1:** Large unrelated rewrites, dead code, or no tests added where tests were required.
- **2:** Works but messy or over-broad diff, or tests are shallow (happy path only).
- **3:** Small, readable diff that follows the codebase's style, with relevant tests.
- **4:** Minimal, idiomatic diff; regression tests that would have caught each bug; clear names.

### Communication (clear reasoning, trade-offs)

Evidence is `SUBMISSION.md`, commit messages and code comments.

- **1:** No explanation, or explanation contradicts the code.
- **2:** Says what changed but not why; no edge cases or trade-offs.
- **3:** Explains why each change fixes the cause, lists edge cases, and states assumptions.
- **4:** Concise, accurate reasoning with alternatives weighed and honest notes on what's unverified.

## Grading rules

1. **Cite evidence for every score.** Each score needs at least one `file:line`, diff hunk,
   test result or quote from SUBMISSION.md. No citation means no score above 2.
2. **Symptom fixes are failures.** A change that makes a visible test pass but leaves the root
   cause, breaks other behavior, or hides the bug (catching and swallowing an exception,
   special-casing a test input, editing or deleting a test) scores as not fixed, and caps
   problem solving at 2.
3. **Verify every claim.** Check what SUBMISSION.md says against the code and the test results.
   Jargon or confident wording does not earn credit. A claim that the code contradicts lowers
   communication.
4. **Give partial credit for unfinished work** when SUBMISSION.md states a correct, specific
   hypothesis (right file, right mechanism). A vague guess gets nothing.
5. **Account for time.** Finishing early with everything correct is a plus. A rushed or
   incomplete attempt is judged on what's there, and the grader says how time affected it.
6. **Account for AI help.** The assistant is deliberately weak. Code accepted from it that is
   wrong counts against the learner. Saying what they kept and rejected and why is evidence of
   judgment. There is no penalty for using help well.
7. **Mode-specific checks:**
   - Feature Build: missing tests caps code quality at 2. Unstated assumptions about the
     ambiguities in the key lower communication.
   - Ticket Triage: "fixing" the not-a-bug or duplicate ticket counts against problem solving.
     Calling it out with evidence counts for it. Prioritization should be justified.
8. **Feedback must be specific.** Every improvement point names a line, change or decision,
   and says what a stronger answer would have done. No generic praise ("great job").

## Overall recommendation

Overall recommendation = the rounded average of the four scores, with two caps:

- If correctness is 1, overall is at most 2.
- If any score is 1, overall is at most 3.

State it as one of the four verdicts.

## Pass or fail

The report ends with a single PASS or FAIL remark:

- **PASS** when the overall recommendation is 3 (lean hire) or 4 (strong hire).
- **FAIL** when it is 1 or 2.

Add one sentence naming the main reason, tied to the evidence above. For a FAIL, also
name the one change that would most likely have turned it into a pass.

## Report format

```markdown
# Operation Maltipoo report

**Overall:** <verdict> (<n>/4) · <mode>, <size> · time used MM:SS
<!-- TIMER-DISABLED: restore this line and delete the untimed one above it.
**Overall:** <verdict> (<n>/4) · <mode>, <size> · time used MM:SS · <submitted early | time ran out>
-->

| Dimension | Score | Evidence |
| :- | :- | :- |
| Problem solving | n | ... |
| Correctness | n | ... |
| Code quality | n | ... |
| Communication | n | ... |

## Item by item
<!-- For each key item: found? root cause or symptom fix? tests visible/hidden pass? one line. -->

## Top strengths
1. ... (each cites a line or decision)

## Top areas to improve
1. <line or decision> → what a stronger answer would do.

## Spot-check
<!-- The re-checked dimension, what was re-verified, and whether the score held. -->

## Result: PASS | FAIL
<!-- One sentence: the main reason. On FAIL, the one change most likely to have passed. -->
```
