"""Transforma os trechos da pauta em pedaços sem gordura e leva todos os tempos do original para o vídeo pronto."""
from .core import ff


def _tirar(ini, fim, buracos):
    """O que sobra de [ini, fim] depois de tirar os buracos."""
    pedacos, t = [], ini
    for a, z in sorted(buracos):
        if a > t:
            pedacos.append((t, min(a, fim)))
        t = max(t, z)
    if t < fim:
        pedacos.append((t, fim))
    return [(a, z) for a, z in pedacos if z - a > .15]


def enxugar(ini, fim, silencios, palavras, folga):
    """Tira silêncio, mas nunca corta no meio de uma palavra: o que tem fala fica, com um respiro em cada ponta."""
    livres = []
    for a, z in silencios:
        a, z = a + folga, z - folga
        for p, q in _tirar(a, z, [(w["ini"] - folga / 2, w["fim"] + folga / 2) for w in palavras if w["fim"] > a and w["ini"] < z]) if z > a else []:
            if q - p > .15:
                livres.append((p, q))
    return _tirar(ini, fim, livres)


def pedacos(cfg, pauta, arquivos, palavras, vozes, fps):
    """Lista na ordem do vídeo. Cada pedaço dura um número inteiro de quadros, para som e imagem não se afastarem."""
    m, saida, t = cfg["montagem"], [], 0.0
    for n, x in enumerate(pauta["trechos"]):
        voz = vozes.get(n)
        if voz:
            partes = [(x["ini"], x["ini"] + voz["duracao"] + .15)]
        else:
            arq = arquivos[x["fonte"]]
            limite = ff.volume_medio(arq, x["ini"], x["fim"] - x["ini"]) - m["silencio_db"]
            partes = enxugar(x["ini"], x["fim"], ff.silencios(arq, x["ini"], x["fim"] - x["ini"], limite, m["silencio_s"]), palavras.get(x["fonte"], []), m["folga_s"])
        for a, z in partes:
            dur = max(round((z - a) * fps), 1) / fps
            saida.append({"trecho": n, "fonte": x["fonte"], "ini": a, "fim": a + dur, "t0": t, "t1": t + dur, "voz": bool(voz)})
            t += dur
    return saida


def levar(ps, quando, fonte=None):
    """Tempo do original para o do vídeo pronto. Se o ponto foi cortado, vale o começo do pedaço seguinte."""
    ps = [p for p in ps if fonte is None or p["fonte"] == fonte]
    for p in ps:
        if p["ini"] <= quando < p["fim"]:
            return p["t0"] + quando - p["ini"]
    depois = [p for p in ps if p["ini"] > quando]
    return min(depois, key=lambda p: p["ini"])["t0"] if depois else None


def falas(ps, palavras, vozes):
    """Palavras no tempo do vídeo pronto: as do original e, nos trechos narrados, as nossas."""
    from .core.legenda import repartir
    saida, vistos = [], set()
    for p in ps:
        if p["voz"]:
            if p["trecho"] not in vistos:
                vistos.add(p["trecho"])
                for f in vozes[p["trecho"]]["frases"]:
                    saida += [{**w, "ini": p["t0"] + w["ini"], "fim": p["t0"] + w["fim"], "nossa": True} for w in f.get("palavras") or repartir(f["texto"], f["ini"], f["fim"])]
            continue
        for w in palavras.get(p["fonte"], []):
            meio = (w["ini"] + w["fim"]) / 2
            if p["ini"] <= meio < p["fim"]:
                saida.append({"p": w["p"], "ini": p["t0"] + max(w["ini"], p["ini"]) - p["ini"], "fim": p["t0"] + min(w["fim"], p["fim"]) - p["ini"], "nossa": False})
    return saida
