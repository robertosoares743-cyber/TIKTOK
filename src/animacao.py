"""Animações próprias que explicam uma ideia, por cima da imagem real (VISUAL.md, 29/12/2026).

Tudo é desenho nosso em ASS: não usa imagem de terceiro nem finge ser registro real. A lista e o uso ficam em BIBLIOTECA_VISUAL.md."""

import re
import unicodedata

TIPOS = {"desenho": ("passos",), "versus": ("esquerda", "direita"), "barras": ("itens",), "contador": ("de", "ate"), "linha": ("marcos",)}
X0, X1, TOPO, ALTURA = 180, 900, 940, 320      # dentro da área que a interface do TikTok não cobre, acima da legenda


def faltas(a):
    """O que falta na animação pedida pela pauta."""
    if a.get("tipo") not in TIPOS:
        return [f"animação '{a.get('tipo')}' não existe; use {', '.join(TIPOS)}"]
    return [f"animação {a['tipo']}: falta {c}" for c in TIPOS[a["tipo"]] if a.get(c) in (None, "", [])]


def chave(t):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", str(t).lower()).encode("ascii", "ignore").decode())


def partes(a):
    """Quantos elementos a animação mostra, um de cada vez."""
    return {"versus": 3 if a.get("vence") else 2, "contador": 1}.get(a["tipo"]) or min(len(a.get({"barras": "itens", "linha": "marcos", "desenho": "passos"}[a["tipo"]]) or []), 4 if a["tipo"] == "linha" else 3)


def tempos(a, falas):
    """Segundo em que cada palavra de `na` é dita, na ordem: o elemento aparece na palavra que o nomeia (FALTAS_E_CORRECOES.md, 3)."""
    saida, k = [], 0
    for alvo in a.get("na") or []:
        while k < len(falas) and chave(falas[k]["p"]) != chave(alvo):
            k += 1
        if k == len(falas):
            return []
        saida.append(falas[k]["ini"])
        k += 1
    return saida


def _numero(n):
    return f"{n:,.0f}".replace(",", ".")


def desenhar(a, t0, t1, forma, por, solto, cores, limpo):
    """forma(cor, x, y, larg, alt, extra) desenha retângulo; por(ini, fim, estilo, y, texto, x, an, camada) escreve; solto(ini, fim, texto) põe o desenho."""
    branco, escuro, destaque = cores
    na = [max(t, t0) for t in a.get("_em") or []]
    meio, sai = (X0 + X1) // 2, "\\fad(150,150)"
    solto(t0, t1, forma(escuro, X0, TOPO, X1 - X0, ALTURA, "\\1a&H28&" + sai))
    if a["tipo"] == "versus":  # os dois lados entram de fora para dentro; o vencedor acende no fim
        metade, vira = (X1 - X0) // 2, t0 + (t1 - t0) * .55
        entra = na[:2] or [t0, t0 + .15]
        vira = na[2] if len(na) > 2 else vira
        for k, lado in enumerate(("esquerda", "direita")):
            x = X0 + metade * k + metade // 2
            nome, valor = (str(a[lado]).split("|") + [""])[:2]
            por(entra[k], t1, "Painel", TOPO + 90, f"{{\\fs46\\fscx60\\fscy60\\t(0,200,\\fscx100\\fscy100){sai}}}{limpo(nome).upper()}", x, 5, 4)
            vence = a.get("vence") == lado
            acende = int((vira - entra[k]) * 1000)
            por(entra[k], t1, "Painel", TOPO + 215, f"{{\\fs84{sai}" + (f"\\t({acende},{acende + 250},\\c{destaque}&\\fscx112\\fscy112)" if vence else "") + f"}}{limpo(valor).upper()}", x, 5, 4)
        solto(t0, t1, forma(destaque, meio - 3, TOPO + 40, 6, ALTURA - 80, "\\fscy0\\t(0,300,\\fscy100)" + sai))
    elif a["tipo"] == "barras":
        itens = a["itens"][:3]
        maior, passo = max(float(i["valor"]) for i in itens) or 1, ALTURA // len(itens)
        for k, i in enumerate(itens):
            y, ini = TOPO + passo * k + 18, na[k] if na else t0 + .5 * k
            por(ini, t1, "Painel", y + 22, f"{{\\fs40{sai}}}{limpo(i['nome']).upper()}", X0 + 30, 4, 4)
            larg = max(int((X1 - X0 - 260) * float(i["valor"]) / maior), 8)
            solto(ini, t1, forma(destaque if k == int(a.get("vence", 0)) else branco, X0 + 30, y + 50, larg, 34, "\\fscx0\\t(0,700,\\fscx100)" + sai))
            por(ini + .5, t1, "Painel", y + 66, f"{{\\fs50{sai}}}{limpo(i.get('texto') or _numero(float(i['valor'])))}", X0 + 50 + larg, 4, 4)
    elif a["tipo"] == "contador":  # o número corre até o valor dito
        de, ate, n = float(a["de"]), float(a["ate"]), 24
        corre = min(1.4, (t1 - t0) * .6)
        for k in range(n + 1):
            v = de + (ate - de) * (1 - (1 - k / n) ** 3)
            por(t0 + corre * k / n, t1 if k == n else t0 + corre * (k + 1) / n, "Numero", TOPO + 135, f"{limpo(a.get('antes', ''))}{str(round(v)) if a.get('ano') else _numero(v)}{limpo(a.get('depois', ''))}", meio, 5, 4)
        por(t0, t1, "Painel", TOPO + 270, f"{{\\fs48{sai}}}{limpo(a.get('texto', ''))}", meio, 5, 4)
    elif a["tipo"] == "desenho":  # passo a passo que se traça à mão, um quadro e uma seta por ideia
        ps = a["passos"][:3]
        vao, y = 70, TOPO + 60
        larg = (X1 - X0 - 60 - vao * (len(ps) - 1)) // len(ps)
        for k, texto in enumerate(ps):
            x, ini = X0 + 30 + (larg + vao) * k, na[k] if na else t0 + (t1 - t0) * .25 * k
            tinta = destaque if k == len(ps) - 1 else branco
            traco = f"m 6 4 b {larg // 3} -5 {larg * 2 // 3} 7 {larg - 4} 2 b {larg + 5} 60 {larg - 5} 130 {larg} 196 b {larg * 2 // 3} 205 {larg // 3} 192 4 200 b -5 130 7 70 6 4"
            risca = lambda d, px, l, ms, de: solto(ini, t1, f"{{\\an7\\pos({px},{y})\\1a&HFF&\\3c{tinta}&\\bord5\\shad0\\clip({px - 12},{y - 20},{px - 12},{y + 230})\\t({de},{de + ms},\\clip({px - 12},{y - 20},{px + l + 14},{y + 230}))\\fad(0,150)\\p1}}{d}{{\\p0}}")
            risca(traco, x, larg, 450, 200 if k else 0)
            if k:
                risca(f"m 0 100 l {vao - 22} 100 m {vao - 36} 84 l {vao - 20} 100 l {vao - 36} 116 l {vao - 20} 100", x - vao + 8, vao - 16, 200, 0)
            por(ini + .25, t1, "Painel", y + 100, f"{{\\fs{min(64, int(larg * 1.9 / max(len(str(texto)), 1)))}\\1c{tinta}&\\fscx60\\fscy60\\t(0,180,\\fscx100\\fscy100){sai}}}{limpo(texto).upper()}", x + larg // 2, 5, 4)
    else:  # linha do tempo que avança de marco em marco
        ms = a["marcos"][:4]
        larg, passo = X1 - X0 - 200, (t1 - t0) * .7 / max(len(ms) - 1, 1)
        solto(t0, t1, forma(branco, X0 + 100, TOPO + 150, larg, 8, "\\1a&H90&" + sai))
        solto(t0, t1, forma(destaque, X0 + 100, TOPO + 150, larg, 8, f"\\fscx0\\t(0,{int(passo * (len(ms) - 1) * 1000)},\\fscx100)" + sai))
        for k, m in enumerate(ms):
            x, ini = X0 + 100 + larg * k // max(len(ms) - 1, 1), na[k] if na else t0 + passo * k
            solto(ini, t1, forma(destaque, x - 14, TOPO + 140, 28, 28, sai))
            por(ini, t1, "Painel", TOPO + 85, f"{{\\fs60\\c{destaque}&{sai}}}{limpo(m['quando'])}", x, 5, 4)
            por(ini, t1, "Painel", TOPO + 235, f"{{\\fs38{sai}}}{limpo(m['texto'])}", x, 5, 4)


def fechadura(cor, fundo, x, y, extra=""):
    """O elemento fixo da casa: a fechadura do símbolo da conta. Fica junto do @ e gira a cada virada."""
    r, k = 34, 19
    disco = f"m 0 {-r} b {k} {-r} {r} {-k} {r} 0 b {r} {k} {k} {r} 0 {r} b {-k} {r} {-r} {k} {-r} 0 b {-r} {-k} {-k} {-r} 0 {-r}"
    furo = "m 0 -18 b 6 -18 11 -13 11 -7 b 11 -3 9 0 6 2 l 11 20 l -11 20 l -6 2 b -9 0 -11 -3 -11 -7 b -11 -13 -6 -18 0 -18"
    base = lambda c, d: f"{{\\an7\\pos({x},{y})\\org({x},{y})\\bord0\\shad0\\1c{c}&{extra}\\p1}}{d}{{\\p0}}"
    return base(cor, disco), base(fundo, furo)
