# How Steward works

[First audit](../README.md#first-audit) · [Practice case](demo.md) · [Prompt library](playbook.md) · [Full design](../DESIGN.md)

Steward is a set of prompts and templates you use with a coding assistant. You start each step and track permissions and dates yourself. The CLI, scheduled checks and automatic pause controls are [planned](../README.md#roadmap).

## What you can do today

1. **Run a [read-only audit](../README.md#first-audit).** Pick one goal and identify the revision. Use existing files and reports only. Skip scripts, installs, secrets, edits and posting. Rank up to ten confirmed gaps and keep unverified leads separate. You can stop here.
2. **Decide what the evidence supports.** If the goal is met, record the baseline. If the result is unknown, [request the missing evidence](playbook.md#missing-evidence). If the goal is missed, confirm the finding has no owner or open fix before proceeding.
3. **Approve one [local fix](playbook.md#first-fix).** Fill in the [charter](../templates/charter.md) with allowed paths, checks, budget, review roles and rollback steps. Start on a clean review branch. The assistant stops at the diff, before committing, pushing, opening a pull request or merging.
4. **[Verify independently](playbook.md#verify-the-change).** Have someone other than the author compare the same measure before and after. The maintainer decides whether to merge. A one-off fix ends here. For recurring work, record the merge date and set a reminder for expiry 30 or 90 days later.
5. **Start each [weekly check](playbook.md#weekly-check) yourself.** Check dates and permissions first. Compare existing evidence with the last [digest](../templates/digest.md) or the original baseline. Keep this review read-only. Stop if paused, over budget, outside scope or past expiry, or if dates are unclear.
6. **[Renew or pause](playbook.md#renew-or-pause).** At expiry, stop work. Review changes in goals, ownership, dependencies and costs. Record fresh approval and dates before resuming.

## Proposed automation

The remaining sections describe the design. The proposed default is a weekly check plus an alert if CI breaks. Continuous monitoring still needs to prove its value against weekly checks.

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
    F -->|Fresh approval| C
    F -->|Pause| G[Stop work]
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
- **Escalation tiers.** Green items (docs, patch dependencies, proven small fixes) run inside the envelope. Amber items wait for a decision in the weekly digest and expire without approval. Red items stop at once, including a breaking API change, data loss, a security tradeoff, or a conflict with the Charter goal.
- **Consent expires.** Approval covers one lease. At renewal, Steward runs a drift check first: what changed in the repo, in its dependencies, and in your goals. Renewal needs a fresh Charter approval.
- **Rollback and kill switch.** Any lease can be paused in one instruction. The owner can revert the most recent merges as a group, and the decision log shows what to revert and why.
- **Review effort and reverts.** If weekly review time or the revert rate rises for two consecutive leases, reduce the scope of the next lease.

## What Steward will never do without you

- Merge to the default branch outside a fence you approved in the Charter.
- Change a public API, a proof strategy, or a product direction. Maintenance does not set direction.
- Publish, deploy, send, pay, or delete anything.
- Touch a secret, a credential, or a production system.
- Start work that another active run already owns.
- Continue past the end of a lease.
- Lower a health bound to make a report pass. Bounds change only when you approve a new Charter.

## Weekly report sample

Use the [digest template](../templates/digest.md) for a real review. This fictional example shows how missing evidence affects the overall result.

> **example-library · Day 21 of 30 · Revision abc1234 · Overall unknown**
>
> The build fell from 11 to 9 minutes, within the 10-minute limit. The required integration check has no result for this revision. The last green run covered an earlier commit.
>
> The release team owns the compiler issue. Recheck it next week. Three changes merged with no reverts. Review took 25 minutes. Spend is unknown.
>
> **Decision needed** — Can you share the integration report for abc1234?

Link each finding to its source. Record missing figures as unknown and ask for at most one decision.

## FAQ

**Can Steward start a repo?**

The current prompts assume an existing project. For practice without a repo, use the [sample audit](demo.md).

**Does Steward replace Handover?**

No. Handover covers one task. Steward applies the same approach to recurring maintenance.

**What happens when a fix stalls?**

Today, record the blocker and a recheck date in the charter’s decision log. The design proposes trying different approaches and escalating after a retry limit. It leaves the number of attempts open.

**What if someone else owns the issue?**

Record the owner and link to the open work. If ownership is unclear, stop and ask before editing.

**How do I stop it?**

Stop active tasks in your assistant and disable any schedules or access you configured separately. Keep open branches and the decision log for review. The proposed one-command pause is still on the roadmap.

**Which repos suit Steward best?**

Start with a goal you can check cheaply, such as a passing test suite or a build time limit. Keep subjective decisions under human review.
