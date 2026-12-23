#include <snake.h>

bool playing = false;

int snakeLength = 2;

class Segment {
public:
    int x, y;
    int old_x, old_y;
    int dir; // 0=right, 1=up, 2=left, 3=down
    bool isHead;
    int snakeSize;
    Segment* parent;

    Segment(int x, int y)
        : x(x), y(y), old_x(x), old_y(y), dir(0),
          isHead(true), snakeSize(12), parent(nullptr) {}

    Segment(int x, int y, Segment* parent)
        : x(x), y(y), old_x(x), old_y(y), dir(0),
          isHead(false), snakeSize(12), parent(parent) {}

    void update() {
        old_x = x;
        old_y = y;

        if (!isHead) {
            x = parent->old_x;
            y = parent->old_y;
        } else {
            switch (dir) {
                case 0: x += 1; break;
                case 1: y -= 1; break;
                case 2: x -= 1; break;
                case 3: y += 1; break;
            }

            if (x < 0) x = 19;
            else if (x > 19) x = 0;
            if (y < 0) y = 10;
            else if (y > 10) y = 0;
        }
    }

    void left() {
        dir = (dir + 1) % 4;
    }

    void right() {
        dir = (dir + 3) % 4;
    }

    void render() {
        StickCP2.Display.fillCircle(
            x * snakeSize + snakeSize / 2,
            y * snakeSize + snakeSize / 2,
            snakeSize / 2, GREEN);
    }
};

class Apple {
    public:
    int x, y;
    int appleSize;
    Apple() : x(0), y(0), appleSize(12) {}

    void spawn() {
        x = random(0, 20);
        y = random(0, 11);
    }

    void render() {
        StickCP2.Display.fillCircle(
            x * appleSize + appleSize / 2,
            y * appleSize + appleSize / 2,
            appleSize / 2, RED);
    }
};

void snek() {
    StickCP2.Display.setTextSize(3);
    auto apple = Apple();
    apple.spawn();
    std::vector<Segment*> segments;
    segments.push_back(new Segment(10, 5));
    int snakeLength = 5;
    for (int i = 1; i < snakeLength; i++) {
        segments.push_back(new Segment(10 - i, 5, segments[i - 1]));
    }
    StickCP2.Display.clear();
    StickCP2.Display.setTextColor(BLUE);
    StickCP2.Display.drawString("Snake!", 120, 67);
    delay(2000);
    StickCP2.Display.clear();
    playing = true;
    int ticker = 100;
    while (playing) {
        StickCP2.update();
        if(StickCP2.BtnA.wasPressed()) {
            segments[0]->right();
        }
        if(StickCP2.BtnB.wasPressed()) {
            segments[0]->left();
        }
        StickCP2.Display.clear();
        for (auto segment : segments) {
            if (segment->parent != nullptr) {
                if (segment->x == segments[0]->x && segment->y == segments[0]->y) {
                    StickCP2.Display.clear();
                    StickCP2.Display.setTextColor(RED);
                    StickCP2.Display.drawString("Game Over!", 120, 67);
                    delay(2000);
                    return; // Game over
                }
            }
            segment->update();
            segment->render();
        }
        apple.render();
        if (segments[0]->x == apple.x && segments[0]->y == apple.y) {
            bool safe = false;
            while (!safe) {
                safe = true;
                apple.spawn();
                for (auto segment : segments) {
                    if (segment->x == apple.x && segment->y == apple.y) {
                        safe = false;
                        break;
                    }
                }
            }
            segments.push_back(new Segment(
                segments.back()->old_x, segments.back()->old_y,
                segments.back()));
            snakeLength += 1;
            if (snakeLength % 5 == 0) {
                ticker = max(20, ticker - 10);                
            }
            if (snakeLength >= 30) {
                StickCP2.Display.clear();
                StickCP2.Display.setTextColor(GREEN);
                StickCP2.Display.drawString("You Win!", 120, 67);
                delay(2000);
                return; // Win condition
            }
        }
        delay(ticker);
    }
}