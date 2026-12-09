# Operation Maltipoo

An open-source [Claude Code](https://code.claude.com) skill for practicing entry-level
software engineering interviews for big tech roles. It's built for the AI era: you do real
engineering work with an AI assistant at your side, and you're graded on whether you
*understand* what you shipped, not just whether the tests went green.

## What a session looks like

1. Run `/operation-maltipoo`, then pick a **size**, a **mode** and a **stack**.
2. A generator agent builds a realistic codebase in `maltipoo-workspace/`, along with a hidden
   answer key.
3. A fixed **60-minute** clock starts when your task is shown. It can't be paused. You get
   reminders at 30, 10 and 5 minutes left.
4. You work in your own editor and terminal. When you want AI help, you ask in the chat, and
   a deliberately **weaker assistant** (Claude Haiku, medium effort) answers. It doesn't know
   the answers, and it can be wrong.
5. You explain your reasoning in `SUBMISSION.md`, then say "submit", or time runs out.
6. A fresh **grader agent** scores your work 1–4 on four dimensions, using the rubric, the
   answer key and hidden tests. It finishes with a hire recommendation.

| Choice | Options |
| :- | :- |
| Size | small, medium, large, very-large ([details](.claude/skills/operation-maltipoo/sizes.md)) |
| Mode | **Bug Hunt** (find and fix hidden bugs), **Feature Build** (implement tickets and write tests), **Ticket Triage** (prioritize and fix bugs reported as realistic tickets) ([details](.claude/skills/operation-maltipoo/modes.md)) |
| Stack | Python (pytest), Java (Maven + JUnit 5), C++ (CMake + CTest) ([details](.claude/skills/operation-maltipoo/stacks.md)) |

You can pass the choices directly: `/operation-maltipoo medium bug-hunt java`.

## Install

Requirements: Claude Code, `python3`, `git`, and the toolchain for the stack you pick:

- Python 3.10+ with `pytest`
- JDK 17+ with Maven
- a C++17 compiler with CMake 3.16+

**Recommended: a dedicated practice folder.** Make an empty directory, then copy this repo's
`.claude/` folder into it:

```bash
mkdir ~/maltipoo-practice && cd ~/maltipoo-practice
git clone https://github.com/narasimhanaidu33/operation-maltipoo /tmp/operation-maltipoo
cp -r /tmp/operation-maltipoo/.claude .
claude
```

Then type `/operation-maltipoo`. Accept the workspace trust prompt, because the skill's
hooks (timer and key guard) only run in a trusted folder.

To install it for all projects instead, copy `.claude/skills/operation-maltipoo` to
`~/.claude/skills/` and the three files in `.claude/agents/` to `~/.claude/agents/`.

## How it works

```
.claude/
├── skills/operation-maltipoo/
│   ├── SKILL.md          # the proctor: setup, timer, routing help, hand-off to grading
│   ├── sizes.md          # what each size means
│   ├── modes.md          # the three modes, SUBMISSION.md template, answer key schema
│   ├── stacks.md         # build and test setup for Python, Java and C++
│   ├── rubric.md         # 1–4 anchors, grading rules, report format
│   └── scripts/maltipoo.py  # session state, timer hook, answer-key guard hook
└── agents/
    ├── maltipoo-generator.md  # builds the codebase and the sealed answer key
    ├── maltipoo-assistant.md  # the learner's AI pair programmer (Haiku, medium effort)
    └── maltipoo-grader.md     # fresh agent that grades against rubric + key
```

- **Keeping the answer key secret.** The generator writes the key to `.maltipoo/key/`, and
  replies to the main session only with "READY". A `PreToolUse` hook denies any tool call
  that touches the key: the assistant is always blocked, and the main session is blocked for
  the whole interview. Only the grader reads the key, after the clock stops.
- **Timer.** `maltipoo.py start` records the start time when the task is shown. A
  `UserPromptSubmit` hook adds the time left to every message you send, which triggers the
  30, 10 and 5 minute reminders and the automatic submit at 0:00. Reminders arrive with your
  next message, because Claude can't interrupt you on its own.
- **Grading.** At submit, the workspace is committed and tagged `submission`. The grader
  diffs it against `baseline`, runs the visible and hidden tests on throwaway copies, reads
  `SUBMISSION.md`, and scores problem solving, correctness, code quality and communication.
  Each score cites evidence. Symptom fixes, edited tests and confident-but-wrong explanations
  are marked down. Partial credit goes to correct, specific hypotheses on unfinished work.
  The grader also spot-checks one of its own scores before reporting.
- **Low token use.** The grader reads the diff and the key, not the chat, and it grades once
  per attempt.

## Honest limitations

- **It's an honor system.** The hooks stop Claude from reading the key, but nothing stops
  you from opening `.maltipoo/` yourself. Don't, or the score means nothing.
- The grader only sees your code and `SUBMISSION.md`, not the conversation. Your written
  reasoning is your communication score.
- Generating large and very-large codebases takes a while and costs more tokens. That time
  is not on the clock.

## License

[MIT](LICENSE)
