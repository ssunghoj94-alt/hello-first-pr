import unittest

from hello import greet


class TestGreet(unittest.TestCase):
    def test_greet_returns_greeting(self):
        self.assertEqual(greet("world"), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
