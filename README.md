<h1 align="center"><img src="assets/steward.png" width="100%" alt="Steward — a ranger owl keeping watch beside a lantern"></h1>

<p align="center"><strong>A caretaker for your repo. You set the rules.</strong></p>

<p align="center">
  <a href="#start-with-a-read-only-audit">Run an audit</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="DESIGN.md">Design</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

A build that took six minutes now takes twelve. Which change slowed it down? Who’s already looking into it? What would prove it’s fixed?

Steward gives your coding assistant a maintenance routine. You define what healthy means for your repo, decide which files are in bounds, and review the first fix. After 30 or 90 days, you decide whether to renew.

> **Available today** — Run the read-only audit below with your coding assistant. The Steward kit, CLI, and automated monitoring are [on the roadmap](#roadmap).

## Start with a read-only audit

Give a coding assistant access to a repository you maintain. Replace the bracketed text with your repository and goal, then paste this prompt.

```text
Audit [repository URL or local path] using Stage 1 of Steward.
Goal: [one sentence, such as keeping CI green and builds under 10 minutes].

Inspect the repository and available CI results without changing anything.
Report the baseline, including any checks you could not verify.
Rank up to 10 maintenance gaps by impact and link each to evidence.
Draft a charter with measurable health bounds, allowed paths, exclusions,
a spending limit, and actions that require my approval.
Stop for review. Do not edit files, commit, or open pull requests.
```

Review the proposed bounds against your baseline. Once you approve the charter, choose one small fix for a review branch. The proposed lease starts when you merge that fix.

## Example prompts for the planned workflow

Start a new repo for Steward to maintain:

```text
Use Steward to start and maintain a new repo called [name].
Goal: [one sentence].
Set up the Charter, CI, and baseline in the first lease, then maintain it under that Charter.
```

Renew or pause a lease:

```text
Use Steward to renew the lease on [repo] for 30 days, with a drift check first.
Or: Use Steward to pause the lease on [repo]. Stop all watch runs. Keep the decision log.
```

## How it works

The proposed workflow starts with a charter and a lease. Weekly checks continue until the lease expires.

**Stage 1: Charter.** Steward reads the repo and returns a baseline and a draft Charter. The baseline records what passes, what fails, build and test times, dependency state, and known gaps. The Charter states what "maintained" means for this repo, the top gaps in rank order, what Steward may touch, and what it may not touch. Maintenance begins only after you approve the Charter.

**Stage 2: Lease.** You set three controls: autonomy (suggest, pull request, or auto-merge inside a proven fence), risk (conservative or balanced), and noise (weekly digest or alerts only). Steward then makes one small first fix on a branch. The lease starts when you merge that fix. A lease lasts 30 or 90 days and then expires.

```mermaid
flowchart LR
    A[Owner] --> B[Stage 1: Charter<br/>audit and baseline]
    B --> C[Stage 2: Lease<br/>30 or 90 days]
    C --> D[Weekly loop]
    D --> D1[Watch: CI, issues, deps, perf]
    D1 --> D2[Audit gap: reproduce it,<br/>check for duplicates]
    D2 --> D3[Fix on a review branch]
    D3 --> D4[Verify: author, verifier,<br/>and judge stay separate]
    D4 --> D5[Report: weekly digest]
    D5 --> D
    D --> E[Lease ends]
    E --> F[Drift check and renewal<br/>or pause]
    F --> C
```

## How Steward uses Handover

[Handover](https://github.com/richardsondx/handover) is a workflow for completing a single task. You approve a plan and agree on what evidence will show the work is complete. Handover then carries out the plan and reports the evidence or explains what blocked the work.

Steward applies that approach to recurring maintenance. For example, if a build exceeds the time limit in your Charter, Steward can use Handover to investigate the slowdown and verify a fix. Once the build is back within the limit, that task ends. Steward keeps checking build times until the lease expires.

## Health predicate

A finish predicate says: done when X is true. A repo does not stay done. It regresses when a dependency moves, a test goes flaky, or a proof breaks under a new toolchain.

So Steward uses a health predicate: a set of bounds the repo must stay inside for the whole lease. Each weekly run measures the repo against those bounds. A value outside its bound becomes a gap, ranked and audited like any other gap.

For example, a library maintainer might choose these bounds.

- CI passes on the default branch.
- The full build takes at most 10 minutes.
- No critical bug stays open for more than 7 days.

Choose checks that reflect your project. A Lean library might require zero unfinished proofs. A web service might set a latency limit. Keep changes that need subjective judgment under human review.

## Planned capabilities

- **Takeover audit.** Repo map, baseline snapshot, and a list of secrets and permissions Steward can reach and must never touch.
- **Watch.** Issues, TODOs, failing CI, stale dependencies, flaky tests, performance regressions, security notices, upstream changes.
- **Gap audit.** A gap enters the backlog only after it reproduces. Steward also checks whether another active run or person already owns it. Duplicates get an owner name and a watch entry, not a second fix.
- **Planning.** The backlog is ranked by impact, risk, effort, fit with the Charter goal, and unblock value. Prerequisites go first.
- **Execution.** One branch and one pull request per item. Small commits, one item per commit.
- **Verification.** The author of a change never verifies it, and the verifier never judges it. Mechanical gates run first: CI, types, lint, benchmarks. The judge checks the result against the Charter, not only against the tests.
- **Memory.** A durable decision log records why each item was picked, tried, rejected, or merged. A repo knowledge file records module purpose and known pitfalls, so a later run does not repeat an earlier mistake.
- **Reporting.** A health card, a weekly digest, and a cost ledger with time and spend per fix.

## Safety model

- **Envelope per lease.** The Charter names the paths Steward may touch, the spend cap, merge rights, and banned actions. Work outside the envelope stops and asks.
- **Branches by default.** Steward proposes changes on review branches and pull requests. Direct commits and auto-merge apply only inside a fence that the Charter defines and a first lease has proven.
- **Escalation tiers.** Green items (docs, patch dependencies, proven small fixes) run inside the envelope. Amber items batch into the weekly digest for one decision. Red items stop at once: a breaking API change, data loss, a security tradeoff, or a conflict with the Charter goal.
- **Consent expires.** Approval covers one lease. At renewal, Steward runs a drift check first: what changed in the repo, in its dependencies, and in your goals. Renewal needs a fresh Charter approval.
- **Rollback and kill switch.** Any lease can be paused in one instruction. Merges made under a lease can be reverted as a set, and the decision log shows what to revert and why.
- **Kill metrics.** Two numbers shrink a lease on their own: your review time per week, and the revert rate. If either rises for two leases in a row, autonomy drops a level at renewal until both numbers recover.

## What Steward will never do without you

- Merge to the default branch outside a fence you approved in the Charter.
- Change a public API, a proof strategy, or a product direction. Maintenance does not set direction.
- Publish, deploy, send, pay, or delete anything.
- Touch a secret, a credential, or a production system.
- Start work that another active run already owns.
- Continue past the end of a lease.
- Lower a health bound to make a report pass. Bounds change only when you approve a new Charter.

## Weekly report sample

```text
Steward weekly digest: example-library, lease day 21 of 30

Health: CI green. Build 9 min (bound: 10 min). Deps: 1 stale.
Shipped: 3 pull requests merged. 2 gaps closed. 0 reverts.
Blocked: 1 gap parked to Jan 5. The parser fails under the new compiler.
Owned elsewhere: 1 gap. The release team owns it. Steward watches only.
Next 3: update a dependency, fix a flaky parser test, refresh README examples.
One decision for you: raise the build bound to 12 min, or split the build? Reply A or B.
Cost this week: [recorded in the ledger, per fix].
```

Each claim in a digest links to a commit, a test run, or a benchmark. A digest asks for at most one decision.

## FAQ

**Can Steward start a repo?**
The design supports this. Say "use Steward to start and maintain [name]" and give one goal sentence. Steward creates the repo under a Charter from day 1: CI, a baseline, health bounds, and a decision log are set up inside the first lease, and the first commit is the Charter itself, on a branch you review.

**Does Steward replace Handover?**
No. Handover runs finite jobs with a proof of done. Steward holds a standing contract and calls Handover for large jobs inside a lease.

**What happens when Steward gets stuck?**
It tries a second route, then a third. After three distinct routes fail on the same item, it parks the item with a recheck date and the reason, and moves to the next gap. A parked item is reported as parked, never as done.

**What if Steward and another agent work on the same repo?**
The gap audit checks for an existing owner before any fix starts. If an item is owned, Steward records the owner and watches.

**How do I stop it?**
Say "pause the lease on [repo]". Watch runs stop, open branches stay as they are, and the decision log stays readable. Say "end the lease" to close it with a final report.

**Which repos suit Steward first?**
Repos with a cheap oracle: a compiler, a test suite, or a benchmark that settles whether a change helped. The weaker the oracle, the lower the autonomy in the Charter.

## Roadmap

1. Build the Steward kit and its check CLI, as a Handover job with its own proof.
2. Pilot a 30-day lease using pull requests only. Track merge rate, revert rate, weekly review time, and the health measures in the Charter.
3. Test the independence claim: inject known bugs and performance regressions, and record whether the verifier catches them without help.
4. Test whether continuous watching beats weekly runs on the same repo, on cost and fix latency. Adopt it only if the numbers support it.
5. Publish the lease and Charter templates so another owner can run Steward on a repo with a different oracle.

## License

[MIT](LICENSE).

## Author

**Richardson Dackam** · [GitHub](https://github.com/richardsondx)
