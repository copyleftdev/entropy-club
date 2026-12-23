import hashlib
import re


def world(seed):
    if not re.fullmatch("[A-Za-z0-9_-]{1,64}", seed):
        raise ValueError("invalid seed")

    def draw(key, n):
        return (
            int.from_bytes(hashlib.sha256(f"v1:{seed}:{key}".encode()).digest(), "big")
            % n
        )

    kind = draw("kind", 3)
    brand = ["Alto", "Forma", "Oblique", "Folio", "Meridian", "Flux"][draw("brand", 6)]
    name = ["Optics", "Sound", "Works"][kind]
    item = ["Rangefinder", "Monitor", "Desk lamp"][kind]
    colors = ["Chalk", "Cobalt", "Moss", "Slate", "Ochre", "Pearl"]
    idx = draw("palette", 6)
    return dict(
        seed=seed,
        brand=brand + " " + name,
        item=item + " / " + str(10 + draw("series", 90)),
        kind=kind,
        colors=(colors[idx:] + colors[:idx])[:3],
        prices=[100 + draw("price" + str(i), 600) for i in range(3)],
        selected=draw("selected", 3),
        owner=draw("terms", 3),
        layout=draw("layout", 3),
        reference=draw("reference", 3),
        art=draw("art", 10000),
    )


def answer(a):
    return "review" if a["selected"] == a["owner"] else "p" + str(a["selected"])
