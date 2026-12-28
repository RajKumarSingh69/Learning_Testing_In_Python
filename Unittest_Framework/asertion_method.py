import unittest


class TestAssertions(unittest.TestCase):

    def test_assert_equal(self):
        # It checks two values are equal or not
        self.assertEqual(10 + 20, 30)

    def test_assert_not_equal(self):
        # it Checks whether two values are different
        self.assertNotEqual(10 + 20, 40)

    def test_assert_true(self):
        # it Checks whether condition is True
        self.assertTrue(10 > 5)

    def test_assert_false(self):
        # Checks whether condition is False
        self.assertFalse(10 < 5)

    def test_assert_is_none(self):
        # Checks whether value is None
        result = None
        self.assertIsNone(result)

    def test_assert_is_not_none(self):
        # Checks whether value is not None
        result = "Python"
        self.assertIsNotNone(result)

    def test_assert_in(self):
        # Checks whether element exists in collection
        languages = ["Python", "Java", "C++"]
        self.assertIn("Python", languages)

    def test_assert_not_in(self):
        # Checks whether element does not exist
        languages = ["Python", "Java", "C++"]
        self.assertNotIn("Ruby", languages)

    def test_assert_is_instance(self):
        # Checks whether object belongs to a particular type
        prediction = 450000
        self.assertIsInstance(prediction, (int, float))

    def test_assert_greater(self):
        # Checks whether first value is greater
        self.assertGreater(100, 50)

    def test_assert_greater_equal(self):
        # Checks whether first value is greater than or equal
        self.assertGreaterEqual(100, 100)

    def test_assert_less(self):
        # Checks whether first value is smaller
        self.assertLess(50, 100)

    def test_assert_less_equal(self):
        # Checks whether first value is smaller than or equal
        self.assertLessEqual(50, 50)

    def test_assert_raises(self):
        # Checks whether expected exception occurs
        with self.assertRaises(ZeroDivisionError):
            10 / 0

    def test_assert_raises_regex(self):
        # Checks exception type and message pattern
        with self.assertRaisesRegex(ValueError, "Age cannot be negative"):
            raise ValueError("Age cannot be negative")


if __name__ == "__main__":
    unittest.main()