"""Optional parity check: install Playwright and Chromium before running."""

import sys
from playwright.sync_api import sync_playwright
import web
from engine import world

base = sys.argv[1]
with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page()
    q = b.new_page()
    count = 0
    for seed in ["shannon", "0", "1", "4", "--help"]:
        for m in range(3):
            p.goto(f"{base}?s={seed}&v=1&m={m}")
            p.locator("main h1").wait_for(timeout=5000)
            q.set_content(web.page(world(seed), m, False))
            if p.locator("main").inner_html() != q.locator(
                "main"
            ).inner_html() or p.locator("body").get_attribute("class") != q.locator(
                "body"
            ).get_attribute("class"):
                raise ValueError((seed, m))
            count += 1
    print(count, "matching views")
    b.close()
