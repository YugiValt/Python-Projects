import string
import unittest

from password_generator import generate_password


class PasswordGeneratorTests(unittest.TestCase):
    def test_default_password(self):
        password = generate_password()
        self.assertEqual(len(password), 16)
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))
        self.assertTrue(any(char in "!@#$%^&*()-_=+" for char in password))

    def test_minimum_length(self):
        password = generate_password(4)
        self.assertEqual(len(password), 4)

    def test_rejects_short_password(self):
        with self.assertRaises(ValueError):
            generate_password(3)

    def test_excludes_ambiguous_characters(self):
        password = generate_password(32, exclude_ambiguous=True)
        self.assertFalse(set(password).intersection("Il1O0"))


if __name__ == "__main__":
    unittest.main()
