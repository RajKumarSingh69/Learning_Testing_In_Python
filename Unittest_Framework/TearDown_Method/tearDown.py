import unittest

class TestExample(unittest.TestCase):

    def setUp(self):
        print("Preparing test")

    def test_one(self):
        print("Executing test one")
        self.assertEqual(10 + 20, 30)

    def test_two(self):
        print("Executing test two")
        self.assertEqual(10 - 5, 5)

    def tearDown(self):
        print("Cleaning up test")


if __name__ == "__main__":
    unittest.main()