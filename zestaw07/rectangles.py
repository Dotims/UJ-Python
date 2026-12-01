import unittest

from points import Point


class Rectangle:

    def __init__(self, x1, y1, x2, y2):
        if x1 >= x2 or y1 >= y2:
            raise ValueError("x1 < x2 and y1 < y2 required")
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    def __str__(self):
        return "[{}, {}]".format(self.pt1, self.pt2)

    def __repr__(self):
        return "Rectangle({}, {}, {}, {})".format(
            self.pt1.x, self.pt1.y, self.pt2.x, self.pt2.y)

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return False
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):
        return not self == other

    def center(self):
        return Point((self.pt1.x + self.pt2.x) / 2,
                     (self.pt1.y + self.pt2.y) / 2)

    def area(self):
        return (self.pt2.x - self.pt1.x) * (self.pt2.y - self.pt1.y)

    def move(self, x, y):
        self.pt1 = self.pt1 + Point(x, y)
        self.pt2 = self.pt2 + Point(x, y)

    def intersection(self, other):
        x1 = max(self.pt1.x, other.pt1.x)
        y1 = max(self.pt1.y, other.pt1.y)
        x2 = min(self.pt2.x, other.pt2.x)
        y2 = min(self.pt2.y, other.pt2.y)
        if x1 >= x2 or y1 >= y2:
            raise ValueError("rectangles do not intersect")
        return Rectangle(x1, y1, x2, y2)

    def cover(self, other):
        x1 = min(self.pt1.x, other.pt1.x)
        y1 = min(self.pt1.y, other.pt1.y)
        x2 = max(self.pt2.x, other.pt2.x)
        y2 = max(self.pt2.y, other.pt2.y)
        return Rectangle(x1, y1, x2, y2)

    def make4(self):
        c = self.center()
        return (Rectangle(self.pt1.x, c.y, c.x, self.pt2.y),
                Rectangle(c.x, c.y, self.pt2.x, self.pt2.y),
                Rectangle(c.x, self.pt1.y, self.pt2.x, c.y),
                Rectangle(self.pt1.x, self.pt1.y, c.x, c.y))


class TestRectangle(unittest.TestCase):

    def setUp(self):
        self.r = Rectangle(1, 2, 5, 4)
        self.square = Rectangle(-1, -1, 1, 1)

    def test_init(self):
        self.assertEqual(self.r.pt1, Point(1, 2))
        self.assertEqual(self.r.pt2, Point(5, 4))
        with self.assertRaises(ValueError):
            Rectangle(5, 2, 1, 4)
        with self.assertRaises(ValueError):
            Rectangle(1, 4, 5, 2)
        with self.assertRaises(ValueError):
            Rectangle(2, 2, 2, 7)
        with self.assertRaises(ValueError):
            Rectangle(1, 3, 6, 3)
        with self.assertRaises(ValueError):
            Rectangle(0, 0, 0, 0)

    def test_str_repr(self):
        self.assertEqual(str(self.r), "[(1, 2), (5, 4)]")
        self.assertEqual(str(self.square), "[(-1, -1), (1, 1)]")
        self.assertEqual(repr(self.r), "Rectangle(1, 2, 5, 4)")
        self.assertEqual(repr(self.square), "Rectangle(-1, -1, 1, 1)")

    def test_eq_ne(self):
        self.assertTrue(self.r == Rectangle(1, 2, 5, 4))
        self.assertFalse(self.r == self.square)
        self.assertFalse(self.r == Rectangle(1, 2, 5, 5))
        self.assertTrue(self.r != self.square)
        self.assertFalse(self.r != Rectangle(1, 2, 5, 4))
        self.assertFalse(self.r == "Rectangle(1, 2, 5, 4)")

    def test_center(self):
        self.assertEqual(self.r.center(), Point(3, 3))
        self.assertEqual(self.square.center(), Point(0, 0))
        self.assertEqual(Rectangle(0, 0, 1, 3).center(), Point(0.5, 1.5))

    def test_area(self):
        self.assertEqual(self.r.area(), 8)
        self.assertEqual(self.square.area(), 4)
        self.assertEqual(Rectangle(0, 0, 0.5, 4).area(), 2)

    def test_move(self):
        self.r.move(2, -3)
        self.assertEqual(self.r, Rectangle(3, -1, 7, 1))
        self.assertEqual(self.r.area(), 8)
        self.assertEqual(self.r.center(), Point(5, 0))
        self.square.move(0, 0)
        self.assertEqual(self.square, Rectangle(-1, -1, 1, 1))
        self.square.move(1.5, 1)
        self.assertEqual(self.square, Rectangle(0.5, 0, 2.5, 2))

    def test_intersection(self):
        self.assertEqual(self.r.intersection(Rectangle(3, 0, 8, 3)),
                         Rectangle(3, 2, 5, 3))
        self.assertEqual(Rectangle(3, 0, 8, 3).intersection(self.r),
                         Rectangle(3, 2, 5, 3))
        self.assertEqual(self.r.intersection(Rectangle(2, 1, 4, 6)),
                         Rectangle(2, 2, 4, 4))
        self.assertEqual(self.r.intersection(Rectangle(0, 0, 9, 9)),
                         self.r)
        self.assertEqual(self.r.intersection(self.r), self.r)
        self.assertEqual(self.square.intersection(Rectangle(0, 0, 2, 2)),
                         Rectangle(0, 0, 1, 1))
        self.assertEqual(self.r, Rectangle(1, 2, 5, 4))

    def test_intersection_empty(self):
        with self.assertRaises(ValueError):
            self.r.intersection(Rectangle(6, 2, 8, 4))
        with self.assertRaises(ValueError):
            self.r.intersection(Rectangle(1, 5, 5, 7))
        with self.assertRaises(ValueError):
            self.r.intersection(Rectangle(5, 2, 7, 4))
        with self.assertRaises(ValueError):
            self.r.intersection(Rectangle(1, 4, 5, 6))
        with self.assertRaises(ValueError):
            self.r.intersection(Rectangle(5, 4, 6, 5))
        with self.assertRaises(ValueError):
            self.r.intersection(Rectangle(6, 0, 8, 1))

    def test_cover(self):
        self.assertEqual(self.r.cover(Rectangle(3, 0, 8, 3)),
                         Rectangle(1, 0, 8, 4))
        self.assertEqual(Rectangle(3, 0, 8, 3).cover(self.r),
                         Rectangle(1, 0, 8, 4))
        self.assertEqual(self.r.cover(self.square), Rectangle(-1, -1, 5, 4))
        self.assertEqual(self.r.cover(Rectangle(2, 3, 4, 4)), self.r)
        self.assertEqual(self.r.cover(Rectangle(0, 0, 9, 9)),
                         Rectangle(0, 0, 9, 9))
        self.assertEqual(self.r.cover(self.r), self.r)
        self.assertEqual(self.r, Rectangle(1, 2, 5, 4))

    def test_make4(self):
        a, b, c, d = Rectangle(0, 0, 4, 2).make4()
        self.assertEqual(a, Rectangle(0, 1, 2, 2))
        self.assertEqual(b, Rectangle(2, 1, 4, 2))
        self.assertEqual(c, Rectangle(2, 0, 4, 1))
        self.assertEqual(d, Rectangle(0, 0, 2, 1))
        parts = self.r.make4()
        self.assertIsInstance(parts, tuple)
        self.assertEqual(len(parts), 4)
        self.assertEqual(sum(part.area() for part in parts), self.r.area())
        for part in parts:
            self.assertEqual(part.area(), 2)
            self.assertEqual(self.r.intersection(part), part)
        self.assertEqual(parts[0].cover(parts[2]), self.r)
        self.assertEqual(parts[1].cover(parts[3]), self.r)
        self.assertEqual(self.r, Rectangle(1, 2, 5, 4))


if __name__ == "__main__":
    unittest.main()
