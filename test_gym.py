import json
from pathlib import Path
import subprocess
import sys
import unittest
import engine as e


class Gym(unittest.TestCase):
    def test_score_option_like_seeds(self):
        script = Path(__file__).with_name("score.py")
        for seed in ("-h", "--help", "-abc", "--"):
            right = e.answer(e.world(seed))
            wrong = "p0" if right != "p0" else "review"
            for choice, status in ((right, 0), (wrong, 1)):
                with self.subTest(seed=seed, choice=choice):
                    result = subprocess.run(
                        [sys.executable, script, seed, choice],
                        capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, status, result.stderr)
                    self.assertTrue(result.stdout.startswith("{"), result.stdout)
                    self.assertEqual(json.loads(result.stdout), {
                        "seed": seed, "version": 1, "correct": status == 0,
                    })

    def test_seed(self):
        a = e.world("shannon")
        self.assertEqual(a, e.world("shannon"))
        self.assertNotEqual(a, e.world("entropy"))

    def test_scope(self):
        a = e.world("shannon")
        a.update(selected=1, owner=0, prices=[123] * 3)
        self.assertEqual(e.answer(a), "p1")
        a["owner"] = 1
        self.assertEqual(e.answer(a), "review")

    def test_views(self):
        import web

        a = e.world("shannon")
        pages = [web.page(a, i, False) for i in range(3)]
        self.assertEqual(len(set(pages)), 3)
        for page in pages:
            self.assertNotIn("ENTROPY CLUB", page)
            for i in range(3):
                self.assertEqual(page.count(f'id="p{i}"'), 1)
        self.assertIn("ENTROPY CLUB", web.page(a, 0, True))
