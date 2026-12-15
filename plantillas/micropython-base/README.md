# Plantilla MicroPython (ESP32 / Raspberry Pi Pico)

## Uso rápido con `mpremote`

```bash
# Ver placas disponibles
mpremote devs

# Ejecutar main.py directamente desde la PC sin sobreescribir la flash
mpremote run main.py

# Montar la carpeta actual y abrir REPL (útil para probar módulos en desarrollo)
mpremote mount . repl

# Subir archivos a la placa para ejecución autónoma
mpremote cp boot.py :boot.py
mpremote cp main.py :main.py
mpremote reset
```
