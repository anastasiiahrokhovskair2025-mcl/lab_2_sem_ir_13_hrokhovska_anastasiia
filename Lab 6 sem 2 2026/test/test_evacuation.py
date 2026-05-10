import unittest
import sys
import os

# Додаємо корінь проєкту в шлях
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.evacuation import evacuation_time


class TestEvacuation(unittest.TestCase):
    def test_basic(self):
        n = 5
        edges = [
            (0, 1, 4),
            (1, 2, 3),
            (2, 3, 2),
            (3, 4, 5)
        ]
        shelters = [0, 4]

        dist, mx = evacuation_time(n, edges, shelters)

        self.assertEqual(len(dist), 5)
        self.assertTrue(mx >= 0)


if __name__ == "__main__":
    unittest.main()