# Codebase sizes

<!-- TIMER-DISABLED: restore this sentence and delete the untimed one below it.
Every size gets the same fixed 60 minutes.
-->
Every size is meant to take about an hour (there is no time limit for now). Bigger codebases test navigation and judgment
(what to read, what to ignore) more than typing speed, so the number of tasks stays the same
across sizes.

| Size | Source files | Lines of code (excl. tests) | Bug Hunt bugs | Feature Build tickets | Ticket Triage tickets |
| :- | :- | :- | :- | :- | :- |
| small | 5–8 | 400–900 | 4–5 | 1–2 | 2–3 |
| medium | 8–15 | 900–2,000 | 4–5 | 1–2 | 2–3 |
| large | 20–35 | 2,500–4,500 | 4–5 | 1–2 | 2–3 |

Guidance for the generator:

- Real structure, not padding: modules, a domain model, a service layer, I/O at the edges,
  configuration, logging, error types. Filler code that nobody calls is not allowed.
- Most of the code must be correct and unrelated to the tasks, so the learner has to find
  the right place instead of reading everything. The larger the size, the more true this is.
- Pick a believable domain: inventory, ride matching, rate limiter, library loans, payroll,
  calendar booking, URL shortener, order book, chat moderation queue, CSV report builder, etc.
  Vary it between sessions.
- Visible tests: 8–15 for small, growing to 25–40 for large. Visible tests must pass on
  correct code and must not reveal the hidden bugs by name.
- Generating large codebases is slower and more expensive. That time is not counted in time used.
