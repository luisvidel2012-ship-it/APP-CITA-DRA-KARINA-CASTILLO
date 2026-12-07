#!/usr/bin/env python3
"""Genera el QR de la landing. Uso: python3 scripts/generar-qr.py https://tu-dominio/  (requiere: pip install segno)"""
import sys, segno
url = sys.argv[1] if len(sys.argv) > 1 else "https://luisvidel2012-ship-it.github.io/app-cita-dra-karina-castillo/"
q = segno.make(url, error='h')
kw = dict(dark="#381048", light="#ffffff", border=3)
q.save("compartir/qr-dra-karina-castillo.svg", scale=10, **kw)
q.save("compartir/qr-dra-karina-castillo.png", scale=14, **kw)
print("QR generado para", url)
