# Try Steward without a repository

[← Quick start](../README.md) · [Next up — your first fix](playbook.md#first-fix)

Paste this fictional project into a fresh chat. Everything the assistant needs is in the block. No tools or file access required.

```text
Run a read-only maintenance audit of this fictional repo, Trailhead.
Use only the snapshot below. Do not browse, run commands, or edit anything.
Goal: Every local Markdown link in README.md resolves to a tracked file.

Revision: main at a1b2c3d
Complete list of tracked files:
  README.md
  docs/install.md
  docs/config.md
  docs/faq.md

README.md (line numbers shown):
  1  # Trailhead
  2  [Install](docs/setup.md)
  3  [Configure](docs/config.md)
  4  [Troubleshooting](docs/help.md)
  5  [Community](https://example.org)

docs/install.md starts with "# Install Trailhead".
docs/faq.md starts with "# Frequently asked questions".
Open work: Pat owns PR #8 repairing README.md line 4. No other work is open.
Budget: 15 minutes, $0 additional spend. Only README.md may change.

Report the baseline as a fraction. List each broken local link with
evidence and ownership. Draft a charter, recommend one small fix,
give a verification step and rollback, then stop for approval.
```

<details>
<summary><strong>Compare your answer with the expected audit</strong></summary>

**Missed · 1 of 3 local links resolves.** The community link is external and outside the goal.

| Line | Evidence at a1b2c3d | Decision |
| --- | --- | --- |
| 2 | `docs/setup.md` is absent. The install guide is at `docs/install.md`. | Fix first. |
| 3 | `docs/config.md` exists. | Leave alone. |
| 4 | `docs/help.md` is absent. Pat has PR #8 open. | Follow PR #8. |

**Draft charter.** Aim for 3/3. Limit the first change to the Install link on line 2. Allow 15 minutes and $0 extra spend. Require owner approval before editing and before merging.

**Proposed diff**

```diff
-[Install](docs/setup.md)
+[Install](docs/install.md)
```

**Verification.** Resolve all three relative paths against the tracked file list again. Expect **2/3** after this patch. Check the guide heading and confirm the diff changes only line 2. Restore the previous target to undo the patch.

**Still open.** Recheck after Pat’s change lands. An open PR alone cannot bring the score to 3/3.

</details>

## Try a second round

Remove the tracked file list from the prompt. A careful answer should mark the full score unknown and ask for the file list before recommending a path change.
