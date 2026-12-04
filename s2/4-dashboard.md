# Session 2 · Questions from outside the team

Prompt 4

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 4

In the **Claude app**, not the Code tab: start a **new chat**. Attach four files from the folder `2-service-health`: `sync_runs.csv`, `ci_runs.csv`, `pull_requests.csv` and `about_the_data.txt`. Then copy the prompt into the message box and send it.

```
The team lead asked me whether our nightly sync is healthy. Attached are three exports, the run history, CI runs and pull requests, and about_the_data.txt, which explains them: read that first. Build a live dashboard called "Nightly sync: service health", but before you draw anything, check the three files against each other. Show missing data as missing, not as zero, and say so wherever you're inferring a cause. I'd like the nightly runs with result, run time and retries and the version changes marked, missing and stale runs, CI pass rate by week, and time to first review by size. Then tell me the three things the team should know, most serious first, with one number each.
```

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Make the dashboard refresh every weekday at 07:00 and flag any run that failed, read a stale export, or is missing.
```
