const audit =
  "Use https://github.com/richardsondx/steward (START.md) for a read-only audit of my project with independent Handover review.\nGoal: All required CI checks pass on the latest default-branch commit.";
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
