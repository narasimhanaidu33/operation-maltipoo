#!/usr/bin/env python3
"""Operation Maltipoo session helper.

Keeps the session state, records time used and guards the answer key.

TIMER-DISABLED: the 60-minute limit, reminders and auto-submit at 0:00 are commented out
for now. Search this file for TIMER-DISABLED and uncomment those lines to restore them.

Subcommands:
  init <size> <mode> [--force]          Create .maltipoo/ and set phase=generating.
  start                                 Start the interview and record the start time (phase=interview).
  # TIMER-DISABLED: tick                UserPromptSubmit hook: print time left and reminders.
  status                                Print the time used (for Claude to check any time).
  stop                                  Record time used, snapshot the code, phase=grading.
  finish                                Mark the session done after grading.
  guard [--strict]                      PreToolUse hook: deny tool calls that touch the key.

State lives in $CLAUDE_PROJECT_DIR/.maltipoo/ (or the current directory if that is unset).
The answer key lives in .maltipoo/key/ and must never be shown to the learner or the
assistant agent while the interview is running.
"""

import json
import os
import subprocess
import sys
import time

# TIMER-DISABLED: uncomment to restore the 60-minute limit and reminders.
# DURATION_SECONDS = 60 * 60
# REMINDERS_MIN = (30, 10, 5)
SIZES = ("small", "medium", "large")
MODES = ("bug-hunt", "feature-build", "ticket-triage")
# Any tool input that mentions one of these is treated as an attempt to reach the key.
PROTECTED_MARKERS = (".maltipoo", "answer-key", "answer_key", "hidden_tests", "hidden-tests")


def project_dir():
    return os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def state_dir():
    return os.path.join(project_dir(), ".maltipoo")


def state_path():
    return os.path.join(state_dir(), "state.json")


def workspace_dir():
    return os.path.join(project_dir(), "maltipoo-workspace")


def load_state():
    try:
        with open(state_path()) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def save_state(state):
    os.makedirs(state_dir(), exist_ok=True)
    tmp = state_path() + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2)
    os.replace(tmp, state_path())


def fmt(seconds):
    seconds = max(0, int(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def normalize(value, allowed, aliases):
    v = value.strip().lower().replace("_", "-").replace(" ", "-")
    v = aliases.get(v, v)
    if v not in allowed:
        sys.exit(f"error: '{value}' is not one of: {', '.join(allowed)}")
    return v


def cmd_init(args):
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    if len(args) != 2:
        sys.exit("usage: maltipoo.py init <size> <mode> [--force]")
    size = normalize(args[0], SIZES, {"s": "small", "m": "medium", "l": "large"})
    mode = normalize(args[1], MODES, {"bughunt": "bug-hunt", "bug": "bug-hunt", "1": "bug-hunt",
                                       "feature": "feature-build", "featurebuild": "feature-build", "2": "feature-build",
                                       "triage": "ticket-triage", "tickettriage": "ticket-triage", "3": "ticket-triage"})
    old = load_state()
    if old and old.get("phase") not in ("done", None) and not force:
        sys.exit(f"error: a session is already in phase '{old.get('phase')}'. "
                 "Finish it, or re-run with --force to discard it.")
    if os.path.exists(workspace_dir()) and not force:
        sys.exit(f"error: {workspace_dir()} already exists. Rename or delete it first, "
                 "or re-run with --force to archive it.")
    if os.path.exists(workspace_dir()):
        os.replace(workspace_dir(), f"{workspace_dir()}.old-{int(time.time())}")
    if os.path.exists(state_dir()):
        os.replace(state_dir(), f"{state_dir()}.old-{int(time.time())}")
    os.makedirs(os.path.join(state_dir(), "key"), exist_ok=True)
    save_state({"phase": "generating", "size": size, "mode": mode,
                "created_at": time.time(), "reminders_sent": []})
    print(json.dumps({"size": size, "mode": mode,
                      "workspace": workspace_dir(), "key_dir": os.path.join(state_dir(), "key")}))


def cmd_start(_args):
    state = load_state()
    if not state or state.get("phase") != "generating":
        sys.exit("error: no session waiting to start. Run init and the generator first.")
    if not os.path.isdir(workspace_dir()):
        sys.exit("error: the workspace does not exist yet. The generator has not finished.")
    if not os.path.isfile(os.path.join(workspace_dir(), "TASK.md")):
        sys.exit("error: TASK.md is missing. The generator has not finished.")
    if not os.path.isfile(os.path.join(state_dir(), "key", "answer-key.json")):
        sys.exit("error: the answer key is missing. The generator has not finished.")
    now = time.time()
    # TIMER-DISABLED: restore these lines and delete the untimed ones below them.
    # state.update({"phase": "interview", "started_at": now, "deadline": now + DURATION_SECONDS,
    #               "reminders_sent": []})
    # save_state(state)
    # print(f"Clock started. 60:00 remaining. Deadline {time.strftime('%H:%M:%S', time.localtime(now + DURATION_SECONDS))} local time.")
    state.update({"phase": "interview", "started_at": now})
    save_state(state)
    print("Interview started. No time limit; time used is recorded.")


# TIMER-DISABLED: uncomment timer_lines and cmd_tick to restore the timer.
# def timer_lines(state, announce):
#     """Return the timer text. With announce=True, record reminders as sent."""
#     now = time.time()
#     remaining = state["deadline"] - now
#     elapsed = now - state["started_at"]
#     lines = [f"[Operation Maltipoo timer] {fmt(remaining)} remaining, {fmt(elapsed)} elapsed of 60:00."]
#     if remaining <= 0:
#         if announce:
#             state["phase"] = "time_up"
#             save_state(state)
#         lines.append("TIME IS UP. Do not help with or accept any more changes. Tell the learner time is up, "
#                      "then immediately run the 'Time up or submit' steps from the Operation Maltipoo skill.")
#         return lines
#     due = [m for m in REMINDERS_MIN if remaining <= m * 60 and m not in state.get("reminders_sent", [])]
#     if due:
#         smallest = min(due)
#         lines.append(f"REMINDER: start your reply by telling the learner they have about {smallest} minutes left.")
#         if announce:
#             state["reminders_sent"] = sorted(set(state.get("reminders_sent", [])) | set(due), reverse=True)
#             save_state(state)
#     return lines
#
#
# def cmd_tick(_args):
#     try:
#         sys.stdin.read()
#     except OSError:
#         pass
#     state = load_state()
#     if not state or state.get("phase") not in ("interview", "time_up"):
#         return
#     if state["phase"] == "time_up":
#         print("[Operation Maltipoo timer] Time is up. Run the 'Time up or submit' steps now; do not accept more work.")
#         return
#     print("\n".join(timer_lines(state, announce=True)))


def cmd_status(_args):
    state = load_state()
    if not state:
        print("No Operation Maltipoo session in this project.")
        return
    phase = state.get("phase")
    # TIMER-DISABLED: restore these lines and delete the untimed ones below them.
    # if phase == "interview":
    #     print("\n".join(timer_lines(state, announce=False)))
    # elif phase in ("grading", "done", "time_up") and "started_at" in state:
    #     used = state.get("elapsed_seconds", min(time.time(), state["deadline"]) - state["started_at"])
    #     print(f"Phase: {phase}. Time used: {fmt(used)} of 60:00.")
    # else:
    #     print(f"Phase: {phase}.")
    if "started_at" in state:
        used = state.get("elapsed_seconds", time.time() - state["started_at"])
        print(f"Phase: {phase}. Time used: {fmt(used)} (no time limit).")
    else:
        print(f"Phase: {phase}.")


def git(*args):
    return subprocess.run(["git", "-C", workspace_dir(), *args], capture_output=True, text=True)


def cmd_stop(args):
    state = load_state()
    if not state or state.get("phase") not in ("interview", "time_up"):
        sys.exit("error: no interview is running.")
    now = time.time()
    # TIMER-DISABLED: restore these lines and delete the untimed ones below them.
    # end = min(now, state["deadline"])
    # state.update({"phase": "grading", "ended_at": end, "elapsed_seconds": end - state["started_at"],
    #               "submitted_early": "--early" in args and now < state["deadline"]})
    end = now
    state.update({"phase": "grading", "ended_at": end, "elapsed_seconds": end - state["started_at"]})
    snapshot = "not taken (git unavailable or workspace is not a git repository)"
    if os.path.isdir(os.path.join(workspace_dir(), ".git")):
        git("add", "-A")
        r = git("-c", "user.name=maltipoo", "-c", "user.email=maltipoo@localhost",
                "commit", "--allow-empty", "-q", "-m", "submission")
        if r.returncode == 0:
            git("tag", "-f", "submission")
            snapshot = "committed and tagged 'submission' (diff against tag 'baseline')"
    state["snapshot"] = snapshot
    save_state(state)
    # TIMER-DISABLED: restore this print and delete the untimed one below it.
    # print(json.dumps({"time_used": fmt(state["elapsed_seconds"]), "submitted_early": state["submitted_early"],
    #                   "snapshot": snapshot}))
    print(json.dumps({"time_used": fmt(state["elapsed_seconds"]), "snapshot": snapshot}))


def cmd_finish(_args):
    state = load_state()
    if not state:
        sys.exit("error: no session.")
    state["phase"] = "done"
    save_state(state)
    print("Session marked done.")


def strings_in(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings_in(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings_in(v)


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
    sys.exit(0)


def cmd_guard(args):
    strict = "--strict" in args
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    text = "\n".join(strings_in(data.get("tool_input", {}))).lower()
    if not any(marker in text for marker in PROTECTED_MARKERS):
        return
    if strict or data.get("agent_type") == "maltipoo-assistant":
        deny("Operation Maltipoo: the assistant may not read or search the session's answer key or state.")
    state = load_state()
    if state and state.get("phase") in ("interview", "time_up"):
        deny("Operation Maltipoo: the answer key is sealed until the interview is over and grading starts.")


# TIMER-DISABLED: restore this mapping (it adds "tick") and delete the one below it.
# COMMANDS = {"init": cmd_init, "start": cmd_start, "tick": cmd_tick, "status": cmd_status,
#             "stop": cmd_stop, "finish": cmd_finish, "guard": cmd_guard}
COMMANDS = {"init": cmd_init, "start": cmd_start, "status": cmd_status,
            "stop": cmd_stop, "finish": cmd_finish, "guard": cmd_guard}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(__doc__)
    COMMANDS[sys.argv[1]](sys.argv[2:])
