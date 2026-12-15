#!/usr/bin/env python3
"""Captura líneas recibidas por puerto serial y las guarda en un archivo CSV con marca de tiempo."""

import argparse
import csv
import time
from pathlib import Path

import serial


def main() -> None:
    parser = argparse.ArgumentParser(description="Logger serial a CSV para mediciones de laboratorio.")
    parser.add_argument("port", help="Puerto serial (ej. /dev/ttyACM0 o /dev/ttyUSB0)")
    parser.add_argument("-b", "--baudrate", type=int, default=115200, help="Baudrate (default: 115200)")
    parser.add_argument("-o", "--output", default="captura_serial.csv", help="Archivo CSV de salida")
    args = parser.parse_args()

    out_path = Path(args.output)
    print(f"Escuchando en {args.port} @ {args.baudrate} baud -> {out_path} (Ctrl+C para detener)")

    t0 = time.monotonic()
    with serial.Serial(args.port, args.baudrate, timeout=1) as ser, out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["t_s", "raw_line"])
        try:
            while True:
                line = ser.readline().decode("utf-8", errors="replace").strip()
                if line:
                    t = round(time.monotonic() - t0, 4)
                    writer.writerow([t, line])
                    print(f"[{t:8.4f}s] {line}")
        except KeyboardInterrupt:
            print(f"\nCaptura finalizada. Datos guardados en {out_path}")


if __name__ == "__main__":
    main()
