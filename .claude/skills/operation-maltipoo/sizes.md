# Codebase sizes

Every size gets the same fixed 60 minutes. Bigger codebases test navigation and judgment
(what to read, what to ignore) more than typing speed, so the number of tasks grows slowly.

| Size | Source files | Lines of code (excl. tests) | Bug Hunt bugs | Feature Build tickets | Ticket Triage tickets |
| :- | :- | :- | :- | :- | :- |
| small | 3–6 | 250–500 | 2 | 1 (plus 1 stretch) | 2 |
| medium | 8–15 | 800–1,800 | 3 | 2 (plus 1 stretch) | 3 |
| large | 20–35 | 2,500–4,500 | 4 | 2 (plus 1 stretch) | 4 |
| very-large | 40–70 | 5,000–9,000 | 5 | 3 (plus 1 stretch) | 5 |

Guidance for the generator:

- Real structure, not padding: modules, a domain model, a service layer, I/O at the edges,
  configuration, logging, error types. Filler code that nobody calls is not allowed.
- Most of the code must be correct and unrelated to the tasks, so the learner has to find
  the right place instead of reading everything. The larger the size, the more true this is.
- Pick a believable domain: inventory, ride matching, rate limiter, library loans, payroll,
  calendar booking, URL shortener, order book, chat moderation queue, CSV report builder, etc.
  Vary it between sessions.
- Visible tests: 5–10 for small, growing to 30–60 for very-large. Visible tests must pass on
  correct code and must not reveal the hidden bugs by name.
- Generation of very-large codebases is slow and expensive. That time is not on the clock.
