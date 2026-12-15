# Espacio de Trabajo de Electrónica, Robótica y Automatización

Repositorio personal para organizar proyectos integradores (robótica, automatización, sistemas embebidos) y experimentos cortos de electrónica analógica y digital.

## Estructura de carpetas

```text
.
├── proyectos/          # Proyectos integradores (cada uno con firmware/, hardware/, simulacion/, README.md)
├── experimentos/       # Prácticas cortas de aprendizaje y validación en laboratorio
│   ├── analogica/      # Filtros, amplificadores operacionales, fuentes, osciladores, etc.
│   └── digital/        # Compuertas, PWM, ADC/DAC, protocolos I2C/SPI/UART, lógica secuencial
├── librerias/          # Módulos propios reutilizables entre proyectos
│   ├── arduino/        # Headers y clases C/C++
│   └── micropython/    # Módulos .py reutilizables para ESP32 / Raspberry Pi Pico
├── plantillas/         # Plantillas base para arrancar proyectos o experimentos rápido
│   ├── platformio-base/
│   ├── arduino-cli-base/
│   ├── micropython-base/
│   └── experimento-base/
├── herramientas/       # Scripts auxiliares de Python (análisis serial, gráficas, CSV del osciloscopio)
└── docs/
    ├── inventario.md   # Inventario de placas, sensores, actuadores e instrumentación
    ├── datasheets/     # PDFs de referencia (ignorados en git por defecto)
    └── pinouts/        # Diagramas rápidos de pines
```

## Flujo de trabajo rápido

### 1. Crear un proyecto o experimento desde una plantilla
Copia la plantilla que necesites dentro de `proyectos/` o `experimentos/`:

```bash
cp -r plantillas/platformio-base proyectos/01-mi-proyecto/firmware
cp -r plantillas/arduino-cli-base proyectos/01-mi-proyecto/firmware
cp -r plantillas/micropython-base proyectos/01-mi-proyecto/firmware
cp -r plantillas/experimento-base experimentos/analogica/01-filtro-rc
```

### 2. Comandos frecuentes

#### PlatformIO (`pio`)
```bash
pio run -e uno               # Compilar para Arduino Uno (o esp32 / pico)
pio run -e esp32 -t upload   # Compilar y subir a ESP32
pio device monitor -b 115200 # Abrir monitor serial
```

#### Arduino CLI (`arduino-cli`)
```bash
arduino-cli board list
arduino-cli compile --fqbn arduino:avr:uno .
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
```

#### MicroPython (`mpremote`)
```bash
mpremote devs                # Listar placas conectadas
mpremote run main.py         # Ejecutar sin copiar a la memoria flash
mpremote cp main.py :main.py # Copiar a la placa
mpremote repl                # Abrir REPL interactivo (salir con Ctrl+])
```

### 3. Entorno Python para herramientas de laboratorio
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r herramientas/requirements.txt
```
