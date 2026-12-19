import unittest
from xenoflora import entry, species


class Tests(unittest.TestCase):
    def test_same_seed_same_entry(self):
        self.assertEqual(entry("acoyte"), entry("acoyte"))

    def test_different_seed_usually_different_entry(self):
        self.assertNotEqual(entry("a"), entry("b"))

    def test_height_in_range(self):
        for s in ["x", "y", "z", 1, 2, 3, "rosario"]:
            sp = species(s)
            self.assertTrue(4 <= sp["height_cm"] <= 420)

    def test_batch_seeds_are_distinct_entries(self):
        self.assertNotEqual(entry("k:0"), entry("k:1"))


if __name__ == "__main__":
    unittest.main()
