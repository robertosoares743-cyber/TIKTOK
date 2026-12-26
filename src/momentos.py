"""Acha na live os pontos em que o som sobe muito acima do normal: grito, risada, reação."""
import re
import subprocess

import numpy as np

from .core.erros import ErroModulo
from .core.ff import ferramenta


def volumes(arq):
    """Volume (dB) de cada segundo do arquivo."""
    r = subprocess.run([ferramenta("ffmpeg"), "-hide_banner", "-loglevel", "error", "-i", str(arq), "-vn", "-af",
                        "aresample=16000,aformat=channel_layouts=mono,asetnsamples=16000,astats=metadata=1:reset=1,"
                        "ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise ErroModulo(f"não consegui ouvir {arq.name}: {r.stderr.strip()[-200:]}")
    vs = [float(x) if x not in ("-inf", "nan") else -90.0 for x in re.findall(r"RMS_level=(\S+)", r.stdout)]
    if not vs:
        raise ErroModulo(f"{arq.name} não tem áudio")
    return np.maximum(np.array(vs), -90)


def escolher(vs, cfg):
    """Os maiores saltos contra o volume normal da vizinhança, sem janelas sobrepostas."""
    meia, n = cfg["vizinhanca_s"] // 2, len(vs)
    normal = np.array([np.median(vs[max(0, i - meia):i + meia + 1]) for i in range(n)])
    salto, achados = vs - normal, []
    for i in np.argsort(-salto):
        a, z = max(0, int(i) - cfg["antes_s"]), min(n, int(i) + cfg["depois_s"])
        if salto[i] < 3 or len(achados) >= cfg["quantos"]:
            break
        if all(z <= x["ini"] or a >= x["fim"] for x in achados):
            achados.append({"ini": a, "fim": z, "pico": int(i), "salto_db": round(float(salto[i]), 1)})
    return achados


def achar(cfg, arq):
    return escolher(volumes(arq), cfg["momentos"])
