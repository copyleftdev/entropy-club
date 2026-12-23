from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import secrets
import re
import os
from engine import world


def poster(a):
    n = a["art"]
    kind = a["kind"]
    shapes = []
    for i in range(38):
        r = 22 + i * 4
        shapes.append(
            [
                f'<circle cx="{245 + i * (n % 4 - 1)}" cy="200" r="{r}"/>',
                f'<ellipse cx="250" cy="200" rx="165" ry="{32 + n % 70}" transform="rotate({i * (3 + n % 6)} 250 200)"/>',
                f'<rect x="{250 - r}" y="{200 - r}" width="{2 * r}" height="{2 * r}" transform="rotate({i * (1 + n % 4)} 250 200)"/>',
            ][kind]
        )
    return f'<figure><svg aria-hidden="true" viewBox="0 0 500 400"><g fill="none" stroke="currentColor" stroke-width="1.6">{"".join(shapes)}</g><circle cx="250" cy="200" r="12"/></svg><figcaption>FIG. {n:04} / {["Aperture", "Phase", "Diffusion"][kind]}</figcaption></figure>'


def page(a, m, club):
    seed = a["seed"]
    layout = (a["layout"] + m) % 3
    sel = a["selected"]
    o = a["owner"]
    ref = a["reference"]
    colors = a["colors"]
    symbols = "†‡§"
    prefix = [
        colors[o],
        symbols[o],
        ["First finish", "Second finish", "Third finish"][o],
    ][ref]
    terms = f"{prefix}: This price includes a trade-in credit. No trade-in, no offer."
    rows = []
    for i, c in enumerate(colors):
        label = c + (f"<sup>{symbols[i]}</sup>" if ref == 1 else "")
        price = f'<span id="p{i}">${a["prices"][i]}.00</span>'
        rows.append(
            [
                f'<tr><th scope="row">{label}</th><td>{price}</td></tr>',
                f"<dt>{label}</dt><dd>{price}</dd>",
                f"<li><article><h3>{label}</h3>{price}</article></li>",
            ][layout]
        )
    body = "".join(rows)
    offers = [
        f"<table><tbody>{body}</tbody></table>",
        f"<dl>{body}</dl>",
        f"<ol>{body}</ol>",
    ][layout]
    head = f"<header><strong>{a['brand']}</strong><small>DIRECT / USD</small></header>"
    info = f"<section><h1>{a['item']}</h1><p>Selected finish: <b>{colors[sel]}</b></p>{offers}<aside>{terms}</aside><details><summary>Delivery &amp; returns</summary>Shipping $12.00 · Returns within 30 days.</details></section>"
    url = f"/world/{seed}?v=1&m={m}"
    nav = (
        f'<nav><strong>▦ ENTROPY CLUB</strong><a href="/">New ↗</a><a href="/hard.html">Hard ↗</a><form action="/seed"><input name="s" aria-label="Seed" value="{seed}" required maxlength="64" pattern="[A-Za-z0-9_\\-]+"><button>Go</button></form><a href="/world/{seed}?v=1&m={(m + 1) % 3}">Mutate</a><a href="{url}">Pin URL</a><a href="/render/{seed}?v=1&m={m}">Clean</a><button id="inspect">Inspect</button></nav><output hidden></output><script defer src="/club.js"></script>'
        if club
        else ""
    )
    return f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{a["brand"]}</title><link rel="stylesheet" href="/style.css"><body class="k{a["kind"]} l{layout}">{nav}<main>{head}<div>{poster(a)}{info}</div></main></body></html>'


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path
        mime = "text/html"
        if path.split("?", 1)[0] in ("/hard.html", "/hard.js"):
            asset = path.split("?", 1)[0][1:]
            try:
                data = (Path(__file__).parent / "docs" / asset).read_text(encoding="utf8")
            except FileNotFoundError:
                self.send_error(404)
                return
            except (OSError, UnicodeDecodeError):
                self.send_error(500)
                return
            if asset.endswith(".js"):
                mime = "text/javascript"
        elif path == "/health":
            data = "ok"
            mime = "text/plain"
        elif path in ("/style.css", "/club.js"):
            data = Path(__file__).with_name(path[1:]).read_text(encoding="utf8")
            mime = "text/css" if path.endswith("css") else "text/javascript"
        elif path == "/":
            data = page(world(secrets.token_hex(8)), 0, True)
        elif match := re.fullmatch(r"/seed[?]s=([A-Za-z0-9_-]{1,64})", path):
            self.send_response(303)
            self.send_header("Location", "/world/" + match[1] + "?v=1&m=0")
            self.end_headers()
            return
        elif match := re.fullmatch(
            r"/(world|render)/([A-Za-z0-9_-]{1,64})(?:[?]v=1(?:&m=([012]))?)?", path
        ):
            data = page(world(match[2]), int(match[3] or 0), match[1] == "world")
        else:
            self.send_error(404)
            return
        payload = data.encode()
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self';base-uri 'none';object-src 'none'",
        )
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    ThreadingHTTPServer((os.getenv("BIND", "127.0.0.1"), 8080), Handler).serve_forever()
