import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Vishnu")
        self.assertIn("Vishnu", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Vishnu")
        self.assertIn("Vishnu", result)

if __name__ == "__main__":
    unittest.main()
