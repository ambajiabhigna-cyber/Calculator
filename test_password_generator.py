import unittest
from password_generator import generate_password, check_strength


class TestPasswordGenerator(unittest.TestCase):

    def test_password_length(self):
        password = generate_password(12)
        self.assertEqual(len(password), 12)

    def test_minimum_length(self):
        with self.assertRaises(ValueError):
            generate_password(3)

    def test_password_generation(self):
        password1 = generate_password(10)
        password2 = generate_password(10)

        self.assertNotEqual(password1, password2)

    def test_strength(self):
        password = "Abcd1234!"
        self.assertEqual(check_strength(password), "Strong")


if __name__ == "__main__":
    unittest.main()