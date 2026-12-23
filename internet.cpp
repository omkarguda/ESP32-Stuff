#include <internet.h>

// Replace these with your school's actual network details.
static const char* EAP_SSID     = "NUS_STU";
static const char* EAP_IDENTITY = "NUSSTU\\E1430705";
static const char* EAP_USERNAME = "NUSSTU\\E1430705";
static const char* EAP_PASSWORD = "SoSa28262761!";

String getWiFiStatus(wl_status_t status) {
    switch (status) {
        case WL_IDLE_STATUS:     return "IDLE";
        case WL_NO_SSID_AVAIL:   return "NO SSID AVAILABLE";
        case WL_SCAN_COMPLETED:  return "SCAN COMPLETED";
        case WL_CONNECTED:       return "CONNECTED";
        case WL_CONNECT_FAILED:  return "CONNECT FAILED";
        case WL_CONNECTION_LOST: return "CONNECTION LOST";
        case WL_DISCONNECTED:    return "DISCONNECTED";
        default:                 return "UNKNOWN STATUS";
    }
}

void internet() {
    StickCP2.Display.clear();
    StickCP2.Display.setTextSize(3);

    if (WiFi.status() != WL_CONNECTED) {
        WiFi.disconnect(true);
        WiFi.mode(WIFI_STA);
        WiFi.begin(
            EAP_SSID,
            WPA2_AUTH_PEAP,
            EAP_IDENTITY,
            EAP_USERNAME,
            EAP_PASSWORD
        );

        unsigned long startTime = millis();

        while (WiFi.status() != WL_CONNECTED) {
            StickCP2.update();

            StickCP2.Display.clear();
            StickCP2.Display.setTextSize(2);
            StickCP2.Display.setTextColor(BLUE);

            String status = getWiFiStatus(WiFi.status());
            StickCP2.Display.drawString(status, 120, 67);

            if (StickCP2.BtnA.wasClicked()) {
                WiFi.disconnect();
                return;
            }

            if (millis() - startTime >= 30000) {
                StickCP2.Display.clear();
                StickCP2.Display.setTextColor(RED);
                StickCP2.Display.drawString(
                    "Connection timeout", 120, 67
                );
                delay(1500);
                return;
            }

            delay(250);
        }
    }

    // Display connection information.
    StickCP2.Display.clear();
    StickCP2.Display.setTextSize(2);
    StickCP2.Display.setTextColor(GREEN);

    String ip = WiFi.localIP().toString();

    StickCP2.Display.drawString("Connected!", 120, 50);
    StickCP2.Display.drawString(ip, 120, 80);

    while (true) {
        StickCP2.update();

        if (StickCP2.BtnA.wasClicked()) {
            break;
        }

        delay(100);
    }
}