#!/usr/bin/env python3
"""PreToolUse hook: blocks edits to files that only change through the change process.

Claude Code sends the tool call as JSON on standard input. Exit code 2 blocks the call,
and whatever is written to standard error is shown to Claude as the reason.
This covers the Edit and Write tools only. A shell command can still change a file,
so pair this hook with permission rules and the sandbox.
"""
import json
import os
import sys

PROTECTED_PATHS = ("config/production.json",)


def relative(file_path, project_dir):
    path = file_path.replace("\\", "/")
    root = (project_dir or "").replace("\\", "/").rstrip("/")
    if root and path.startswith(root + "/"):
        path = path[len(root) + 1:]
    while path.startswith("./"):
        path = path[2:]
    return path


def is_protected(path):
    name = path.rsplit("/", 1)[-1]
    if name == ".env.example":
        return False
    if name == ".env" or name.startswith(".env."):
        return True
    return any(path == p or path.endswith("/" + p) for p in PROTECTED_PATHS)


def main():
    try:
        call = json.load(sys.stdin)
    except ValueError:
        return 0
    file_path = (call.get("tool_input") or {}).get("file_path") or ""
    path = relative(file_path, os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd"))
    if file_path and is_protected(path):
        sys.stderr.write("Blocked: %s is protected. It only changes through the change process (CONTRIBUTING.md, rule 4). "
                         "Do not try another way to change it. Tell the user what needs to change and why.\n" % path)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
