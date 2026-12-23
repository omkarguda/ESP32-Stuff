#include <M5StickCPlus2.h>
#include "snake.h"
#include "bouncy.h"
#include "internet.h"
// #include "spaceInvaders.h"

float charge = 0.0;
char* programs[] = {"Ball", "Snake", "Wifi", "Power off"};
int current = 0;

void setup() {
    auto cfg = M5.config();
    StickCP2.begin(cfg);
    StickCP2.Display.setRotation(1);
    say_hi();
    Serial.begin(115200);
}

int getBatteryPercentage() {
    int volt = StickCP2.Power.getBatteryVoltage();
    return volt / 45;
}

void say_hi() {
    int percent = getBatteryPercentage();
    StickCP2.Display.setTextColor(BLUE);
    StickCP2.Display.setTextDatum(middle_center);
    StickCP2.Display.setTextSize(3);
    StickCP2.Display.clear();
    StickCP2.Display.drawString("Hello There!", 120, 67);
    StickCP2.Display.drawRoundRect(210, 5, 25, 12, 1, BLUE);
    float size = (21 * (float)(percent)/100);
    StickCP2.Display.fillRoundRect(212, 7, size, 8, 1, BLUE);
    StickCP2.Display.setTextSize(2);
    StickCP2.Display.drawString(programs[current], 120, 100);
}   

void loop() {
    StickCP2.update();
    if (StickCP2.BtnA.wasClicked()) {
        switch (current) {
            case 0:
                runBallApp();
                say_hi();
                break; 
            case 1:
                snek();
                say_hi();
                break;
            case 2:
                internet();
                say_hi();
                break;
            // case 3:
            //     invadeSpace();
            //     say_hi();
            case 3:
                StickCP2.Power.powerOff();
                break;
            default:
                say_hi();
        }
    }
    else if (StickCP2.BtnB.wasClicked()) {
        current = (current + 1) % 4;
        say_hi();
    }
    if (charge - getBatteryPercentage() > 4.0 || charge - getBatteryPercentage() < -4.0) {
        charge = getBatteryPercentage();
        say_hi();
    }
}