import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome")
    for w in [1440, 390, 320, 768, 1024]:
        t = b.new_page(
            viewport={"width": w, "height": 900},
            permissions=["clipboard-read", "clipboard-write"],
        )
        errors = []
        t.on("pageerror", lambda e: errors.append(str(e)))
        t.goto(sys.argv[1])
        t.evaluate("document.fonts.ready")
        assert t.locator("#audit").is_visible()
        assert t.evaluate("document.documentElement.scrollWidth<=innerWidth"), w
        assert t.evaluate("Array.from(document.images).every(i=>i.naturalWidth>0)")
        assert (
            t.locator("#prompt").text_content()
            == Path("README.md").read_text().split("```text\n")[1].split("\n```")[0]
        )
        t.locator("#goal").select_option(index=5)
        assert "law.nshipyard.com" in t.locator("#prompt").text_content()
        assert "github.com/richardsondx/steward" in t.locator("#prompt").text_content()
        t.locator("#goal").select_option(index=4)
        t.locator("#copy").click()
        assert "first" in t.locator("#status").inner_text()
        t.locator("#target").fill("Test <goal> $&")
        t.locator("#copy").click()
        t.wait_for_function(
            'document.querySelector("#status").textContent.includes("Copied")'
        )
        assert "Test <goal> $&" in t.evaluate("navigator.clipboard.readText()")
        for line, part in [("2", "2 of 3"), ("3", "works"), ("4", "Pat")]:
            t.locator('[data-line="' + line + '"]').click()
            assert part in t.locator(".answer").inner_text()
        t.locator(".guide summary").nth(1).click()
        assert not errors, errors
        print(w, "passed")
        t.close()
    b.close()
