# Operation Maltipoo

An open-source [Claude Code](https://code.claude.com) skill for practicing entry-level
software engineering interviews for big tech roles. It's built for the AI era: you do real
engineering work with an AI assistant at your side, and you're graded on whether you
*understand* what you shipped, not just whether the tests went green.

## What a session looks like

1. Run `/operation-maltipoo`, then pick a **size** and a **mode**.
2. A generator agent builds a realistic Python codebase in `maltipoo-workspace/`, along with a hidden
   answer key.
3. Your task is shown once the generator has finished. There is no time limit for now, but
   the time you use is recorded in the report.
<!-- TIMER-DISABLED: restore this step and delete the untimed one above it.
3. A fixed **60-minute** clock starts only after the generator has finished setting up the
   codebase, at the moment your task is shown. Generation time is never counted. The clock
   can't be paused, and you get reminders at 30, 10 and 5 minutes left.
-->
4. You work in your own editor and terminal. When you want AI help, you ask in the chat, and
   a deliberately **weaker assistant** (Claude Haiku 5.5, medium effort) answers. It doesn't know
   the answers, and it can be wrong.
5. You explain your reasoning in `SUBMISSION.md`, then say "submit".
6. A fresh **grader agent** (Claude Opus 5.5) scores your work 1–4 on four dimensions, using the rubric, the
   answer key and hidden tests. It finishes with a hire recommendation and a PASS/FAIL result.

| Choice | Options |
| :- | :- |
| Size | small, medium, large ([details](.claude/skills/operation-maltipoo/sizes.md)) |
| Mode | **Bug Hunt** (find and fix hidden bugs), **Feature Build** (implement tickets and write tests), **Ticket Triage** (prioritize and fix bugs reported as realistic tickets) ([details](.claude/skills/operation-maltipoo/modes.md)) |
| Language | Python only, tested with pytest ([details](.claude/skills/operation-maltipoo/python.md)) |

You can pass the choices directly: `/operation-maltipoo medium bug-hunt`.

## Install

Requirements: Claude Code, `git`, and Python 3.10+ with `pytest` (`pip install pytest`).

**Recommended: a dedicated practice folder.** Make an empty directory, then copy this repo's
`.claude/` folder into it:

```bash
mkdir ~/maltipoo-practice && cd ~/maltipoo-practice
git clone https://github.com/narasimhanaidu33/operation-maltipoo /tmp/operation-maltipoo
cp -r /tmp/operation-maltipoo/.claude .
claude
```

Then type `/operation-maltipoo`. Accept the workspace trust prompt, because the skill's
hooks (answer-key guard) only run in a trusted folder.

To install it for all projects instead, copy `.claude/skills/operation-maltipoo` to
`~/.claude/skills/` and the three files in `.claude/agents/` to `~/.claude/agents/`.

## How it works

```
.claude/
├── skills/operation-maltipoo/
│   ├── SKILL.md          # the proctor: setup, routing help, hand-off to grading
│   ├── sizes.md          # what each size means
│   ├── modes.md          # the three modes, SUBMISSION.md template, answer key schema
│   ├── python.md         # Python project layout and pytest setup
│   ├── rubric.md         # 1–4 anchors, grading rules, report format
│   └── scripts/maltipoo.py  # session state, time used, answer-key guard hook
└── agents/
    ├── maltipoo-generator.md  # builds the codebase and the sealed answer key (Sonnet 5.5)
    ├── maltipoo-assistant.md  # the learner's AI pair programmer (Haiku 5.5, medium effort)
    └── maltipoo-grader.md     # fresh agent that grades against rubric + key (Opus 5.5)
```

- **Keeping the answer key secret.** The generator writes the key to `.maltipoo/key/`, and
  replies to the main session only with "READY". A `PreToolUse` hook denies any tool call
  that touches the key: the assistant is always blocked, and the main session is blocked for
  the whole interview. Only the grader reads the key, after you submit.
- **Timer (disabled for now).** `maltipoo.py start` records the start time when the task is
  shown, and `stop` records the time used. The 60-minute limit, reminders and automatic submit
  are commented out. Search the repo for `TIMER-DISABLED` and uncomment those blocks to
  restore them.
<!-- TIMER-DISABLED: restore this item and delete the one above it.
- **Timer.** `maltipoo.py start` records the start time when the task is shown. A
  `UserPromptSubmit` hook adds the time left to every message you send, which triggers the
  30, 10 and 5 minute reminders and the automatic submit at 0:00. Reminders arrive with your
  next message, because Claude can't interrupt you on its own.
-->
- **Models.** Each agent pins a full model ID: generator `claude-sonnet-5-5`, assistant
  `claude-haiku-5-5`, grader `claude-opus-5-5`. On Amazon Bedrock, Google Cloud or Microsoft
  Foundry, change the `model` field in `.claude/agents/` to your provider's ID for that model.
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
- Generating a large codebase takes a while and costs more tokens. That time
  is not counted in time used.

## License

[MIT](LICENSE)
