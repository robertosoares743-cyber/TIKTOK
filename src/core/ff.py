import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import numpy as np

from .erros import ErroModulo


def ferramenta(nome):
    achado = shutil.which(nome)
    if achado:
        return achado
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    achados = sorted(base.glob(f"Gyan.FFmpeg*/**/{nome}.exe")) if base.exists() else []
    if not achados:
        raise ErroModulo(f"{nome} não encontrado: instale o FFmpeg (veja o README)")
    return str(achados[-1])


def ffmpeg(args, cwd=None):
    r = subprocess.run([ferramenta("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", *map(str, args)],
                       cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise ErroModulo(f"FFmpeg falhou: {r.stderr.strip()[-600:]}")


def sondar(arq):
    r = subprocess.run([ferramenta("ffprobe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(arq)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise ErroModulo(f"Arquivo de vídeo ilegível: {Path(arq).name}")
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    return {"duracao": float(d["format"].get("duration") or 0), "largura": v and v["width"], "altura": v and v["height"], "imagem": float((v or {}).get("duration") or d["format"].get("duration") or 0),
            "audio": bool(a)}


def volume_medio(arq, ini=0, dur=None):
    r = subprocess.run([ferramenta("ffmpeg"), "-hide_banner", "-ss", str(ini), *(["-t", str(dur)] if dur else []), "-i", str(arq), "-vn", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    linha = next((l for l in r.stderr.splitlines() if "mean_volume" in l), None)
    return float(linha.split("mean_volume:")[1].split()[0]) if linha else -99.0

def fps(arq):
    r = subprocess.run([ferramenta("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate,r_frame_rate", "-of", "json", str(arq)],
                       capture_output=True, text=True, encoding="utf-8")
    s = (json.loads(r.stdout or "{}").get("streams") or [{}])[0]
    a, _, b = (s.get("avg_frame_rate") or "30/1").partition("/")
    return float(a) / float(b or 1) if float(b or 1) and float(a) else 30.0


def medir_som(arq):
    """Volume integrado (LUFS) e pico real (dBTP), mais as medidas que o loudnorm pede na segunda passada."""
    r = subprocess.run([ferramenta("ffmpeg"), "-hide_banner", "-nostats", "-i", str(arq), "-vn", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ini, fim = r.stderr.rfind("{"), r.stderr.rfind("}")
    if r.returncode or ini < 0:
        raise ErroModulo(f"não consegui medir o som de {Path(arq).name}")
    d = json.loads(r.stderr[ini:fim + 1])
    return {k: float(d[k]) if d[k] not in ("-inf", "inf") else -99.0 for k in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")}


def parados(video, minimo, ruido_db=-55):
    """Trechos do vídeo pronto em que nada se move: [(segundo, duração)]."""
    r = subprocess.run([ferramenta("ffmpeg"), "-hide_banner", "-nostats", "-i", str(video), "-an", "-vf", f"scale=270:-2,freezedetect=n={ruido_db}dB:d={minimo}", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise ErroModulo(f"não consegui conferir o movimento de {Path(video).name}")
    a = [float(x) for x in re.findall(r"freeze_start: (-?[\d.]+)", r.stderr)]
    d = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", r.stderr)]
    return list(zip(a, d + [minimo] * (len(a) - len(d))))


def silencios(arq, ini, dur, limite_db, minimo):
    """Intervalos sem som dentro do trecho, no tempo do arquivo."""
    r = subprocess.run([ferramenta("ffmpeg"), "-hide_banner", "-nostats", "-ss", str(ini), "-t", str(dur), "-i", str(arq), "-vn", "-af",
                        f"silencedetect=noise={limite_db}dB:d={minimo}", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")

    a = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    z = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", r.stderr)]
    z += [dur] * (len(a) - len(z))
    return [(ini + max(x, 0), ini + min(y, dur)) for x, y in zip(a, z)]


def comeco_mexe(video, seg=1.0):
    """O trecho mais parado do começo (0 = foto parada), medido só na metade de cima: legenda e propaganda não contam como movimento. O arquivo é o vídeo pronto."""
    b = subprocess.run(["ffmpeg", "-v", "error", "-t", str(seg), "-i", str(video), "-vf", "fps=5,scale=54:96,format=gray,crop=54:48:0:0", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    q = np.frombuffer(b, np.uint8).reshape(-1, 48 * 54).astype(float)
    return float(np.abs(np.diff(q, axis=0)).mean(1).min()) if len(q) > 1 else 0.0
