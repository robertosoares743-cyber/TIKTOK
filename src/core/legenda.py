"""Lê legendas prontas e devolve palavra por palavra, com tempo."""
import json
import re

from .erros import ErroModulo

_MARCA = r"<((?:\d+:)?\d+:\d+[.,]\d+)>"


def tempo(t):
    """'1:02:03,5', '02:03' ou número, em segundos."""
    if isinstance(t, (int, float)):
        return float(t)
    s = 0.0
    try:
        for p in str(t).strip().replace(",", ".").split(":"):
            s = s * 60 + float(p)
    except ValueError:
        raise ErroModulo(f"tempo inválido: {t!r}") from None
    return s


def tempo_txt(s):
    s = int(s)
    return f"{s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}"


def repartir(texto, ini, fim):
    """Sem tempo por palavra no arquivo, divide o da frase pelo tamanho de cada uma."""
    ps = texto.split()
    total, t, saida = sum(len(p) + 1 for p in ps) or 1, ini, []
    for p in ps:
        z = t + (fim - ini) * (len(p) + 1) / total
        saida.append({"p": p, "ini": t, "fim": z})
        t = z
    return saida


def por_frase(ws):
    """Palavras com tempo, separadas em frases pela pontuação."""
    grupos = [[]]
    for w in ws:
        grupos[-1].append(w)
        if w["p"][-1] in ".?!…":
            grupos.append([])
    return [g for g in grupos if g]


def casar(texto, ini, fim, ouvidas):
    """Palavras do texto no tempo em que foram ouvidas; a que não casou fica entre as vizinhas."""
    import difflib
    chave = lambda s: re.sub(r"\W", "", s.lower())
    saida = repartir(texto, ini, fim)
    fixas = {}
    for a, b, n in difflib.SequenceMatcher(None, [chave(w["p"]) for w in saida], [chave(w["p"]) for w in ouvidas], autojunk=False).get_matching_blocks():
        fixas.update({a + k: ouvidas[b + k] for k in range(n)})
    marcos = [(-1, ini)] + [(k, None) for k in sorted(fixas)] + [(len(saida), fim)]
    for (a, _), (b, _) in zip(marcos, marcos[1:]):
        t0, t1 = fixas[a]["fim"] if a in fixas else ini, fixas[b]["ini"] if b in fixas else fim
        for w, r in zip(saida[a + 1:b], repartir(" ".join(w["p"] for w in saida[a + 1:b]), t0, max(t1, t0))):
            w.update(ini=r["ini"], fim=r["fim"])
        if b in fixas:
            saida[b].update(ini=max(fixas[b]["ini"], ini), fim=min(max(fixas[b]["fim"], fixas[b]["ini"] + .05), fim + .2))
    return saida


def _marcadas(linha, ini, fim):
    """Legenda automática do YouTube (.vtt) já traz o tempo de cada palavra."""
    partes = re.split(_MARCA, linha)
    blocos = [(ini, partes[0])] + [(tempo(partes[n]), partes[n + 1]) for n in range(1, len(partes) - 1, 2)]
    blocos = [(t, re.sub(r"<[^>]+>", "", x).strip()) for t, x in blocos]
    blocos = [(t, x) for t, x in blocos if x]
    return [w for n, (t, x) in enumerate(blocos) for w in repartir(x, t, blocos[n + 1][0] if n + 1 < len(blocos) else min(fim, t + .6))]


def _limpar(texto):
    texto = re.sub(r"<[^>]+>|\[[^\]]*\]|♪", " ", texto)
    return re.sub(r"\s+", " ", texto.replace("&nbsp;", " ").replace("&amp;", "&")).strip()


def ler(arquivo):
    """Palavras com tempo a partir de .srt, .vtt, .json ({t, fim, texto}) ou da transcrição copiada da página (.txt)."""
    try:
        bruto = arquivo.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as e:
        raise ErroModulo(f"legenda ilegível: {arquivo.name} ({type(e).__name__})") from None
    if arquivo.suffix == ".tsv":  # a nossa, feita pelo comando transcrever: início, fim, palavra
        linhas = [l.split("\t") for l in bruto.splitlines() if l.strip() and not l.startswith("#")]
        if any(len(l) != 3 for l in linhas):
            raise ErroModulo(f"{arquivo.name}: cada linha tem início, fim e palavra, separados por tab")
        return [{"p": l[2].strip(), "ini": tempo(l[0]), "fim": tempo(l[1])} for l in linhas if l[2].strip()]
    falas, exatas = [], []
    if arquivo.suffix == ".json":
        falas = [[float(f["t"]), float(f["fim"]) if f.get("fim") else None, f["texto"]] for f in json.loads(bruto)]
    elif arquivo.suffix in (".srt", ".vtt"):
        for b in re.split(r"\n\s*\n", bruto):
            m = re.search(r"((?:\d+:)?\d+:\d+[.,]\d+)\s*-->\s*((?:\d+:)?\d+:\d+[.,]\d+)[^\n]*\n(.*)", b, re.S)
            if not m:
                continue
            ini, fim = tempo(m[1]), tempo(m[2])
            for linha in m[3].splitlines():
                if re.search(_MARCA, linha):
                    exatas += _marcadas(linha, ini, fim)
            falas.append([ini, fim, m[3]])
    else:
        for linha in bruto.splitlines():
            m = re.match(r"\s*((?:\d+:)?\d{1,2}:\d{2})\b\s*(.*)", linha)
            if m:
                falas.append([tempo(m[1]), None, m[2]])
            elif falas and linha.strip():
                falas[-1][2] += " " + linha
    if exatas:
        return exatas
    limpas = []
    for ini, fim, texto in falas:
        texto = _limpar(texto)
        if texto and not (limpas and texto == limpas[-1][2]):  # legenda automática repete a linha anterior
            limpas.append([ini, fim, texto])
    if not limpas:
        raise ErroModulo(f"legenda sem tempos legíveis: {arquivo.name}")
    saida = []
    for n, (ini, fim, texto) in enumerate(limpas):
        prox = limpas[n + 1][0] if n + 1 < len(limpas) else float("inf")
        saida += repartir(texto, ini, max(min(fim or ini + .45 * len(texto.split()), prox), ini + .1))
    return saida




def agrupar(palavras, maximo, letras):
    """Poucas palavras por vez; pausa longa, fim de frase e troca de quem fala também quebram."""
    grupos = []
    for w in palavras:
        g = grupos[-1] if grupos else None
        if (g and len(g) < maximo and w.get("nossa") == g[-1].get("nossa") and sum(len(x["p"]) + 1 for x in g) + len(w["p"]) <= letras
                and w["ini"] - g[-1]["fim"] < .6 and not g[-1]["p"].endswith((".", "!", "?"))):
            g.append(w)
        else:
            grupos.append([w])
    return grupos
