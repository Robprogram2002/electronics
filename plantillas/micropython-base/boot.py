# boot.py - Se ejecuta al encender la placa antes de main.py
# Mantener ligero para evitar bloqueos al iniciar.
import gc

gc.collect()
