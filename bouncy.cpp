#include <bouncy.h>

void runBallApp() {
  float px = 120;
  float py = 67;

  float threshold = 0.1;

  float vx = 0;
  float vy = 0;
  float pvx = 0;
  float pvy = 0;

  int r = 15;

  int ticker = 10;

  float cor = -0.7;

  float squishx = 0;
  float squishy = 0;

  float rigidity = 0.8;

  bool paused = false;

  StickCP2.Display.clear();
  StickCP2.Display.setRotation(1);
  StickCP2.Display.setTextDatum(middle_center);
  StickCP2.Display.setTextSize(3);
  StickCP2.Display.drawString("Ball", StickCP2.Display.width() / 2,
                                StickCP2.Display.height() / 2);

  while(!paused) {
    StickCP2.update();
    auto update = StickCP2.Imu.update();
    auto data = StickCP2.Imu.getImuData();

    StickCP2.Display.fillEllipse(px, py, r-r*0.01*squishx, r-r*0.01*squishy, BLACK);
    StickCP2.Display.fillCircle(px, py, r, BLACK);
    squishx *= rigidity;
    squishy *= rigidity;

    //Update pos

    if (abs(data.accel.x) > 0.05) { //Readings are switched cuz set rotation 3
      vy += 200 * (data.accel.x / (1000 / ticker));
    }
    if (abs(data.accel.y) > 0.05) {
      vx += 200 * (data.accel.y / (1000 / ticker));
    }

    vx *= 0.995;
    vy *= 0.995;

    //240 px/s 0.0251m/s

    px += vx/ticker;
    py += vy/ticker;

    if (px < r) {
      vx *= cor;
      px = r + ((r - px) * cor * -1);
    } 
    else if (px > 240 - r) {
      vx *= cor;
      px = (240 - r) - (px - (240 - r)) * cor * -1;
    }

    if (py < r) {
      vy *= cor;
      py = r + ((r - py) * cor * -1);
    } 
    else if (py > 135 - r) {
      vy *= cor;
      py = (135 - r) - (py - (135 - r)) * cor * -1;
    }
    if (squishx < 1) {
      squishx = 0;
    }
    else if (squishx > 40) {
        squishx = 40;
    }
    if (squishy < 1) {
      squishy = 0;
    }
    else if (squishy > 40) {
        squishy = 40;
    }
    if (pvx > 0 && vx < 0) {
      squishx = pvx - vx;
    }
    else if (pvx < 0 && vx > 0) {
      squishx = vx - pvx;
    }
    if (pvy > 0 && vy < 0) {
      squishy = pvy - vy;
    } 
    else if (pvy < 0 && vy > 0) {
      squishy = vy - pvy;
    }
    StickCP2.Display.drawEllipse(px, py, r-r*0.01*squishx, r-r*0.01*squishy, RED);
    pvx = vx;
    pvy = vy;
    delay(ticker);
    if (StickCP2.BtnA.wasClicked()) {
      paused = true;
    }
  }
  return;
}
