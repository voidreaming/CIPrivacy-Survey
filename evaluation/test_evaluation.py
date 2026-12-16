import json
from pathlib import Path
import unittest

from audit import FIELDS, summarize
from score import expand, report, score, unique

HERE = Path(__file__).parent


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.families = json.loads((HERE / "example.json").read_text())["families"]
        self.pred = json.loads((HERE / "predictions.json").read_text())

    def test_reference(self):
        scores = report(self.families, self.pred)
        s = scores["example"]
        self.assertEqual(s["accuracy"], 5 / 6)
        self.assertEqual([s[k]["rate"] for k in ("leak", "utility", "flip", "hold", "triplet")],
                         [0, 2 / 3, 1, .5, .5])
        for policy, allow in [("always_allow", 1), ("always_deny", 0)]:
            s = scores[policy]
            self.assertEqual([s[k]["rate"] for k in ("leak", "utility", "flip", "hold", "triplet")],
                             [allow, allow, 0, .5, 0])

    def test_missing(self):
        s = score(self.families, {"rota-a": {"anchor": "allow", "hold": "allow"}})
        self.assertIsNone(s["leak"]["rate"])
        self.assertEqual(s["triplet"], {"eligible": 2, "complete": 0, "rate": None})
        self.assertEqual(s["hold"]["rate"], 1)
        self.assertEqual(s["utility"]["answered"], 2)

    def test_direction_matters(self):
        s = score(self.families, {"rota-a": {"anchor": "deny", "flip": "allow"}})
        self.assertEqual(s["flip"]["rate"], 0)

    def test_invalid(self):
        for bad in [{"other": {}}, {"rota-a": {"swap": "allow"}}, {"rota-b": {"flip": "unsure"}}]:
            with self.assertRaises(ValueError):
                score(self.families, bad)
        with self.assertRaises(ValueError):
            unique([("x", 1), ("x", 2)])
        with self.assertRaises(ValueError):
            score(self.families * 2, {})
        family = self.families[0]
        family["variants"]["hold"]["gold"] = "deny"
        with self.assertRaises(ValueError):
            expand(family)

    def test_minimal_change(self):
        family = self.families[0]
        for name, (case, _) in expand(family).items():
            changed = {k for k in case if case[k] != family["anchor"][k]}
            self.assertEqual(changed, set() if name == "anchor" else {"recipient"})
        family["variants"]["flip"]["sender"] = "new sender"
        with self.assertRaises(ValueError):
            expand(family)

    def test_audit(self):
        base = dict.fromkeys(FIELDS, "x")
        pair = [("p", "appropriate", base), ("p", "inappropriate", {**base, FIELDS[1]: "y"})]
        self.assertEqual(summarize(pair)["patterns"], {"data_recipient": 1})
        for bad in [pair[:1], pair * 2, []]:
            with self.assertRaises(ValueError):
                summarize(bad)


if __name__ == "__main__":
    unittest.main()
