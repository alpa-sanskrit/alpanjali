"""Run with python -I -B tools/test_rehearse.py from the trusted starter."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rehearse as r


class Pilot(unittest.TestCase):
    def setUp(self):
        self.pack, _ = r.read_pack(r.BASE)

    def test_starter(self):
        page, digest = r.render(r.BASE)
        self.assertIn(digest[:12], page)
        self.assertNotIn("@@PACK@@", page)
        self.assertNotIn("<script src=", page)
        self.assertNotIn("https://", page)

    def test_malformed_pairs(self):
        for pair in [[], ["one"], ["two", ""], ["three", None], ["four", "a" * 241]]:
            with self.subTest(pair=pair), self.assertRaises(ValueError):
                self.pack["routes"][0]["prompt"] = pair
                r.validate(self.pack)

    def test_bad_text(self):
        for text in ["</script>", "https://example.org", "left\u202eright", "a\0b"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.pack["check"]["hint"][0] = text
                r.validate(self.pack)

    def test_joiners(self):
        self.pack["routes"][0]["hint"][1] = "क्\u200dष क्\u200cष"
        r.validate(self.pack)

    def test_closed_shape(self):
        self.pack["check"]["script"] = "something"
        with self.assertRaises(ValueError):
            r.validate(self.pack)
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=r.unique)

    def test_agent_parity(self):
        def body(folder):
            path = r.BASE / folder / "skills/alpanjali-chapter/SKILL.md"
            return path.read_bytes()
        self.assertEqual(body(".agents"), body(".claude"))


if __name__ == "__main__":
    unittest.main()
