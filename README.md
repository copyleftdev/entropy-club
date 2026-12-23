# Entropy Club · DOM gym v1

[Explore Entropy Club](https://copyleftdev.github.io/entropy-club/) or [open the shannon seed](https://copyleftdev.github.io/entropy-club/?s=shannon&v=1&m=0). The GitHub Pages demo generates worlds in your browser. Use Pin URL to share one, or Mutate to keep its prices and change its layout. Run the scorer locally.

## Hard mode (01)

Open `/hard.html?s=shannon&r=0` on localhost with JavaScript enabled. Switch bulletin changes the decision without changing any price node; Lose update removes decisive evidence. Clean strips the controls. Score the exact price span ID or `review` with `python hard.py shannon 0 review` (exit 0 correct, 1 incorrect). Revisions 0 and 1 are matched opposites; 2 is a missing-evidence control. Keep siblings together, hide URLs, scripts and scorer IDs from inference, and measure complete pairs separately. Run `python check_hard.py http://127.0.0.1:18787/hard.html` with Playwright Chromium installed.

## Run the gym

    git clone https://github.com/copyleftdev/entropy-club.git
    cd entropy-club

A local, reproducible browser exercise. Docker Compose is the only prerequisite. From this folder:

    docker compose up --build -d --wait

Open http://127.0.0.1:18787/ for discovery. Reload to roll a new seed. Pin URL for replay, Mutate to cycle layouts, Inspect for measured element tag entropy (including artwork, not task difficulty). Set GYM_PORT if the host port is taken. Stop with `docker compose down`. Alternatively use Python 3.14 with `python web.py` on port 8080. Local development server only.

## First exercise

Give a browser agent only this URL and instruction:

    http://127.0.0.1:18787/render/shannon?v=1&m=0
    Return the HTML id of the selected finish’s item price for a guest without a trade-in. Ignore shipping. If the price does not apply, return review.

Check the prediction locally (the example below is correct):

    docker compose exec -T gym python score.py shannon p1
    docker compose exec -T gym python -m unittest

The scorer accepts p0, p1, p2 or review. Exit 0 = correct, 1 = incorrect. The server exposes no grading endpoint. Keep the source, scorer and Docker access separate from the evaluated agent. These are open synthetic fixtures, not secret test cases.

## Paired trials

Use `/world/SEED?v=1&m=0` for humans and `/render/SEED?v=1&m=0` for agents. Seeds are 1–64 ASCII letters, digits, underscores or hyphens. Try `1` for an ordinal reference and `4` for a footnote. Replay each with m=0, 1 and 2. These rotate table, definition list and ordered list without changing candidate ids or facts. Report complete seed wins separately from page accuracy. Keep related views in one split. Record seed, version, m and viewport.

`engine.py` derives independent named draws from a seed; `web.py` renders semantic HTML and procedural SVG; `style.css` and `club.js` control styling and inspection. No API keys, remote assets or package installs. Version 1 covers one task across three product categories. Preserve v1 when adding generators. Do not use tag entropy as a proxy for reasoning difficulty.
