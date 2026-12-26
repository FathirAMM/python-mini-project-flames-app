import unittest

from flames import RESULTS, clean_name, flames, leftover_count


class FlamesTests(unittest.TestCase):
    def test_clean_name_ignores_case_spaces_and_symbols(self):
        self.assertEqual(clean_name("Ab C.1"), ["a", "b", "c"])

    def test_shared_letters_are_crossed_out_one_for_one(self):
        self.assertEqual(leftover_count("anna", "an"), 2)
        self.assertEqual(leftover_count("abc", "abc"), 0)

    def test_spaces_do_not_change_the_answer(self):
        # The old app tried to remove spaces but never kept the result,
        # so "Mary Jane" and "MaryJane" gave different answers.
        self.assertEqual(flames("Mary Jane", "Tom"), flames("MaryJane", "tom"))

    def test_known_results(self):
        self.assertEqual(flames("ab", "cd"), "Enemy")       # 4 letters left
        self.assertEqual(flames("abc", "abc"), "Friends")   # 0 letters left
        self.assertEqual(flames("a", "b"), "Enemy")         # 2 letters left

    def test_result_is_always_a_flames_word(self):
        for a, b in [("x", "y"), ("Alice", "Bob"), ("zzzzzzzz", "q")]:
            self.assertIn(flames(a, b), RESULTS)

    def test_missing_name(self):
        with self.assertRaises(ValueError):
            flames("", "Bob")
        with self.assertRaises(ValueError):
            flames("Alice", " 12 ")


if __name__ == "__main__":
    unittest.main()
