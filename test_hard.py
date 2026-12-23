import unittest
from unittest.mock import Mock, patch

from hard import answer
from web import Handler


class HardAssets(unittest.TestCase):
    def test_read_errors(self):
        for path in ("/hard.html", "/hard.js?v=1"):
            for error, status in (
                (FileNotFoundError("/private/docs"), 404),
                (PermissionError("/private/docs"), 500),
                (OSError("/private/docs"), 500),
                (UnicodeDecodeError("utf8", b"\xff", 0, 1, "/private/docs"), 500),
            ):
                with self.subTest(path=path, error=type(error).__name__):
                    handler = Mock(path=path)
                    with patch("web.Path.read_text", side_effect=error):
                        Handler.do_GET(handler)
                    handler.send_error.assert_called_once_with(status)
                    handler.send_response.assert_not_called()
                    handler.wfile.write.assert_not_called()


class Pairs(unittest.TestCase):
    def test_pairs(self):
        for i in range(256):
            a, b = [answer(str(i), j) for j in range(2)]
            self.assertNotEqual(a, b)
            self.assertRegex(a, r"^(review|p[0-6])$")
            self.assertEqual(answer(str(i), 2), "review")

    def test_invalid(self):
        for s, j in [("!", 0), ("a", 3)]:
            with self.assertRaises(ValueError):
                answer(s, j)
