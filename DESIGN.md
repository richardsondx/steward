# Steward — Proposed automation design

> **Design proposal.** Today you run Steward manually with your coding assistant. See the [current workflow](docs/workflow.md#what-you-can-do-today) for supported steps. The automation below has not shipped.

Steward adapts the Handover workflow for recurring repository maintenance.
The repository owner or a designated maintainer sets the goals and approves the scope. This document calls that person the owner.
The owner grants a lease, with a charter, for 30 or 90 days.
Steward keeps the repo inside a health range during the lease.
Steward never owns the repo for an unlimited time.

## Maintenance workflow
### Stage 1 — Charter and takeover audit
- The owner gives one line: repo, plus one goal sentence.
- Steward reads the repo in silence: build, tests, issues, TODOs, commits, deps, perf.
- Steward returns a baseline: what passes, what fails, perf numbers, known gaps.
- Steward returns a charter: what maintained means for this repo, top 10 gaps ranked, what it will touch, what it will not touch.
- The owner approves or edits the charter in plain words.
### Stage 2 — Lease and standing run
- The owner picks 3 sliders only: autonomy, risk, noise.
- Autonomy: suggest, pull request, auto-merge inside a proven fence.
- Risk: conservative or balanced.
- Noise: weekly digest, or alerts only.
- Steward runs a dry-run first fix: one small pull request, full audit trail, rollback note.
- The lease starts after the owner merges that first fix.
- The lease renews only after a drift check and a new charter approval.

## Health bounds
- A finish predicate says: done when X is true.
- A health predicate says: stay inside these bounds for the lease.
- For example, CI must pass, builds must finish within 10 minutes, and critical bugs must close within 7 days. The owner selects bounds the project can measure.
- A lease ends with a renewal report, not a done claim.

## Capabilities
### Takeover and audit
- Repo map: build, tests, deps, owners, dead code, debt, hidden rules.
- Baseline snapshot: tests, perf, coverage, lint, known failures.
- Goal intake: intent, non-goals, style, risk, into a signed charter.
- Secrets and permissions list: what it can reach, what it must never touch.
### Watch and gap detection
- Gap scanner: issues, TODOs, failing CI, stale deps, flaky tests, perf drops, security notices, upstream changes.
- Gap auditor: a gap must reproduce and must not duplicate tracked work before it enters the backlog.
- Drift detector: docs vs code, types vs runtime, README claims vs results.
### Planning
- Ranked backlog: impact, risk, effort, goal fit, unblock value.
- Dependency order: prerequisites land first.
- Balance rule: bugs and perf keep a set share, features do not starve maintenance.
### Execution
- One branch and one pull request per item, small commits, clean messages.
- Regular small commits, no giant dumps.
- Self-healing retries with a new route, then escalation after N attempts.
### Verification
- Author, verifier, and judge stay separate, as in Handover.
- Mechanical gates first: CI, types, lint, benchmarks.
- The judge checks the charter, not only the tests.
### Safety
- Approved tradeoff envelope per lease: paths, spend, merge rights, prod bans.
- Rollback and kill switch: revert last N merges, pause all watchers at once.
- Escalation ladder: auto for low risk, batched approval for medium, ask now for breaking, security, or public API changes.
### Memory and state
- Durable decision log: why each item was picked, tried, rejected, or merged.
- Repo knowledge graph: module purpose, pitfalls, "do not touch X because Y".
- Seen state: scanned, in progress, blocked, waiting on owner.
### Reporting
- Health card: tests, perf, deps, security, traffic light.
- Weekly digest: shipped, blocked, next 3, at most one decision for the owner.
- Cost and value ledger: time and spend per fix vs impact.

## Essential capabilities
- Gap scanner. Without it, Steward is a task runner, not a maintainer.
- Takeover map plus baseline. Without it, first commits break hidden rules.
- Independent verifier plus judge. Without it, errors compound in silence.
- Envelope plus rollback. Without it, the owner will not grant merge rights.
- Durable decision log. Without it, each run repeats old mistakes.

## First principles challenge
- Claim 1: Gaps are findable without the owner. Test: audit a repository for 30 days, then compare the findings with an independent list from its maintainer.
- Claim 2: Owner goals stay stable. Status: weak. Goals drift, so the charter renews each lease.
- Claim 3: A cheap oracle for "better" exists. Status: strongest for Lean. Lean compiles, proofs check, benchmarks give truth. Weakest for UX and product repos.
- Claim 4: Autonomous commits give net value. Test: 50 pull requests, measure merge rate, revert rate, owner minutes saved.
- Claim 5: Generation and verification stay independent. Test: introduce known bugs and performance regressions in a test branch, the verifier must catch them cold.
- Claim 6: Maintenance stays separate from direction. Fence it: no public API or proof-strategy change inside a lease.
- Claim 7: Continuous watching beats weekly runs. Status: unproven. Default is weekly runs, plus a CI-break alert. Prove this claim before paying for constant watch.
- Claim 8: Trust compounds. Status: not a default. The lease shrinks if review time or revert rate rises for 2 leases.

## What breaks when time is infinite
- Predicate: a repo regresses, so done never stays done.
- Dead end: a dead end today may open next month, so Steward parks the item with a re-check date.
- Budget: each run is cheap, the total over years is not, so each lease has its own cap.
- Approval: consent decays as context changes, so approval expires with the lease.

## User experience
- Start: one line, "use Steward to maintain [repo]", plus one goal sentence. No config form.
- First fix: one small pull request earns trust before the lease goes live.
- Weekly: one digest, same time, shipped, blocked, next 3, at most one ask.
- Amber items batch into the weekly digest. Silence on an amber item means it expires, it does not apply.
- Red items stop at once: breaking API, data loss, security tradeoff, goal conflict.
- Each claim in the digest links to a commit, a test run, or a benchmark.

## Pilot plan

Choose a repository with reliable tests or benchmarks. Agree on health bounds with its maintainer and record the baseline before proposing any fixes.

Run a 30-day lease with pull requests only. Track merge rate, revert rate, weekly review time, and the project’s health measures. At renewal, ask the maintainer whether the fixes justified the review time and cost.

## Open work

- Build the Steward kit and a CLI for checking the charter and lease.
- Test whether an independent verifier catches known regressions.
- Compare continuous monitoring with weekly checks on cost and time to fix.
