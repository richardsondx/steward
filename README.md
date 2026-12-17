<h1 align="center"><a href="https://steward.nshipyard.com/"><img src="assets/steward.png" width="100%" alt="Steward — a ranger owl keeping watch beside a lantern"></a></h1>

<p align="center"><strong>A caretaker for your repo. You set the rules.</strong></p>

<p align="center">
  <a href="https://steward.nshipyard.com/#audit">Choose a goal</a> ·
  <a href="#first-audit">Quick start</a> ·
  <a href="docs/demo.md">Try a sample</a> ·
  <a href="docs/playbook.md">Prompt library</a> ·
  <a href="templates/charter.md">Charter template</a> ·
  <a href="docs/workflow.md">How it works</a>
</p>

## First audit

**Paste the Steward link and one goal into your coding assistant with your project open.** No installation, keys or configuration for Steward. Replace the second line with what you want to keep healthy.

```text
Use https://github.com/richardsondx/steward (START.md) for a read-only audit of my project with independent Handover review.
Goal: All required CI checks pass on the latest default-branch commit.
```

**For agents** — Follow [START.md](START.md) now on the active project. Discover the baseline, request fresh [Handover](https://github.com/richardsondx/handover) verification and return a read-only report. If isolation or evidence is unavailable, mark the finding **Unverified**. Never count self-review.

| What you get | Example |
| --- | --- |
| Baseline | 1 of 3 README links works at this commit. |
| Independent check | A fresh reviewer confirms the count. The goal is still missed. |
| One next step | Fix Install. Pat already owns Help. No files changed. |

Try [another goal](https://steward.nshipyard.com/#audit) or [practice on a sample](docs/demo.md). For [law.nshipyard.com](https://law.nshipyard.com/), [trace published counts to source and review evidence](START.md).

**Check the result.** Open the evidence for the first finding. A workflow file tells you which tests should run. Only a result for the relevant commit tells you whether they passed.

| Result | Your next move |
| --- | --- |
| Met | Record the baseline and choose when to check again. |
| Missed | Confirm who owns the problem, then [scope one fix](docs/playbook.md#first-fix). |
| Unknown | Provide the missing report or [narrow the question](docs/playbook.md#missing-evidence). |

### What a useful finding looks like

In the [Trailhead exercise](docs/demo.md), only **1 of 3** local README links works. The Install link points to a missing file. The Help link is broken too, but Pat already has a fix open.

Fix only the Install link after approval. A second reviewer should find **2 of 3** working links. Keep the original goal open until the Help link also works.

## Keep it going

A **charter** records what healthy means and what the assistant may touch. A **lease** sets an end date for that agreement. For a recurring routine, choose 30 or 90 days beginning when you merge the first reviewed fix.

1. [Review the draft charter](templates/charter.md) and agree on limits before editing.
2. [Review the first fix](docs/playbook.md#verify-the-change) through Handover’s supervised workflow.
3. [Run a weekly check](docs/playbook.md#weekly-check) and save a [short digest](templates/digest.md).
4. [Renew or pause](docs/playbook.md#renew-or-pause) when the term ends. Scheduling requires explicit permission and a capable host.

For the proposed automation, explore the [workflow and safety rules](docs/workflow.md), [FAQ](docs/workflow.md#faq), or [full design](DESIGN.md).

## Roadmap

1. Expand the audit bridge into a standalone maintenance CLI, as a Handover job with its own proof.
2. Pilot a 30-day lease using pull requests only. Track merge rate, revert rate, weekly review time, and the health measures in the Charter.
3. Test the independence claim: inject known bugs and performance regressions, and record whether the verifier catches them without help.
4. Test whether continuous watching beats weekly runs on the same repo, on cost and fix latency. Adopt it only if the numbers support it.
5. Test the starter templates on a second project with different health checks.

[Website source and browser tests](website/README.md)

## License

[MIT](LICENSE).

## Author

**Richardson Dackam** · [GitHub](https://github.com/richardsondx)
