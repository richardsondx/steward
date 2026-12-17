# From audit to weekly review

[← First audit](../README.md#first-audit) · [Practice case](demo.md) · [Charter](../templates/charter.md) · [Digest](../templates/digest.md)

Start with [the link and goal](../START.md). These optional follow-ups preserve the same approval and verification requirements. In a new chat, include the latest audit, approved charter and relevant reports. Remove sensitive data first. These instructions depend on your assistant’s permissions. Keep access limited to what each step needs.

## Missing evidence

If your assistant can see the source but cannot see CI, share the relevant run summary with its commit ID, required checks and outcomes. Use this prompt before approving work.

```text
Reassess only the unknown checks from the audit using the attached evidence.
Match each result to the target revision. Flag stale or incomplete reports.
If a check remains unknown, name the smallest piece of evidence needed.
Keep this read-only and do not change the goal.
```

## First fix

Fill in the [charter](../templates/charter.md). Confirm the item has no owner or active fix. Start in a clean checkout on a new review branch. Replace the brackets and paste only when you approve the edit.

```text
I approve a local patch for [one finding] on [review branch] under the
attached charter. Check the branch, revision, working tree and scope first.
Stop if anything conflicts, if the problem no longer reproduces, or if
ownership is uncertain. Use only the checks I approved in the charter.

Make the smallest change that addresses the finding. Show the diff,
before/after evidence, remaining gaps and how to undo just this patch.
Stop before committing, pushing, opening a PR or merging.
```

## Verify the change

Use Handover supervised work for changes. Give a separate reviewer the goal, original evidence, proposed diff and approved checks. Keep the merge decision with the maintainer.

```text
Independently review this patch against the attached charter. Do not edit.
Check every changed path and look for weakened tests or relaxed thresholds.
Compare the same measure before and after. Use only approved checks.
Report pass, fail or unknown for each criterion with evidence. Separate
the result for this fix from overall repo health. Flag any missing proof.
```

If the patch passes, use your normal review and merge process. Record the merge commit and date. For recurring work, set the expiry date and a calendar reminder now.

## Weekly check

Start this manually each week while the agreement is active. Include the previous [digest](../templates/digest.md) or the original baseline for week one.

```text
Check the charter dates first. Stop if paused, expired or unclear.
Using existing reports and readable project files only, compare today's
revision with the previous baseline. Cite evidence for every result.
Separate new, resolved, already owned and unknown items. Report review
minutes, reverts and spend where known. Never treat missing data as zero.
Draft a short digest with at most one decision for me. Do not make changes.
```

## Renew or pause

At expiry, stop initiating work. To pause early, stop active tasks and disable any schedules or access you configured separately. Keep the decision log and open branches for review.

```text
Review the completed term using the charter and digests. Summarize changes
in goals, dependencies, ownership, review time, reverts and cost. Identify
permissions we can remove. Recommend pause or a revised 30- or 90-day
charter. Return a draft only. Do not resume work or assume renewal.
```

Record a fresh approval and dates before starting another term.
