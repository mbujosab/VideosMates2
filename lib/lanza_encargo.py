#!/usr/bin/env python3
"""El lanzador de encargos está desde el 2026-12-21 en ../coordinacion/herramientas/lanza_encargo.py
(lo usan todas las sesiones). Este fichero solo lo llama con los mismos argumentos, para que sigan
valiendo las órdenes escritas con la ruta antigua. Uso y límites: cabecera del programa nuevo."""
import os
import sys
from pathlib import Path

NUEVO = Path(__file__).resolve().parents[2] / "coordinacion" / "herramientas" / "lanza_encargo.py"
if not NUEVO.is_file():
    sys.exit(f"No encuentro {NUEVO}")
print(f"(el lanzador está ahora en {NUEVO}; esta copia solo lo llama)", file=sys.stderr)
os.execv(sys.executable, [sys.executable, str(NUEVO), *sys.argv[1:]])
