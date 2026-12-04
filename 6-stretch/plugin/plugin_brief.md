# Brief: ship the team's set-up as a plugin (sample)

Package what the team built in Session 1 so that a new developer gets it with one command, and gets updates the same way.

## What you have

- `starter/`: the `/ticket` skill, the hook script that protects two files, and the read-only config auditor. Use your own from Session 1 if you prefer.
- `contributed-skill/wifi-voucher`: a skill a colleague wants to add. Review it as you would review a pull request.

## What to build

One marketplace, a folder that will become a git repository, with one plugin:

```
karma-claude/
  .claude-plugin/marketplace.json
  plugins/
    karma-it/
      .claude-plugin/plugin.json
      skills/ticket/SKILL.md
      agents/config-auditor.md
      hooks/hooks.json
      hooks/protect_files.py
      README.md
```

The hook in `hooks/hooks.json` must find its script inside the plugin's own folder, wherever the plugin is installed.

## Done means

- `claude plugin validate` passes for the marketplace folder and for the plugin.
- Claude Code started in `lotus-ops` with `--plugin-dir` on `karma-it` shows `/karma-it:ticket`, and the hook blocks an edit to `config/production.json`.
- You can say whether `wifi-voucher` goes in, and why.
