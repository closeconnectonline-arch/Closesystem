"""Lista las palabras de un tramo con tiempos RELATIVOS al inicio de la parte, listas para config.json.

Uso: python3 palabras.py <transcripcion.json> <desde-seg> <hasta-seg>
Salida: una línea por frase con cada palabra y su [s-e] ya restado el inicio del tramo.
"""
import json
import sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
a, b = float(sys.argv[2]), float(sys.argv[3])
for s in d:
    ws = [w for w in s["words"] if a <= w["s"] < b]
    if ws:
        print(" ".join(f'{w["w"]}[{w["s"] - a:.2f}-{w["e"] - a:.2f}]' for w in ws))
