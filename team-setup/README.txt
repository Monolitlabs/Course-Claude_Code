The team's hook (sample)

protect_files.py     A PreToolUse hook. It blocks Claude's Edit and Write tools on config/production.json and on .env files,
                     and tells Claude why. It does not see shell commands.
hook-settings.json   The entry that turns it on. It goes in lotus-ops/.claude/settings.json, and the script goes in
                     lotus-ops/.claude/hooks/protect_files.py.

Install it in Session 1, in the last block, with Prompts 4 to 4c in s1/4-team-rules.md (branch prompt). Read the script before you do:
a hook runs on your laptop every time Claude edits a file.
