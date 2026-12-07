# Session 2 · Questions from outside the team

Prompt 4

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## First, see it yourself

Open `2-service-health/about_the_data.txt` and `2-service-health/sync_runs.csv` (on GitHub, branch `s2`). A run whose `result` is "ok": does that tell you the partners got today's availability? Which column would? What should a night with no row at all look like on a chart?

## Prompt 4

*Claude Code feature:* Claude Code works on data, not only code: it reads the exports, runs a short Python script to check them (you see and allow each command), writes one HTML file, and opens it. The checks are a script you can read and run again, not a claim.

**New session** in the environment `lotus-ops-s2`. Mode **Manual**: it runs scripts and writes a file. Allow each Python command once, and the file write.

```
The team lead asked me whether our nightly sync is healthy, and they don't read code. The data is in ../2-service-health: the run history, CI runs and pull requests, and about_the_data.txt, which explains them: read that first. Before you draw anything, check the three files against each other with a short Python script that uses only the standard library, and show me what you checked. Show missing data as missing, not as zero, and say so wherever you're inferring a cause. Then write one self-contained HTML page, reports/service-health.html, titled "Nightly sync: service health", with no outside libraries or links: the nightly runs with result, run time and retries and the version changes marked, missing and stale runs, CI pass rate by week, and time to first review by size. Don't commit anything. Open the page in my browser, then tell me the three things the team should know, most serious first, with one number each.
```

**Check it yourself.**
- Did Claude show its checks before it wrote the page? Read one: does it hold?
- Runs with result "ok" that read an old export: counted as successes, or flagged?
- Is a night with no run shown as missing, or as a zero or a silent gap?
- Which causes are inferred, and does the page say so?
- Does the answer match what you noted in "See it yourself"?

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Turn the checks and the page into one script, reports/make_service_health.py, standard library only, that rebuilds reports/service-health.html from the three files in ../2-service-health, so anyone on the team can rerun it and see the same numbers. Run it once to show it works. Don't commit anything.
```
