import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def is_origin(self):
        return self.x == 0 and self.y == 0

    def is_on_y_axis(self):
        return self.x == 0

    def is_on_x_axis(self):
        return self.y == 0

    def distance_to(self, other):
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

if __name__ == '__main__':
    x, y = map(float, input().split())
    M = Point(x, y)
    origin = Point(0, 0)
    
    print(f"Goc toa do: {M.is_origin()}")
    print(f"Truc tung: {M.is_on_y_axis()}")
    print(f"Truc hoanh: {M.is_on_x_axis()}")
    print(f"Khoang cach: {M.distance_to(origin):.2f}")