import pytest

from points import Point
from rectangles import Rectangle


class SpecialRectangle(Rectangle):
    pass


@pytest.fixture
def rect():
    return Rectangle(1, 2, 5, 4)


@pytest.fixture
def square():
    return Rectangle(-1, -1, 1, 1)


def test_init(rect):
    assert rect.pt1 == Point(1, 2)
    assert rect.pt2 == Point(5, 4)
    with pytest.raises(ValueError):
        Rectangle(5, 2, 1, 4)
    with pytest.raises(ValueError):
        Rectangle(1, 4, 5, 2)
    with pytest.raises(ValueError):
        Rectangle(2, 2, 2, 7)
    with pytest.raises(ValueError):
        Rectangle(1, 3, 6, 3)
    with pytest.raises(ValueError):
        Rectangle(0, 0, 0, 0)


def test_from_points(rect):
    assert Rectangle.from_points((Point(1, 2), Point(5, 4))) == rect
    other = Rectangle.from_points([Point(-1, -1), Point(1, 1)])
    assert other == Rectangle(-1, -1, 1, 1)
    assert Rectangle.from_points((rect.bottomleft, rect.topright)) == rect
    with pytest.raises(ValueError):
        Rectangle.from_points((Point(5, 4), Point(1, 2)))
    with pytest.raises(ValueError):
        Rectangle.from_points((Point(1, 2),))
    with pytest.raises(ValueError):
        Rectangle.from_points([Point(1, 2), Point(5, 4), Point(6, 6)])


def test_from_points_subclass():
    special = SpecialRectangle.from_points((Point(0, 0), Point(2, 1)))
    assert isinstance(special, SpecialRectangle)
    assert special.area() == 2


def test_str_repr(rect, square):
    assert str(rect) == "[(1, 2), (5, 4)]"
    assert str(square) == "[(-1, -1), (1, 1)]"
    assert repr(rect) == "Rectangle(1, 2, 5, 4)"
    assert repr(square) == "Rectangle(-1, -1, 1, 1)"


def test_eq_ne(rect, square):
    assert rect == Rectangle(1, 2, 5, 4)
    assert not rect == square
    assert not rect == Rectangle(1, 2, 5, 5)
    assert rect != square
    assert not rect != Rectangle(1, 2, 5, 4)
    assert not rect == "Rectangle(1, 2, 5, 4)"


def test_sides(rect, square):
    assert rect.top == 4
    assert rect.left == 1
    assert rect.bottom == 2
    assert rect.right == 5
    assert rect.width == 4
    assert rect.height == 2
    assert square.top == 1
    assert square.left == -1
    assert square.bottom == -1
    assert square.right == 1
    assert square.width == 2
    assert square.height == 2


def test_corners(rect):
    assert rect.topleft == Point(1, 4)
    assert rect.bottomleft == Point(1, 2)
    assert rect.topright == Point(5, 4)
    assert rect.bottomright == Point(5, 2)
    assert isinstance(rect.topleft, Point)


def test_center(rect, square):
    assert rect.center == Point(3, 3)
    assert square.center == Point(0, 0)
    assert Rectangle(0, 0, 1, 3).center == Point(0.5, 1.5)


@pytest.mark.parametrize("name", [
    "top", "left", "bottom", "right", "width", "height",
    "topleft", "bottomleft", "topright", "bottomright", "center"])
def test_read_only(rect, name):
    with pytest.raises(AttributeError):
        setattr(rect, name, 0)
    assert rect == Rectangle(1, 2, 5, 4)


def test_area(rect, square):
    assert rect.area() == 8
    assert square.area() == 4
    assert Rectangle(0, 0, 0.5, 4).area() == 2


def test_move(rect, square):
    rect.move(2, -3)
    assert rect == Rectangle(3, -1, 7, 1)
    assert rect.area() == 8
    assert rect.center == Point(5, 0)
    assert rect.top == 1
    assert rect.left == 3
    assert rect.bottomright == Point(7, -1)
    square.move(0, 0)
    assert square == Rectangle(-1, -1, 1, 1)
    square.move(1.5, 1)
    assert square == Rectangle(0.5, 0, 2.5, 2)


def test_intersection(rect, square):
    assert rect.intersection(Rectangle(3, 0, 8, 3)) == Rectangle(3, 2, 5, 3)
    assert Rectangle(3, 0, 8, 3).intersection(rect) == Rectangle(3, 2, 5, 3)
    assert rect.intersection(Rectangle(2, 1, 4, 6)) == Rectangle(2, 2, 4, 4)
    assert rect.intersection(Rectangle(0, 0, 9, 9)) == rect
    assert rect.intersection(rect) == rect
    part = square.intersection(Rectangle(0, 0, 2, 2))
    assert part == Rectangle(0, 0, 1, 1)
    assert rect == Rectangle(1, 2, 5, 4)


def test_intersection_empty(rect):
    with pytest.raises(ValueError):
        rect.intersection(Rectangle(6, 2, 8, 4))
    with pytest.raises(ValueError):
        rect.intersection(Rectangle(1, 5, 5, 7))
    with pytest.raises(ValueError):
        rect.intersection(Rectangle(5, 2, 7, 4))
    with pytest.raises(ValueError):
        rect.intersection(Rectangle(1, 4, 5, 6))
    with pytest.raises(ValueError):
        rect.intersection(Rectangle(5, 4, 6, 5))
    with pytest.raises(ValueError):
        rect.intersection(Rectangle(6, 0, 8, 1))


def test_cover(rect, square):
    assert rect.cover(Rectangle(3, 0, 8, 3)) == Rectangle(1, 0, 8, 4)
    assert Rectangle(3, 0, 8, 3).cover(rect) == Rectangle(1, 0, 8, 4)
    assert rect.cover(square) == Rectangle(-1, -1, 5, 4)
    assert rect.cover(Rectangle(2, 3, 4, 4)) == rect
    assert rect.cover(Rectangle(0, 0, 9, 9)) == Rectangle(0, 0, 9, 9)
    assert rect.cover(rect) == rect
    assert rect == Rectangle(1, 2, 5, 4)


def test_make4(rect):
    a, b, c, d = Rectangle(0, 0, 4, 2).make4()
    assert a == Rectangle(0, 1, 2, 2)
    assert b == Rectangle(2, 1, 4, 2)
    assert c == Rectangle(2, 0, 4, 1)
    assert d == Rectangle(0, 0, 2, 1)
    parts = rect.make4()
    assert isinstance(parts, tuple)
    assert len(parts) == 4
    assert sum(part.area() for part in parts) == rect.area()
    for part in parts:
        assert part.area() == 2
        assert rect.intersection(part) == part
    assert parts[0].topleft == rect.topleft
    assert parts[1].topright == rect.topright
    assert parts[2].bottomright == rect.bottomright
    assert parts[3].bottomleft == rect.bottomleft
    assert parts[0].cover(parts[2]) == rect
    assert parts[1].cover(parts[3]) == rect
    assert rect == Rectangle(1, 2, 5, 4)


if __name__ == "__main__":
    pytest.main()
