# main.py - Plantilla base para ESP32 / Raspberry Pi Pico (MicroPython)
import sys
import time
from machine import Pin


def get_builtin_led() -> Pin:
    """Devuelve el LED integrado según la plataforma."""
    platform = sys.platform
    if platform == "rp2":
        # En Pico normal es Pin(25); en Pico W es Pin("LED")
        try:
            return Pin("LED", Pin.OUT)
        except (TypeError, ValueError):
            return Pin(25, Pin.OUT)
    # ESP32 DevKit suele usar GPIO 2
    return Pin(2, Pin.OUT)


def main() -> None:
    led = get_builtin_led()
    print("Sistema iniciado (MicroPython en", sys.platform, ")")
    while True:
        led.value(not led.value())
        time.sleep_ms(500)


if __name__ == "__main__":
    main()
