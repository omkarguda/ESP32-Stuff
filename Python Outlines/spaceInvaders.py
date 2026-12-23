import turtle
import random
import time

current = time.time()
last = time.time()

wn = turtle.Screen()
wn.tracer(0)
wn.setup(1280, 1000)
wn.bgcolor("black")

player_shape = ((0, 0), (2.5, -7.5), (20, -10), (10, 10), (0, 20), (-10, 10), (-20, -10), (-2.5, -7.5))
wn.register_shape("player", player_shape)

pen = turtle.Turtle()
pen.pu()
pen.color("white")
pen.speed(0)
pen.ht()
pen.goto(-400, 400)
pen.pd()
for _ in range(4):
    pen.fd(800)
    pen.rt(90)
pen.pu()

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.despawn = False

    def render(self, drawer: turtle.Turtle):
        drawer.goto(self.x, self.y)
        drawer.color("yellow")
        drawer.shapesize(0.2, 1, None)
        drawer.shape("square")
        drawer.stamp()

    def update(self, dt):
        self.y += 1 * dt
        if self.y > 380:
            self.despawn = True

class Player:
    def __init__(self):
        self.x = 0
        self.a = 0
        self.max = 800
        self.health = 800
        self.v = 0
        self.score = 0

    def render(self, drawer: turtle.Turtle):
        drawer.goto(self.x, -380)
        drawer.color("light sky blue")
        drawer.shape("player")
        drawer.shapesize(1, 1, None)
        drawer.seth(90)
        drawer.stamp()
        drawer.shape("square")
        drawer.goto(0, -420)
        drawer.color("#838383")
        drawer.shapesize(40.5, 0.5, None)
        drawer.stamp()
        drawer.goto(-400 + self.health // 2, -420)
        if self.health / self.max > 0.45:
            drawer.color("#49FF52")
        elif self.health / self.max > 0.15:
            drawer.color("#FFF349")
        else:
            drawer.color("#E40B0B")
        drawer.shapesize(self.health // 20, 0.2, None)
        drawer.stamp()

    def l(self):
        self.a = 0.02

    def r(self):
        self.a = -0.02

    def stop(self):
        self.a = 0

    def update(self, dt):
        self.v += self.a
        if self.v > 1:
            self.v = 1
        elif self.v < -1:
            self.v = -1
        self.v *= 0.99
        self.x -= self.v * dt
        if self.x > 380:
            self.x = 380
            self.v *= -0.7
        elif self.x < -380:
            self.x = -380
            self.v *= -0.7

class Enemy:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.respawn()
        self.speed = 0.1
        self.passed = False

    def render(self, drawer: turtle.Turtle):
        if self.y < 380:
            drawer.goto(self.x, self.y)
            drawer.color("#FF4949")
            drawer.shape("square")
            drawer.shapesize(2, 2, None)
            drawer.stamp()

    def update(self, dt):
        self.y -= self.speed * dt
        if self.y < -380:
            self.passed = True

    def respawn(self):
        self.passed = False
        self.x = random.randint(-380, 380)
        self.y = random.randint(420, 600)

def fire(bullets):
    bullet = Bullet(player.x, -380)
    bullets.append(bullet)

def d(x1, y1, x2, y2):
    return (x1 - x2) ** 2 + (y1 - y2) ** 2

player = Player()

enemies = []
bullets = []

for _ in range(20):
    enemies.append(Enemy())


wn.listen()
wn.onkeypress(player.l, "Left")
wn.onkeypress(player.r, "Right")
wn.onkeyrelease(player.stop, "Left")
wn.onkeyrelease(player.stop, "Right")

while player.health > 0 and player.score < 100000 - 100:
    if bullets:
        if bullets[-1].y > -200:
            fire(bullets)
    else:
        fire(bullets)
    current = time.time()
    dt = (current - last) * 1000
    last = current
    wn.update()
    pen.clear()
    player.update(dt)
    player.render(pen)
    for enemy in enemies:
        enemy.update(dt)
        enemy.speed = 0.1 * (1 + player.score/200000)
        if enemy.passed:
            player.health -= 80
            enemy.respawn()
        enemy.render(pen)
    
    for bullet in bullets:
        bullet.update(dt)
        bullet.render(pen)
        if bullet.despawn:
            bullets.remove(bullet)
            bullet = None

    for enemy in enemies:
        for bullet in bullets:
            if d(enemy.x, enemy.y, bullet.x, bullet.y) < 1600:
                enemy.respawn() 
                player.score += 100
                bullets.remove(bullet)
                bullet = None

    pen.goto(-550, 250)
    pen.color("White")
    pen.write("Score:\n" + str(player.score), True, "center", ("Comic Sans", 40, "normal"))
    pen.goto(-400, 400)
    pen.pd()
    for _ in range(4):
        pen.rt(90)
        pen.fd(800)
    pen.pu()

if player.health != 0:
    wn.clear()
    wn.bgcolor("black")
    pen.goto(0, -50)
    pen.color("Chartreuse")
    pen.write("YOU WIN!", True, "center", ("Comic Sans", 100, "normal"))

else:
    wn.clear()
    wn.bgcolor("black")
    pen.goto(0, -50)
    pen.color("red")
    pen.write("YOU LOSE!", True, "center", ("Comic Sans", 100, "normal"))

wn.mainloop()