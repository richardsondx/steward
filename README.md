# Steward

Steward is a repo caretaker: you give it a repository and a goal, and it keeps that repository inside agreed health bounds, on a renewable lease, with every change proposed on a review branch.

## Say this

Maintain an existing repo:

```text
Use Steward to maintain github.com/richardsondx/physics-in-lean.
Goal: keep CI green, hold the sorry count at zero, and close audited gaps in rank order.
Start with Stage 1. Do not commit anything yet.
```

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

Steward runs in two stages, then loops.

**Stage 1: Charter.** Steward reads the repo and returns a baseline and a draft Charter. The baseline records what passes, what fails, build and test times, dependency state, and known gaps. The Charter states what "maintained" means for this repo, the top gaps in rank order, what Steward may touch, and what it may not touch. Nothing runs until you approve or edit the Charter.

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

## How it differs from Handover

Steward is built on [Handover](https://github.com/richardsondx/handover), which runs one finite job.

- Handover ends when its proof of done passes. Steward has no finish line; it holds a health range for the length of a lease.
- Handover approves one plan. Steward approves a Charter, and that approval expires with the lease, because goals and context drift.
- Handover reports a result or a dead end. Steward reports weekly, parks blocked items with a recheck date, and reports again at renewal.
- Handover is the engine for single jobs inside Steward. A large fix inside a lease can run as its own Handover job, with its own proof of done.

## Health predicate

A finish predicate says: done when X is true. A repo does not stay done. It regresses when a dependency moves, a test goes flaky, or a proof breaks under a new toolchain.

So Steward uses a health predicate: a set of bounds the repo must stay inside for the whole lease. Each weekly run measures the repo against those bounds. A value outside its bound becomes a gap, ranked and audited like any other gap.

Example, for Physics in Lean:

- CI is green on the default branch.
- The sorry count is 0.
- Full build time stays at or below the baseline recorded in the Charter.
- No critical bug stays open for more than 7 days.
- Every library repo in the index has a working CI workflow and a README badge that matches it.

Physics in Lean is the first test case for a reason. Lean gives a cheap oracle for "better": code compiles or it does not, a proof checks or it does not, and a benchmark gives a number. Domains with a weak oracle, such as product UX, get a smaller autonomy setting in the Charter, not a larger one.

## Capabilities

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
Steward weekly digest: physics-in-lean, lease day 21 of 30

Health: CI green. Sorry count 0. Build 41 min (bound: 45 min). Deps: 1 stale.
Shipped: 3 pull requests merged. 2 gaps closed. 0 reverts.
Blocked: 1 gap parked to Jan 5. KerrMetric.lean fails under the new toolchain.
Owned elsewhere: 1 gap. The expansion run owns it. Steward watches only.
Next 3: update Mathlib pin, fix flaky test in lean-mass-gap, refresh README counts.
One decision for you: raise the build bound to 50 min, or split the build? Reply A or B.
Cost this week: [recorded in the ledger, per fix].
```

Each claim in a digest links to a commit, a test run, or a benchmark. A digest asks for at most one decision.

## Status

Honest status, December 2, 2026:

- Design v1 is written and approved. It is in `steward-design-v1.md` in the design record.
- The first Stage 1 audit, on Physics in Lean, is done. It covers the hub repo and its library repos, checked live.
- No repo is under a live lease yet.
- The Steward kit is not built yet. There is no Steward check CLI yet.
- Continuous watching is untested. The current design uses weekly runs plus a CI break alert, and treats constant watching as a claim to prove, not a feature to list.

## FAQ

**Can Steward start a repo?**
Yes. Say "use Steward to start and maintain [name]" and give one goal sentence. Steward creates the repo under a Charter from day 1: CI, a baseline, health bounds, and a decision log are set up inside the first lease, and the first commit is the Charter itself, on a branch you review.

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
2. Run the first 30 day lease on Physics in Lean, pull requests only. Bars: merge rate, revert rate, owner minutes per week, sorry count, build time.
3. Test the independence claim: inject known flawed proofs and performance regressions, and record whether the verifier catches them without help.
4. Test whether continuous watching beats weekly runs on the same repo, on cost and fix latency. Adopt it only if the numbers support it.
5. Publish the lease and Charter templates so another owner can run Steward on a repo with a different oracle.

## License

MIT. See the design record for the full reasoning behind v1, including the claims that did not survive review and the changes they forced.
