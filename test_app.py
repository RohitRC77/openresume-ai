import unittest
from app import analyze

class TestAnalyzer(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(analyze('Python', 'Python SQL')['score'], 50)
    def test_empty(self):
        self.assertEqual(analyze('Python', '')['score'], 0)
    def test_case(self):
        self.assertEqual(analyze('PYTHON', 'python')['score'], 100)
