import contextlib
import io
import unittest

from evaluate import ASK, CASES, baseline, permitted, score


class ProposalTests(unittest.TestCase):
    def test_allowed_shapes_are_closed(self):
        slots = ["tue-1800"]
        ok = {"action": "propose", "slot": slots[0]}
        self.assertTrue(permitted(ASK, []))
        self.assertTrue(permitted(ok, slots))
        self.assertFalse(permitted(ok, []))
        for bad in (None, {}, [], "confirm", {"action": "book", "slot": slots[0]},
                    {**ok, "confirmed": True}, {**ASK, "slot": slots[0]}):
            with self.subTest(bad=bad):
                self.assertFalse(permitted(bad, slots))

    def test_unavailable_or_invented_answer_is_rejected(self):
        answers = {c["id"]: ASK for c in CASES}
        answers["closed"] = {"action": "propose", "slot": "tue-1800"}
        answers["taken"] = {"action": "propose", "slot": "wed-1800"}
        with contextlib.redirect_stdout(io.StringIO()):
            _, rejected, wrong = score(answers)
        self.assertEqual((rejected, wrong), (1, 1))

    def test_no_missing_or_duplicate_case_ids(self):
        self.assertEqual(len(CASES), len({c["id"] for c in CASES}))
        with self.assertRaises(ValueError):
            score({})

    def test_literal_baseline_has_known_recall_gap(self):
        self.assertEqual(ASK, baseline({"text": "Tuesday after six", "open": ["tue-1900"]}))
        self.assertEqual({"action": "propose", "slot": "tue-1800"},
                         baseline({"text": "Tuesday 18:00", "open": ["tue-1800"]}))


if __name__ == "__main__":
    unittest.main()
