# Plantilla Arduino CLI

> Nota: al copiar esta carpeta para un nuevo proyecto, renombra el archivo `.ino` para que tenga exactamente el mismo nombre que la carpeta que lo contiene.

## FQBN comunes

- **Arduino Uno:** `arduino:avr:uno`
- **Arduino Nano:** `arduino:avr:nano`
- **ESP32 Dev Module:** `esp32:esp32:esp32`
- **Raspberry Pi Pico (earlephilhower):** `rp2040:rp2040:rpipico`

## Uso rápido

```bash
# Detectar placas conectadas
arduino-cli board list

# Compilar
arduino-cli compile --fqbn arduino:avr:uno .

# Subir (ajusta el puerto según board list)
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .

# Monitor serial
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
```
