// #include <spaceInvaders.h>

// class Bullet {
//     public:
//         float x, y;
//         float old_x;
//         bool despawn;

//     Bullet(float x, float y)
//         : x(x), y(y), despawn(false) {}

//     void update(float dt) {
//         old_x = x;
//         x -= 1 * dt;
//         if (x < 0) {
//             despawn = true;
//         }
//     }

//     void render() {
//         StickCP2.Display.drawLine(old_x, y, old_x, y, BLACK);
//         StickCP2.Display.drawLine(x, y, x, y, WHITE);
//     }
// };

// class Player {
// public:
//     float y, v;
//     float old_y;
//     int health, score;

//     Player()
//         : y(0.0f), v(0.0f), health(125), score(0), old_y(0.0f) {}

//     void update(float dt, float imu_y) {
//         // v += a;
//         // Add limit
//         v *= 0.99;
//         old_y = y;
//         y += imu_y * dt;
//         if (y > 125){
//             y = 125;
//             v *= -0.7;
//         }
//         if (y < 10) {
//             y = 10;
//             v *= -0.7;
//         }
//     }

//     void render() {
//         StickCP2.Display.fillTriangle(230, old_y + 5, 230, old_y - 5, 210, old_y, BLACK);
//         StickCP2.Display.fillTriangle(230, y + 5, 230, y - 5, 210, y, TFT_CYAN);
//         StickCP2.Display.drawLine(235, 125, 235, 10, TFT_LIGHTGREY);
//         if (health > 70) {
//             StickCP2.Display.drawLine(235, health, 235, 10, GREEN);
//         } else if (health > 20) {
//             StickCP2.Display.drawLine(235, health, 235, 10, YELLOW);
//         } else {
//             StickCP2.Display.drawLine(235, health, 235, 10, RED);
//         }
        
//     }
// };

// class Enemy {
// public:
//     float x, y, speed;
//     float old_x, old_y;
//     bool passed;

//     Enemy()
//         : x(0.0f), y(0.0f), old_x(0.0f), old_y(0.0f), speed(1), passed(false) {
//             respawn();
//         }

//     void respawn() {
//         passed = false;
//         StickCP2.Display.fillRectangle(x - 5, y - 5, 10, 10, BLACK);
//         x = random(-20, -60);
//         y = random(10, 125);
//     }

//     void update(float dt) {
//         old_x = x;
//         old_y = y;
//         x += speed * dt;
//         if (x > 225) {
//             passed = true
//         }
//     }

//     void render() {
//         if (x > 0) {
//             StickCP2.Display.fillRectangle(old_x - 5, old_y - 5, 10, 10, BLACK)
//             StickCP2.Display.fillRectangle(x - 5, y - 5, 10, 10, RED)
//         }
//     }

// };

// void fire(auto bullets, Player player) {
//     auto bullet = Bullet(player.y, 225);
//     bullets.push_back(bullet);
// }

// float d(int x1, int y1, int x2, int y2) {
//     return (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2);
// }

// void invadeSpace() {
//     auto player = Player();
//     std::vector<Enemy*> enemies;
//     std::vector<Bullet*> bullets;
//     for (int i = 0, i < 10, i++) {
//         enemies.push_back(new Enemy());
//     }
//     StickCP2.Display.clear();
//     StickCP2.Display.setTextColor(RED);
//     StickCP2.Display.drawString("Aliens!", 120, 67);
//     delay(2000);
//     StickCP2.Display.clear();
//     int ticker = 100;
//     while (player.health > 0 && player.score < 20000 - 100) {
//         if bullets.size() > 0 {
//             if bullets[bullets.size() - 1]->x < 200 {
//                 fire(bullets, player);
//             }
//         } else {
//             fire(bullets, player);
//         }
//     }
//     return;
// }
