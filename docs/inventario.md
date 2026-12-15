# Inventario de Hardware y Taller

> Mantener este archivo actualizado ayuda a planificar nuevos proyectos y elegir componentes ya disponibles.

## 1. Placas y Microcontroladores

| Placa / Modelo               | Cantidad | MCU / Voltaje lógico | Notas (Wi-Fi/BT, bootloader, pines dañados, etc.) |
| :--------------------------- | :------: | :------------------- | :------------------------------------------------ |
| Arduino Uno (o clon)         |    2     | ATmega328P / 5V      | Sin wifi ni BT, todo funcionando                  |
| Arduino Nano / Mega          |    2     | 5V                   | Sin Wifi ni BT, todo funcionando                  |
| ESP32 (especificar módulo)   |    2     | ESP32 / 3.3V         | Con wifi y BT funcionando.                        |
| Raspberry Pi Pico (o Pico W) |    2     | RP2040 / 3.3V        | Versión pico (sin wifi)                           |

## 2. Sensores

| Sensor               | Cantidad | Interfaz (Analógico / I2C / SPI / UART / Digital) | Voltaje | Notas |
| :------------------- | :------: | :------------------------------------------------ | :-----: | :---- |
| *(Ejemplo: MPU6050)* |          | I2C                                               | 3.3V-5V |       |
| *(Ejemplo: HC-SR04)* |          | Digital                                           |   5V    |       |
|                      |          |                                                   |         |       |
|                      |          |                                                   |         |       |

## 3. Actuadores y Drivers

| Componente | Cantidad | Alimentación / Corriente | Driver asociado | Notas |
| :--- | :---: | :--- | :--- | :--- |
| *(Ejemplo: Servomotor SG90)* | | 5V | Directo / PCA9685 | |
| *(Ejemplo: Motor DC / Stepper)* | | | L298N / TB6612 / A4988 | |

## 4. Electrónica Analógica y Digital (Componentes)

### Pasivos
- **Resistencias:** *(ej. kit 1/4W 10Ω – 1MΩ, potenciómetros)*
- **Capacitores:** *(ej. cerámicos pF–µF, electrolíticos)*
- **Inductores:** *(si tienes)*

### Semiconductores y Circuitos Integrados
- **Diodos y LEDs:** *(ej. 1N4148, 1N4007, Zener, Schottky, LEDs)*
- **Transistores:** *(ej. 2N2222, BC547, MOSFET IRLZ44N / 2N7000)*
- **Amplificadores Operacionales:** *(ej. LM358, TL072, LM741)*
- **Reguladores / Potencia:** *(ej. LM7805, AMS1117, LM317, módulos buck/boost)*
- **Temporizadores y Lógica Digital:** *(ej. NE555, familia 74HCxx / CD40xx)*

## 5. Comunicación, Pantallas e Interfaz
- **Pantallas:** *(ej. OLED SSD1306 I2C, LCD 16x2)*
- **Módulos RF / Comunicación:** *(ej. nRF24L01, LoRa, Bluetooth)*
- **Entradas:** *(botones, encoders rotativos, joysticks)*

## 6. Instrumentación y Herramientas de Taller
- **Osciloscopio:** *(modelo, ancho de banda, canales)*
- **Multímetros:** *(modelos)*
- **Fuente de alimentación:** *(fija / regulable, voltaje y corriente máxima)*
- **Estación de soldadura:** *(modelo)*
- **Otros:** *(generador de funciones, analizador lógico, protoboards, etc.)*
