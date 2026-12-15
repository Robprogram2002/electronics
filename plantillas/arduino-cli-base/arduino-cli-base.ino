// Plantilla base para Arduino CLI
// Recuerda que el nombre del archivo .ino debe coincidir con el nombre de su carpeta.

#ifndef LED_BUILTIN
#define LED_BUILTIN 2  // Común en ESP32 DevKit
#endif

constexpr unsigned long BLINK_INTERVAL_MS = 500;
unsigned long lastToggleMs = 0;
bool ledState = false;

void setup() {
    Serial.begin(115200);
    pinMode(LED_BUILTIN, OUTPUT);
    Serial.println("Sistema iniciado (Arduino CLI).");
}

void loop() {
    unsigned long now = millis();
    if (now - lastToggleMs >= BLINK_INTERVAL_MS) {
        lastToggleMs = now;
        ledState = !ledState;
        digitalWrite(LED_BUILTIN, ledState);
    }
}
