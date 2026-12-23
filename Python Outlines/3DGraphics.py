import turtle

# Set up the screen
wn = turtle.Screen()
wn.title("Temple Run")
wn.bgcolor("black")
# wn.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.ht()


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


class Line:
    def __init__(self, point: Vector, gradient: Vector):
        self.point = point
        self.gradient = gradient

    def k_sub(self, k):
        return Vector(
            self.point.x + k * self.gradient.x,
            self.point.y + k * self.gradient.y,
            self.point.z + k * self.gradient.z,
        )


class Camera:
    def __init__(self, normal: Vector, center: Vector, horizon, width, height):
        self.normal = normal.unit()
        self.center = center
        self.horizon = horizon
        self.vp = self.center + self.normal * horizon
        self.d = self.normal.dot(center)
        self.step = 100
        self.width = width
        self.height = height
        self.ymax = 0

    def line_intersect(self, line: Line):
        if self.normal.dot(line.gradient) == 0:
            return -1
        k = (self.d - self.normal.dot(line.point)) / (self.normal.dot(line.gradient))
        return line.k_sub(k)

    def point_distance(self, point: Vector):
        return abs(self.normal.dot(point) - self.d) / self.normal.mag()

    def get_point(self, point: Vector):
        projector = Line(self.vp, point - self.vp)
        pre_result = self.line_intersect(projector)
        if pre_result == -1:
            return -1, -1
        pre_point = pre_result - self.center
        basis1 = Vector(
            0 if self.normal.y == 0 else -self.normal.y,
            0 if self.normal.x == 0 else self.normal.x,
            0,
        )
        basis2 = self.normal.cross(basis1)
        x = pre_point.dot(basis1) / basis1.mag()
        y = pre_point.dot(basis2) / basis2.mag()
        if y > self.ymax:
            self.ymax = y
        return x, y

    def draw_point(self, point: Vector, pen: turtle.Turtle):
        x, y = self.get_point(point)
        if x == -1:
            return
        if (
            self.normal.dot(point) - self.d >= 0
            and self.point_distance(point) <= self.horizon
        ):
            pen.penup()
            pen.goto(x, y)
            pen.dot(10)

    def draw_horizon(self, pen):
        if self.ymax < self.height // 2:
            pen.penup()
            pen.goto(-self.width // 2, self.ymax)
            pen.pendown()
            pen.goto(self.width // 2, self.ymax)

    def draw_parallel(self, line: Line, pen):
        shift = self.point_distance(line.point)
        point = line.point - self.normal * shift
        actual = Line(point, line.gradient)
        k = (self.center - point).dot(line.gradient) / (line.gradient.mag() ** 2)
        adder = 0.1
        start = k + adder
        d = actual.k_sub(start)
        while self.center.distance(d) < (self.width**2 + self.height**2) ** 0.5:
            start += adder
            d = actual.k_sub(start)
        adder = -0.1
        end = k + adder
        d = actual.k_sub(end)
        while self.center.distance(d) < self.horizon:
            end += adder
            d = actual.k_sub(end)
        self.draw_segment(actual.k_sub(start), actual.k_sub(end), pen)

    def draw_line(self, line: Line, pen: turtle.Turtle):
        if self.normal.dot(line.gradient) == 0:
            self.draw_parallel(line, pen)
            return
        k = (self.d - self.normal.dot(line.point)) / (self.normal.dot(line.gradient))
        adder = 0.1
        if self.normal.dot(line.k_sub(k + adder)) - self.d < 0:
            adder = -0.1
        unit = self.point_distance(line.k_sub(k + adder))
        steps = self.horizon / unit
        k_lim = k + adder * (steps - 1)
        self.draw_segment(line.k_sub(k + adder), line.k_sub(k_lim - adder), pen)

    def draw_segment(self, p1: Vector, p2: Vector, pen: turtle.Turtle):
        start = self.get_point(p1)
        end = self.get_point(p2)
        pen.penup()
        pen.goto(start[0], start[1])
        pen.pendown()
        pen.goto(end[0], end[1])

    def fd(self):
        self.center += self.normal * self.step

    def bk(self):
        self.center -= self.normal * self.step


camera = Camera(Vector(1.2, 1.1, 1.4), Vector(-300, -300, -350), 1200, 800, 600)
# camera.draw_horizon(pen)

origin = Vector(0, 0, 0)
x_axis = Line(origin, Vector(1, 0, 0))
y_axis = Line(origin, Vector(0, 1, 0))
z_axis = Line(origin, Vector(0, 0, 1))

pen.speed(0)

pen.color("red")
camera.draw_point(origin, pen)
pen.color("red")
camera.draw_line(x_axis, pen)
pen.color("chartreuse")
camera.draw_line(y_axis, pen)
pen.color("blue")
camera.draw_line(z_axis, pen)

pen.color("white")

camera.draw_segment(Vector(200, 200, 0), Vector(200, 0, 0), pen)
camera.draw_segment(Vector(200, 200, 0), Vector(0, 200, 0), pen)
camera.draw_segment(Vector(200, 200, 200), Vector(200, 0, 200), pen)
camera.draw_segment(Vector(200, 200, 200), Vector(0, 200, 200), pen)
camera.draw_segment(Vector(0, 0, 200), Vector(200, 0, 200), pen)
camera.draw_segment(Vector(0, 0, 200), Vector(0, 200, 200), pen)
camera.draw_segment(Vector(0, 200, 200), Vector(0, 200, 0), pen)
camera.draw_segment(Vector(200, 0, 200), Vector(200, 0, 0), pen)
camera.draw_segment(Vector(200, 200, 0), Vector(200, 200, 200), pen)
camera.draw_segment(Vector(200, 200, 0), Vector(200, 200, 200), pen)
wn.mainloop()
