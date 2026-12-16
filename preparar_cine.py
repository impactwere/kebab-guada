"""Convierte los planos locales a WebP 1536x1024: python preparar_cine.py ruta-dentro-del-proyecto."""
import argparse
from preparar_fotos import ROOT, convertir

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('origen')
    args = ap.parse_args()
    convertir(ROOT / args.origen, ROOT / 'img/cine', cine=True)
