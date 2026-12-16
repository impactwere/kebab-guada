"""Convierte originales locales a WebP con FFmpeg: python preparar_fotos.py ruta-dentro-del-proyecto.
Si FFmpeg no se puede ejecutar, usa Pillow. No lee ni escribe fuera del proyecto.
"""
from pathlib import Path
import argparse
import subprocess
from PIL import Image

ROOT = Path(__file__).resolve().parent

def convertir(origen, destino, cine=False):
    origen, destino = Path(origen).resolve(), Path(destino).resolve()
    if not origen.is_relative_to(ROOT) or not destino.is_relative_to(ROOT):
        raise ValueError('Origen y destino deben estar dentro del proyecto')
    destino.mkdir(parents=True, exist_ok=True)
    for f in sorted(origen.iterdir()):
        if f.suffix.lower() not in ('.png', '.jpg', '.jpeg'):
            continue
        out = destino / (f.stem + '.webp')
        escala = '1536:1024' if cine else '1200:-2'
        try:
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(f), '-vf', 'scale='+escala, '-c:v', 'libwebp', '-quality', '80', str(out)], check=True)
        except (OSError, subprocess.CalledProcessError):
            im = Image.open(f).convert('RGB')
            size = (1536, 1024) if cine else (1200, round(im.height*1200/im.width))
            im.resize(size, Image.Resampling.LANCZOS).save(out, 'WEBP', quality=80)
            print('Pillow (FFmpeg no disponible):', out.relative_to(ROOT))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('origen')
    args = ap.parse_args()
    convertir(ROOT / args.origen, ROOT / 'img/fotos')
