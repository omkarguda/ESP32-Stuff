import turtle

wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(1280, 720)
wn.title("Spinning Cube")

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other: float):
        return Vector(self.x * other, self.y * other, self.z * other)

    def __gt__(self, other):
        return self.mag() > other.mag()

    def __lt__(self, other):
            return self.mag() < other.mag()

    def mag(self):
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5

    def unit(self):
        return Vector(self.x / self.mag(), self.y / self.mag(), self.z / self.mag())

    def distance(self, other):
        return (self - other).mag()

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        x = self.y * other.z - self.z * other.y
        y = self.z * other.x - self.x * other.z
        z = self.x * other.y - self.y * other.x
        return Vector(x, y, z)

class Cube:
    def __init__(self, bl: Vector, tr: Vector):
        self.corners = [
            bl,
            Vector(tr.x, bl.y, bl.z),
            Vector(tr.x, tr.y, bl.z),
            Vector(bl.x, tr.y, bl.z),
            Vector(tr.x, bl.y, tr.z),
            Vector(bl.x, bl.y, tr.z),
            Vector(bl.x, tr.y, tr.z),
            tr,
        ]

class Camera:
    def __init__(self, center: Vector, normal: Vector, x: 1280, y: 720, max_render: 1000):
        self.normal = normal.unit()
        self.center = center
        self.screen_x = x
        self.screen_y = y
        self.horizon = max_render

    def draw_horizon(self):
        horizon = Vector()

    
wn.mainloop()