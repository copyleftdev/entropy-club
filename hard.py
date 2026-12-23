"""Independent local scorer for hard.html. No browser dependency."""

import hashlib
import json
import re
import sys


def answer(seed, revision):
    if not re.fullmatch("[A-Za-z0-9_-]{1,64}", seed) or revision not in range(3):
        raise ValueError("invalid replay")
    d = hashlib.sha256(("hard1:" + seed).encode()).digest()
    n = 4 + d[0] % 4
    a = d[1] % n
    b = (a + 1 + d[2] % (n - 1)) % n
    if revision == 2:
        return "review"
    side = revision ^ (d[3] % 2)
    # Replacement, waiver, conflict, or missing confirmation.
    if side and d[4] % 4 != 0:
        return "review"
    return f"p{b if side else a}"


if __name__ == "__main__":
    if (
        len(sys.argv) != 4
        or sys.argv[2] not in ("0", "1", "2")
        or not re.fullmatch("review|p[0-6]", sys.argv[3])
    ):
        raise SystemExit("python hard.py SEED REVISION p0..p6|review")
    try:
        correct = answer(sys.argv[1], int(sys.argv[2])) == sys.argv[3]
    except ValueError as error:
        raise SystemExit(str(error))
    print(json.dumps({"correct": correct}))
    sys.exit(int(not correct))
