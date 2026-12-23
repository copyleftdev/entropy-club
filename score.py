import argparse
import json
import sys
from engine import world, answer

p = argparse.ArgumentParser(description="Score an exact offer node or review")
p.add_argument("seed")
p.add_argument("choice", choices=["p0", "p1", "p2", "review"])
# With a seed and choice, both are literal positionals. Keep standalone help.
args = sys.argv[1:]
a = p.parse_args(["--", *args] if len(args) == 2 else args)
ok = answer(world(a.seed)) == a.choice
print(json.dumps(dict(seed=a.seed, version=1, correct=ok)))
raise SystemExit(0 if ok else 1)
