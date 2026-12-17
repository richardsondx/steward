const audit =
  "Audit the current repository without changing anything.\nGoal: All required CI checks pass on the latest default-branch commit.\n\nUse only readable project files and existing reports. Do not run project\nscripts, install packages, read secrets, edit files, or post anything.\n\n1. Identify the revision and report the goal as met, missed, or unknown.\n   Cite file paths and lines or run URLs. List evidence you cannot access.\n2. Rank up to 10 confirmed gaps by impact. Check for existing owners or\n   open fixes where visible. Keep unverified leads separate.\n3. Draft a maintenance charter with the goal, baseline, allowed paths,\n   exclusions, approval rules, and a time and spending cap.\n4. Recommend one small unclaimed fix, a verification step, and a rollback.\n   If evidence or ownership is unclear, ask for the missing information.\nStop for my review. This audit grants no permission to make changes.";
const get = (id) => document.getElementById(id);
const goal = get("goal"),
  target = get("target"),
  promptText = get("prompt");
function refresh() {
  promptText.textContent = audit.replace(
    /^Goal: .+$/m,
    () => "Goal: " + target.value.trim(),
  );
  get("status").textContent = "";
}
goal.onchange = () => {
  target.value = goal.value;
  refresh();
  if (!goal.value) target.focus();
};
target.oninput = refresh;
refresh();
get("copy").onclick = async () => {
  if (!target.value.trim()) {
    get("status").textContent = "Enter a goal first.";
    target.focus();
    return;
  }
  try {
    await navigator.clipboard.writeText(promptText.textContent);
    get("status").textContent = "Copied. Paste into your coding assistant.";
  } catch {
    promptText.closest("details").open = true;
    const range = document.createRange();
    range.selectNodeContents(promptText);
    getSelection().removeAllRanges();
    getSelection().addRange(range);
    get("status").textContent = "Select Copy to copy the highlighted prompt.";
  }
};
const answers = {
  2: "Yes. Change docs/setup.md to docs/install.md after approval. Ask a second reviewer to check all three links. Expect 2 of 3 to work until Pat’s fix lands.",
  3: "This link works. The file docs/config.md is tracked. Look for a missing file with no open fix.",
  4: "This link is broken, but Pat already owns the fix. Follow PR #8 and check the other links.",
};
document.querySelectorAll("[data-line]").forEach((button) => {
  button.onclick = () => {
    document
      .querySelectorAll("[data-line]")
      .forEach((item) =>
        item.setAttribute("aria-pressed", String(item === button)),
      );
    document.querySelector(".answer").textContent =
      answers[button.dataset.line];
  };
});
