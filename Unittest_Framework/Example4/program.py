# In this example, i am going to user setUp and tearDown with real word example
# which is opeing file as setUp and after modificaton of file closing as tearDown
import unittest
import os


class TestFileHandling(unittest.TestCase):

    def setUp(self):
        self.filename = "test_data.txt"

        with open(self.filename, "w") as file:
            file.write("Hello Python")

    def test_file_exists(self):
        self.assertTrue(os.path.exists(self.filename))

    def test_file_content(self):
        with open(self.filename, "r") as file:
            content = file.read()

        self.assertEqual(content, "Hello Python")

    def tearDown(self):
        if os.path.exists(self.filename):
            os.remove(self.filename)


if __name__ == "__main__":
    unittest.main()
