import unittest
from passgen import generate_password


class TestPassgen(unittest.TestCase):
    def test_default_length(self):
        pw = generate_password()
        self.assertEqual(len(pw), 12)

    def test_custom_length(self):
        pw = generate_password(length=20, use_symbols=True)
        self.assertEqual(len(pw), 20)

    def test_short_length_raises(self):
        with self.assertRaises(ValueError):
            generate_password(length=2)


if __name__ == "__main__":
    unittest.main()
