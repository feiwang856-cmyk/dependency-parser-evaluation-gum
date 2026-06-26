import importlib.util
import sys
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "src" / "evaluate.py"
SPEC = importlib.util.spec_from_file_location("evaluate_module", MODULE_PATH)
evaluate_module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = evaluate_module
assert SPEC.loader is not None
SPEC.loader.exec_module(evaluate_module)


class EvaluationTests(unittest.TestCase):
    def test_las_requires_correct_head_and_label(self):
        Token = evaluate_module.Token
        result = evaluate_module.evaluate(
            [Token("word", "NOUN", "2", "nsubj", 1)],
            [Token("word", "NOUN", "3", "nsubj", 1)],
        )
        self.assertEqual(result["uas"], 0.0)
        self.assertEqual(result["las"], 0.0)

    def test_exact_match(self):
        Token = evaluate_module.Token
        result = evaluate_module.evaluate(
            [Token("word", "NOUN", "0", "root", 1)],
            [Token("word", "NOUN", "0", "root", 1)],
        )
        self.assertEqual(result["uas"], 1.0)
        self.assertEqual(result["las"], 1.0)

    def test_case_sensitive_labels(self):
        Token = evaluate_module.Token
        result = evaluate_module.evaluate(
            [Token("word", "NOUN", "0", "root", 1)],
            [Token("word", "NN", "0", "ROOT", 1)],
        )
        self.assertEqual(result["uas"], 1.0)
        self.assertEqual(result["las"], 0.0)


if __name__ == "__main__":
    unittest.main()
