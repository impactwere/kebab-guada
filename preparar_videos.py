# Clips de Dreamina (Seedance 1.0 Fast, de ../Vídeos/clips-ia) -> vídeos de fondo de los capítulos de la portada.
# Igual que en Kebab San Roque: sin audio, bucle sin salto (los últimos 0,8 s se funden con el principio).
# Ordenador: 1280 de ancho. Móvil: recorte vertical 4:5 a todo el alto; el número es dónde centrar el recorte (0 izq., 1 der.).
# El tercer número son los segundos que se quitan del principio (en el pan, mientras cae la harina).
# El vídeo del asador es el mismo que en San Roque (la foto del capítulo 1 es la misma).
#   python preparar_videos.py
import os
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
CLIPS = {"2-pan.mp4": ("pan", 0.5, 1.0), "3-relleno.mp4": ("relleno", 0.5, 0), "4-kebab.mp4": ("kebab", 0.55, 0)}
FUNDIDO = 0.8


def main():
    org = os.path.join(AQUI, "..", "Vídeos", "clips-ia")
    dst = os.path.join(AQUI, "img", "cine", "video")
    os.makedirs(dst, exist_ok=True)
    for clip, (nombre, centro, inicio) in CLIPS.items():
        src = os.path.join(org, clip)
        if not os.path.exists(src):
            print(f"  falta {clip}")
            continue
        dur = -inicio + float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
        largo = dur - FUNDIDO
        for escala, crf, suf in (("scale=1280:-2:flags=lanczos", 27, ""), (f"crop=trunc(ih*0.8/2)*2:ih:(iw-ow)*{centro}:0", 26, "-movil")):
            ruta = os.path.join(dst, f"{nombre}{suf}.mp4")
            filtro = (f"[0:v]trim={inicio},setpts=PTS-STARTPTS,split[a][b];[a]trim={FUNDIDO}:{dur},setpts=PTS-STARTPTS[x];[b]trim=0:{FUNDIDO},setpts=PTS-STARTPTS[y];"
                      f"[x][y]xfade=transition=fade:duration={FUNDIDO}:offset={largo - FUNDIDO:.3f},"
                      f"{escala},fps=30,format=yuv420p[v]")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", filtro, "-map", "[v]", "-an",
                            "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high", "-movflags", "+faststart",
                            ruta], check=True)
            print(f"  {os.path.relpath(ruta, AQUI)}  {os.path.getsize(ruta) // 1024} KB")


if __name__ == "__main__":
    main()
