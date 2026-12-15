#include <Arduino.h>

#ifndef LED_BUILTIN
#define LED_BUILTIN 2  // Común en muchas placas ESP32 DevKit
#endif

constexpr uint32_t BLINK_INTERVAL_MS = 500;
uint32_t lastToggleMs = 0;
bool ledState = false;

void setup() {
    Serial.begin(115200);
    pinMode(LED_BUILTIN, OUTPUT);
    Serial.println("Sistema iniciado (PlatformIO).");
}

void loop() {
    const uint32_t now = millis();
    if (now - lastToggleMs >= BLINK_INTERVAL_MS) {
        lastToggleMs = now;
        ledState = !ledState;
        digitalWrite(LED_BUILTIN, ledState);
    }
}
