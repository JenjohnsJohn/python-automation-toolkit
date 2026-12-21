import unittest
import app


class Tests(unittest.TestCase):
    def test_partial_run(self):
        keys = ["b", "a", "b", "c"]
        ledger = {"a"}
        self.assertEqual(app.pending(keys, ledger), ["b", "c"])
        self.assertEqual(ledger, {"a"})
        ledger.add("b")
        self.assertEqual(app.pending(keys, ledger), ["c"])
        self.assertEqual(app.pending(keys, set(keys)), [])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            app.pending(["a", " "], set())
