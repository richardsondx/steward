<h1 align="center"><a href="https://steward.nshipyard.com/"><img src="assets/steward.png" width="100%" alt="Steward — a ranger owl keeping watch beside a lantern"></a></h1>

<p align="center"><strong>A caretaker for your repo. You set the rules.</strong></p>

<p align="center">
  <a href="https://steward.nshipyard.com/#audit">Build an audit prompt</a> ·
  <a href="#first-audit">Quick start</a> ·
  <a href="docs/demo.md">Try a sample</a> ·
  <a href="docs/playbook.md">Prompt library</a> ·
  <a href="templates/charter.md">Charter template</a> ·
  <a href="docs/workflow.md">How it works</a>
</p>

Steward is a set of prompts and templates for maintaining a repository with your coding assistant. Start with a read-only audit. Choose one fix, agree on limits, then ask a second reviewer to verify the result.

| Where are you starting? | Try this |
| --- | --- |
| I want to see how it works. | [Practice on three README links](https://steward.nshipyard.com/#practice) in a fictional project. |
| I have a repo to check. | [Build a prompt](https://steward.nshipyard.com/#audit) or [copy one below](#first-audit). |
| I’ve picked a fix. | [Set limits](templates/charter.md), [approve the local patch](docs/playbook.md#first-fix) and [verify it independently](docs/playbook.md#verify-the-change). |
| I’m coming back next week. | [Compare the latest evidence](docs/playbook.md#weekly-check) with your [last digest](templates/digest.md). |

**Nothing to install.** You start each step yourself. The website builds the prompt locally in your browser. Your coding assistant reads the project. A CLI and scheduled monitoring are [planned](#roadmap).

## First audit

**1. Open your project** in your coding assistant. Choose read-only access if available. If you’d like to practice without sharing a repo, [try the sample audit](docs/demo.md).

**2. Pick one goal.** The prompt below works as written for a project with CI. Swap the goal line to match your project.

| If you maintain… | Try this goal |
| --- | --- |
| A library | Every README example uses an exported API. |
| A docs site | Every local link in the getting-started guide resolves. |
| A web app | The last five production builds each finished within 10 minutes. |

**3. Paste this prompt.**

```text
Audit the current repository without changing anything.
Goal: All required CI checks pass on the latest default-branch commit.

Use only readable project files and existing reports. Do not run project
scripts, install packages, read secrets, edit files, or post anything.

1. Identify the revision and report the goal as met, missed, or unknown.
   Cite file paths and lines or run URLs. List evidence you cannot access.
2. Rank up to 10 confirmed gaps by impact. Check for existing owners or
   open fixes where visible. Keep unverified leads separate.
3. Draft a maintenance charter with the goal, baseline, allowed paths,
   exclusions, approval rules, and a time and spending cap.
4. Recommend one small unclaimed fix, a verification step, and a rollback.
   If evidence or ownership is unclear, ask for the missing information.
Stop for my review. This audit grants no permission to make changes.
```

**4. Check the result.** Open the evidence for the first finding. A workflow file tells you which tests should run. Only a result for the relevant commit tells you whether they passed.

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

1. [Copy the charter](templates/charter.md) and agree on limits before editing.
2. [Review the first fix](docs/playbook.md#verify-the-change) with someone other than the author.
3. [Run a weekly check](docs/playbook.md#weekly-check) and save a [short digest](templates/digest.md).
4. [Renew or pause](docs/playbook.md#renew-or-pause) when the term ends. Track dates and permissions yourself.

For the proposed automation, explore the [workflow and safety rules](docs/workflow.md), [FAQ](docs/workflow.md#faq), or [full design](DESIGN.md).

## Roadmap

1. Build the Steward kit and its check CLI, as a Handover job with its own proof.
2. Pilot a 30-day lease using pull requests only. Track merge rate, revert rate, weekly review time, and the health measures in the Charter.
3. Test the independence claim: inject known bugs and performance regressions, and record whether the verifier catches them without help.
4. Test whether continuous watching beats weekly runs on the same repo, on cost and fix latency. Adopt it only if the numbers support it.
5. Test the starter templates on a second project with different health checks.

[Website source and browser tests](website/README.md)

## License

[MIT](LICENSE).

## Author

**Richardson Dackam** · [GitHub](https://github.com/richardsondx)
