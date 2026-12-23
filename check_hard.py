import re
import sys
from playwright.sync_api import sync_playwright
from hard import answer

with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 390, "height": 844})
    families = set()
    count = 0
    for seed in map(str, range(32)):
        p.goto(sys.argv[1] + "?s=" + seed + "&r=0")
        p.locator("aside").wait_for(timeout=3000)
        rows = p.locator("section").first.inner_html()
        codes = re.findall("Q[0-9]+", p.locator("section").first.inner_text())
        a, bcode = re.findall(
            "Q[0-9]+", p.locator("section").last.locator("p").nth(1).inner_text()
        )
        text = None
        for r in range(3):
            if r:
                p.locator("#flip" if r == 1 else "#lost").click()
            if rows != p.locator("section").first.inner_html():
                raise AssertionError((seed, r, "rows changed"))
            text = p.locator("aside p").inner_text()
            families.add(text.split()[0])
            refs = re.findall("Q[0-9]+", text)
            pick = None
            if text.startswith("Cancel"):
                pick = refs[0]
            if "does not bring" in text or "Status: received" in text:
                pick = a
            if "North" in text and refs[0] == refs[1]:
                pick = refs[0]
            expected = "review" if not pick else f"p{codes.index(pick)}"
            actual = answer(seed, r)
            if actual != expected:
                raise AssertionError((seed, r, text, expected, actual))
            count += 1
        p.locator("#clean").click()
        p.locator("aside").wait_for(timeout=3000)
        if p.locator("nav").count() or p.locator("aside p").inner_text() != text:
            raise AssertionError((seed, "clean view mismatch"))
    print(count, families)
    b.close()
