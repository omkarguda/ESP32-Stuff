import turtle
import time

last_time = time.time()

wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(1360, 800)
wn.tracer(0)

size = (1280, 720)

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.ht()
pen.pu()


class Ball():
    def __init__(self, x, y, vx, vy, r):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.r = r
        self.rolling = False
        self.g = -1000
    
    def __str__(self):
        return "Ball"

    def update(self, dt):
        self.vx *= 1 - (0.0004 * int(self.rolling))
        self.x += self.vx * dt
        self.vy += self.g * dt
        self.y += self.vy * dt
        if self.y < -size[1] / 2 + self.r + 1 and abs(self.vy) < 5:
            self.rolling = True
        else:
            self.rolling = False

        if self.x + self.r > size[0] / 2:
            self.x = size[0] / 2 - self.r
            self.vx *= -0.8 * (1 - (0.2 * int(self.rolling)))
        if self.y + self.r > size[1] / 2:
            self.y = size[1] / 2 - self.r
            self.vy *= -0.8
        if self.x - self.r < -size[0] / 2:
            self.x = -size[0] / 2 + self.r
            self.vx *= -0.8 * (1 - (0.2 * int(self.rolling)))
        if self.y - self.r < -size[1] / 2:
            self.y = -size[1] / 2 + self.r
            self.vy *= -0.8

    def render(self, pen):
        pen.goto(self.x, self.y)
        pen.shape("circle")
        pen.shapesize(self.r / 10, self.r / 10, None)
        pen.stamp()


class Vector():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def unit(self):
        m = (self.x**2 + self.y**2)**0.5
        self.x /= m
        self.y /= m

    def dot(self, other: "Vector"):
        return self.x * other.x + self.y * other.y

class Wall():
    def __init__(self, length, mid: Vector, normal: Vector):
        self.length = length
        self.mid = mid
        self.normal = normal
        self.normal.unit()
        self.nv = Vector(self.mid.x + self.normal.x, self.mid.y + self.normal.y)

    def __str__(self):
        return "Wall"

    def render(self, pen: turtle.Turtle):
        pen.goto(self.mid.x, self.mid.y)
        pen.shape("square")
        pen.setheading(pen.towards(self.nv.x, self.nv.y))
        pen.shapesize(self.length / 20, 0.1, None)
        pen.stamp()


ball = Ball(-200, -200, 700, 700, 20)
ground = Wall(1280, Vector(0, -360), Vector(0, 1))
wallL = Wall(720, Vector(-640, 0), Vector(1, 0))
roof = Wall(1280, Vector(0, 360), Vector(0, 1))
wallR = Wall(720, Vector(640, 0), Vector(1, 1))

objects = [ball]
walls = [ground, wallL, wallR, roof]

while(True):
    wn.update()
    current = time.time()
    dt = current - last_time
    last_time = current
    pen.clearstamps()
    for wall in walls:
        wall.render(pen)
    for object in objects:
        for wall in walls:
            pos = Vector(object.x - wall.mid.x, object.y - wall.mid.y)
            d = pos.dot(wall.normal)
        object.update(dt)
        object.render(pen)


wn.mainloop()