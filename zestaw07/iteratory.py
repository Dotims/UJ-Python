import itertools
import random
import unittest


def zero_one():
    return itertools.cycle([0, 1])


def random_direction():
    return iter(lambda: random.choice(("N", "E", "S", "W")), None)


def weekday():
    return itertools.cycle(range(7))


class TestIterators(unittest.TestCase):

    def test_zero_one(self):
        it = zero_one()
        self.assertIs(iter(it), it)
        self.assertEqual(next(it), 0)
        self.assertEqual(next(it), 1)
        self.assertEqual(next(it), 0)
        self.assertEqual(list(itertools.islice(zero_one(), 7)),
                         [0, 1, 0, 1, 0, 1, 0])
        self.assertEqual(sum(itertools.islice(zero_one(), 1000)), 500)

    def test_random_direction(self):
        it = random_direction()
        self.assertIs(iter(it), it)
        words = list(itertools.islice(it, 1000))
        self.assertEqual(len(words), 1000)
        self.assertEqual(set(words), {"N", "E", "S", "W"})
        self.assertIn(next(it), ("N", "E", "S", "W"))

    def test_weekday(self):
        it = weekday()
        self.assertIs(iter(it), it)
        self.assertEqual(list(itertools.islice(it, 16)),
                         [0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 6, 0, 1])
        self.assertEqual(next(it), 2)
        self.assertEqual(list(itertools.islice(weekday(), 700)),
                         list(range(7)) * 100)

    def test_fresh_iterators(self):
        it = weekday()
        next(it)
        next(it)
        self.assertEqual(next(weekday()), 0)
        self.assertEqual(next(zero_one()), 0)


if __name__ == "__main__":
    unittest.main()
