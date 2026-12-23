import turtle
import time

wn = turtle.Screen()
wn.bgcolor("black")
wn.tracer(0)

class PointMass():
    def __init__(self, x, y, vx, vy, m, c):
        self.x = x
        self.vx = vx
        self.y = y
        self.vy = vy
        self.m = m
        self.c = c
        self.ax = 0
        self.ay = 0

    def update(self):
        self.vx += self.ax
        self.vy += self.ay
        self.x += self.vx
        self.y += self.vy

    def render(self, pen: turtle.Turtle):
        pen.goto(self.x, self.y)
        pen.shape("circle")
        pen.color(self.c)
        pen.stamp()

def distanceSq(a: PointMass, b: PointMass):
    return (a.y-b.y)**2 + (a.x-b.x)**2

pen = turtle.Turtle()
pen.speed(0)
pen.shapesize(0.4, 0.4, None)
pen.pu()
pen.color("white")
pen.ht()

a = PointMass(0, 0, 0, 0.05, 0.6, "red")
b = PointMass(100, 100, 0, -0.05, 0.6, "green")
c = PointMass(100, 0, -0.05, 0, 0.6, "blue")
d = PointMass(0, 100, 0.05, 0, 0.6, "yellow")

G = 5

points = [a, b, c]

while True:
    wn.update()
    for point in points:
        point.ax = 0
        point.ay = 0
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = (distanceSq(points[i], points[j]))**0.5
            if d < 1:
                print("Here")
                points[i].x, points[j].x = points[j].x, points[i].x
                points[i].y, points[j].y = points[j].y, points[i].y
            else:
                F = G * points[i].m * points[j].m / d**2
                Fx = F * abs((points[i].x - points[j].x)/d)
                Fy = F * abs((points[i].y - points[j].y)/d)
                if points[i].x > points[j].x:
                    points[i].ax -= Fx/points[i].m
                    points[j].ax += Fx/points[j].m
                else:
                    points[i].ax += Fx/points[i].m
                    points[j].ax -= Fx/points[j].m
                if points[i].y > points[j].y:
                    points[i].ay -= Fy/points[i].m
                    points[j].ay += Fy/points[j].m
                else:
                    points[i].ay += Fy/points[i].m
                    points[j].ay -= Fy/points[j].m
    # pen.clear()
    for point in points:
        point.update()
        point.render(pen)