class Cylinder:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height
        self.pi = 3.14

    def surface_area(self):
        return 2 * self.pi * self.radius * (self.radius + self.height)

    def volume(self):
        return self.pi * (self.radius ** 2) * self.height

if __name__ == '__main__':
    r, h = map(float, input().split())
    cyl = Cylinder(r, h)
    print(f"{cyl.surface_area():.2f} {cyl.volume():.2f}")