import unittest
from align import align

class AlignTests(unittest.TestCase):
    def test_padding(self):
        self.assertEqual(align("abc", 5), "  abc")
    def test_equal(self):
        self.assertEqual(align("abc", 3), "abc")
    def test_short_width(self):
        self.assertEqual(align("abc", 2), "abc")
    def test_empty(self):
        self.assertEqual(align("", 0), "")
        self.assertEqual(align("", 1), " ")
    def test_maximum(self):
        self.assertEqual(align("x", 100), " "*99+"x")
    def test_negative(self):
        with self.assertRaisesRegex(ValueError, "WIDTH_RANGE"):
            align("abc", -1)
    def test_over_maximum(self):
        with self.assertRaisesRegex(ValueError, "WIDTH_RANGE"):
            align("abc", 101)
    def test_bad_width(self):
        with self.assertRaisesRegex(ValueError, "WIDTH_TYPE"):
            align("abc", 2.5)
    def test_bad_text(self):
        with self.assertRaisesRegex(ValueError, "TEXT"):
            align(None, 4)
    def test_unicode(self):
        self.assertEqual(align("Привет", 8), "  Привет")
    def test_preserve(self):
        self.assertEqual(align(" a ", 5), "   a ")

if __name__ == "__main__":
    unittest.main(verbosity=2)
