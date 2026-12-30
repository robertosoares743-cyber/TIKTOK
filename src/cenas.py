"""Cenas desenhadas: cada frase da narração vira uma cena que mostra o que ela diz (FALTAS_E_CORRECOES.md, 2 e 3; VISUAL.md, 1).

Uma cena é f(q, t, ev, par, dur, cor): q é o Quadro, t o segundo dentro da cena, ev o segundo em que cada palavra de `quando` é dita.
O ator é o Segredo, personagem fixo da @cortesecreto.br. Catálogo e uso em BIBLIOTECA_VISUAL.md."""
import math

from .desenho import (ACO, AZUL, BRANCO, LIMA, NOITE, OURO, QPS, ROSA, ROXO, TINTA, Quadro, arco, buraco, curva, elipse, letras, linhas, largura, lugar, mover, poli, ret, salta, treme, vai)

PAREDES = {"assistir": "14264F", "medidor": "3A1C5C", "caixa3d": "2B1D6B", "prova": "1C4B43", "sobrou": "571D4B", "balanca": "57391C", "legendas": "1A4C63", "ordem": "31215F", "pergunta": "1D3C6E"}  # cada cena no seu lugar: a mesma sala o vídeo inteiro cansa
tom = lambda c, f: "".join(f"{round(int(c[k:k + 2], 16) * f):02X}" for k in (0, 2, 4))


# ---------- personagem ----------
def segredo(q, t, x, y, e=1, olhar=(0, 0), choro=0, mao_e=(-190, 60), mao_d=(190, 60), testa=0, inclina=0, coracao=None, boca=1.0):
    """Ficha visual travada: cadeado dourado, arco de aço, moletom roxo, fechadura como boca. mao_*: onde está cada mão, a partir do peito."""
    respira = math.sin(t * 2.6) * 5
    base, cab = lugar(x, y, e), lugar(0, respira - 118, 1, inclina)
    for lado in (-1, 1):  # pernas e tênis
        q.traco([(lado * 58, 180), (lado * 62, 262)], 50, "2F2380", base, contorno=8)
        q.forma(ret(lado * 72 - 52, 252, 104, 46, 22), BRANCO, base, borda=8)
    q.forma(poli((-92, -60), (92, -60), (138, 190), (-138, 190)), ROXO, base, borda=8)
    q.forma(poli((-34, -60), (34, -60), (0, 6)), "4B32C9", base)
    if coracao is not None:  # enche de baixo para cima
        c = lambda e: [[("m", (0, 34 * e)), ("b", (-70 * e, -8 * e), (-36 * e, -52 * e), (0, -22 * e)), ("b", (36 * e, -52 * e), (70 * e, -8 * e), (0, 34 * e))]]
        pulsa = 1.5 + .1 * math.sin(t * 9) * coracao
        q.forma(c(pulsa), "3A2796", base, lugar(0, 78), borda=6)
        if coracao > .03:
            q.forma(c(pulsa * (.25 + .75 * coracao)), ROSA, base, lugar(0, 78))
    for lado, m in ((-1, mao_e), (1, mao_d)):
        ombro = (lado * 96, -18)
        cot = ((ombro[0] + m[0]) / 2 + lado * 46, (ombro[1] + m[1]) / 2 + 34)
        q.traco(curva(ombro, cot, m, 14), 44, ROXO, base, contorno=8)
        q.forma(elipse(*m, 31), OURO, base, borda=8)
    q.traco(arco(0, -118, 80, math.pi, 2 * math.pi, 20, ry=104), 36, ACO, base, cab, contorno=8)
    q.forma(ret(-142, -128, 284, 232, 58), OURO, base, cab, borda=9)
    q.forma(ret(-142, 40, 284, 64, 44), "F0A92B", base, cab, alfa=70)
    fala = 1 + .3 * abs(math.sin(t * 13)) if q.fala else 1  # a boca só mexe enquanto a narração fala
    q.forma(buraco(0, 52, .62 * boca * fala), TINTA, base, cab)
    pisca = .08 if (t % 3.1) > 2.98 else 1
    for lado in (-1, 1):
        q.forma(elipse(lado * 62, -30, 45, 50 * pisca), BRANCO, base, cab, borda=7)
        if pisca == 1:
            px, py = lado * 62 + olhar[0] * 20, -30 + olhar[1] * 24
            q.forma(elipse(px, py, 23), TINTA, base, cab)
            q.forma(elipse(px + 8, py - 9, 8), BRANCO, base, cab)
        if choro > 0:  # água que junta e escorre
            q.forma(elipse(lado * 62, 10, 40 * min(choro, 1), 13 * min(choro, 1)), AZUL, base, cab)
            for k in range(3):
                f = (t * 1.1 + k / 3 + (lado > 0) * .17) % 1
                if choro > .5 + k * .15:
                    gy, g = 14 + f * 150, 1 - .5 * f
                    q.forma([[("m", (lado * 78, gy - 26 * g)), ("b", (lado * 78 + 20 * g, gy + 4 * g), (lado * 78 + 16 * g, gy + 24 * g), (lado * 78, gy + 24 * g)),
                              ("b", (lado * 78 - 16 * g, gy + 24 * g), (lado * 78 - 20 * g, gy + 4 * g), (lado * 78, gy - 26 * g))]], AZUL, base, cab, borda=4)
        q.traco([(lado * 98, -98 + testa * 16), (lado * 34, -98 - testa * 16)], 13, TINTA, base, cab, contorno=0)


# ---------- objetos ----------
def quarto(q, t, luz=AZUL, piso=1230, onde="caixa3d"):
    """Fundo em camadas: a parede anda menos que a frente."""
    PAREDE = PAREDES[onde]
    CHAO, SOMBRA = tom(PAREDE, .48), tom(PAREDE, .8)
    q.forma(ret(-400, -400, 1880, 2800), NOITE, prof=0)
    q.forma(ret(-400, -400, 1880, piso + 400), PAREDE, prof=.3)
    for k in range(5):
        q.forma(ret(-60 + k * 270, -400, 118, piso + 400), SOMBRA, prof=.3, alfa=110)
    q.forma(elipse(540, 560, 620, 560), luz, prof=.4, alfa=212 + 8 * math.sin(t * 3), desfoque=60)
    q.forma(ret(-400, piso, 1880, 1400), CHAO, prof=.7)


def campo(q, t, L, w=900, h=500):
    """A cena do jogo, em desenho nosso: duas silhuetas frente a frente num campo de flores."""
    x0, y0 = -w / 2, -h / 2
    q.forma(ret(x0, y0, w, h, 18), "31407F", *L)
    q.forma(ret(x0, y0 + h * .3, w, h * .4), "7E5C9E", *L, alfa=60)
    q.forma(ret(x0, y0 + h * .48, w, h * .22), "FF9E7A", *L, alfa=70)
    q.forma(elipse(w * .24, -h * .16, h * .13), "FFE9B8", *L)
    q.forma(poli((x0, h * .16), (x0 + w * .3, h * .04), (x0 + w * .55, h * .14), (x0 + w * .8, h * .02), (x0 + w, h * .12), (x0 + w, h * .3), (x0, h * .3)), "4B3B78", *L)
    q.forma(ret(x0, h * .2, w, h * .3, 18), "E9E3F5", *L)
    for k in range(26):  # flores ao vento
        fx, fy = x0 + 26 + (k * 137) % (w - 52), h * .22 + (k * 53) % (h * .24)
        q.forma(elipse(fx + 5 * math.sin(t * 2 + k), fy, 9, 7), BRANCO if k % 3 else "FFD9E4", *L)
    for lado in (-1, 1):
        s = lado * w * .15
        q.forma(ret(s - 20, h * -.02, 40, h * .2, 14), TINTA, *L)
        q.forma(elipse(s, -h * .07, h * .05), TINTA, *L)
        q.traco([(s - lado * 6, h * .02), (s - lado * w * .06, h * .05 + 3 * math.sin(t * 2))], 14, TINTA, *L, contorno=0)
        q.traco([(s - 9, h * .15), (s - 14, h * .3)], 16, TINTA, *L, contorno=0)
        q.traco([(s + 9, h * .15), (s + 14, h * .3)], 16, TINTA, *L, contorno=0)
    for k in range(9):  # pétalas
        f = (t * .22 + k * .137) % 1
        q.forma(elipse(x0 + w * f, y0 + h * (.2 + .5 * ((k * .37) % 1)) + 18 * math.sin(t * 2 + k * 2), 8, 5), BRANCO, *L, alfa=40)


def legendinha(q, t, L, texto, y, cor=BRANCO, w=760):
    """A faixa de legenda da tela. Só texto que se lê: frase embaralhada saiu por ordem do Matheus em 29/12/2026."""
    q.forma(ret(-w / 2, y - 40, w, 80, 16), TINTA, *L, alfa=50)
    alt = min(50, 50 * (w - 50) / max(largura(texto, 50), 1))
    q.texto(texto, alt, cor, *L, lugar(0, y))


def tv(q, t, L, dentro, w=900, h=500):
    q.forma(ret(-w / 2 - 26, -h / 2 - 26, w + 52, h + 52, 40), "0B0620", *L, borda=8, cor_borda="4A3AA8")
    dentro(q, t, L)
    q.forma(poli((-w / 2 + 40, -h / 2), (-w / 2 + 190, -h / 2), (-w / 2 + 20, h / 2), (-w / 2, h / 2), (-w / 2, -h / 2 + 90)), BRANCO, *L, alfa=226)


def interroga(q, t, a, x, y, alt=190, cor=OURO, s="?"):
    e = salta(t, a)
    if e > 0:
        q.texto(s, alt, cor, lugar(x, y + 8 * math.sin(t * 4), e, 6 * math.sin(t * 3)), borda=10)


# ---------- cenas ----------
def assistir(q, t, ev, par, dur, cor):
    """O Segredo diante da tela. quando: a palavra do choro e, se houver, a da legenda. legenda: certa mostra a frase. volta: true mostra a cena repetindo."""
    quarto(q, t, onde="assistir")
    if par.get("volta"):  # aqui a volta é dita antes do choro
        ev = ev[1:2] + ev[:1]
    chora = vai(t, ev[0], .5) if ev else 0
    vira = ev[1] if len(ev) > 1 else 1e9
    L = (lugar(540, 560),)
    tv(q, t, L, campo)
    if par.get("legenda") == "certa" and t >= vira:
        f, frase = vai(t, vira, .7), par.get("frase", "AGORA FEZ SENTIDO")
        legendinha(q, t, L, frase[:max(1, round(len(frase) * f))], 190, OURO)
    if par.get("volta"):  # a mesma cena, de novo
        g = -360 * vai(t, ev[1] if len(ev) > 1 else 0, .8) - 50 * t
        V = lugar(540, 540, .8 * salta(t, .1), g)
        q.forma(elipse(0, 0, 92), TINTA, V)
        q.traco(arco(0, 0, 56, 0, 4.9), 20, cor, V, contorno=0)
        q.forma(poli((30, -4), (86, -4), (58, -52)), cor, V)
    if not par.get("volta") and par.get("legenda") != "certa":
        interroga(q, t, vira, 810, 960, 170)
        interroga(q, t, vira + .15, 270, 960, 170, ROSA)
    q.forma(elipse(540, 1412, 200, 24), TINTA, alfa=110)
    m = (-70, -16 - 24 * chora) if chora > .5 else (-150, 118)
    segredo(q, t, 540, 1140, .92, olhar=(0, -.9), choro=chora * 1.2, testa=chora, mao_e=m, mao_d=(150, 118), inclina=2 * math.sin(t * 1.3))


def medidor(q, t, ev, par, dur, cor):
    """Verdade ou exagero: o ponteiro anda até o lado dito. quando: a palavra que decide. alvo: esquerda | direita."""
    quarto(q, t, cor, onde="medidor")
    lados = par.get("alvo") or "direita"  # um lado por palavra de `quando`; a última decide
    lados = lados if isinstance(lados, list) else [lados]
    k = max((n for n, x in enumerate(ev) if t >= x), default=0)
    a, alvo, antes = ev[k] if ev else .3, -1 if lados[min(k, len(lados) - 1)] == "esquerda" else 1, lados[min(k, len(lados)) - 1] if k else par.get("de")
    x, y, r = 540, 860, 400
    for k, c in enumerate((ROSA, "FF9A5C", "FFC93C", "D3DE3F", LIMA)):
        p, z = math.pi * (1 + k / 5) + .02, math.pi * (1 + (k + 1) / 5) - .02
        aceso = (alvo < 0 and k == 0 or alvo > 0 and k == 4) and t > a + .3
        q.forma(poli(*arco(x, y, r + 18 * aceso, p, z, 12), *arco(x, y, 250, z, p, 12)), c, borda=8, alfa=0 if aceso or t < a + .3 else 120)
    de = 0 if not antes else (-1 if antes == "esquerda" else 1) * 68
    g = de + 7 * math.sin(t * 5) * (1 - vai(t, a, .2)) + (alvo * 68 - de) * salta(t, a, .55) + treme(t, a + .5, 5)
    q.forma(poli((-22, 0), (22, 0), (7, -345), (-7, -345)), BRANCO, lugar(x, y, 1, g), borda=9)
    q.forma(elipse(x, y, 52), OURO, borda=9)
    for lado, nome, c in ((-1, par.get("esquerda", "EXAGERO"), ROSA), (1, par.get("direita", "VERDADE"), LIMA)):
        eleito = lado == alvo
        e = 1 + .35 * salta(t, a + .3, .35) * eleito
        q.texto(str(nome).upper(), 76, c if eleito or t < a + .3 else "8C82B8", lugar(540 + lado * (262 - 20 * (e - 1)), 330 - 10 * (e - 1), e), borda=9)
    segredo(q, t, 540, 1190, .8, olhar=(g / 70, -.8), mao_e=(-170, 20), mao_d=(170, 20) if t < a else (170, 20 - 130 * salta(t, a + .3)), testa=.4 * (alvo < 0))


def caixa3d(q, t, ev, par, dur, cor):
    """Objeto que gira em 3D de verdade, com perspectiva: caixa de jogo, livro, produto. quando: a palavra que o apresenta. linhas: o que vai na frente."""
    quarto(q, t, cor, onde="caixa3d")
    a = ev[0] if ev else .2
    if t < a - .1:  # antes de dizer qual, a dúvida ocupa o lugar do objeto
        interroga(q, t, .15, 540, 640, 430 + 24 * math.sin(t * 6), cor)
    e = salta(t, max(a - .25, 0), .5)
    if e > 0:
        g, w, h, p = math.radians(-32 + 26 * math.sin(t * 1.1) + 300 * (1 - vai(t, max(a - .25, 0), .7))), 250, 340, 46
        inc = math.radians(-7)

        def proj(x, y, z):
            X, Z = x * math.cos(g) + z * math.sin(g), -x * math.sin(g) + z * math.cos(g)
            Y, Z = y * math.cos(inc) - Z * math.sin(inc), y * math.sin(inc) + Z * math.cos(inc)
            f = 1500 / (1500 + Z)
            return 540 + X * f * e, 690 + Y * f * e + 10 * math.sin(t * 2)
        q.forma(elipse(540, 1120, 260 * e, 30), TINTA, alfa=120)
        faces = [("fundo", (0, 0, 1), "1B1050"), ("esq", (-1, 0, 0), "4B32C9"), ("dir", (1, 0, 0), "4B32C9"), ("topo", (0, -1, 0), "8C74FF"), ("frente", (0, 0, -1), ROXO)]
        cantos = {"fundo": ((-w, -h, p), (w, -h, p), (w, h, p), (-w, h, p)), "frente": ((-w, -h, -p), (w, -h, -p), (w, h, -p), (-w, h, -p)), "esq": ((-w, -h, -p), (-w, -h, p), (-w, h, p), (-w, h, -p)),
                  "dir": ((w, -h, -p), (w, -h, p), (w, h, p), (w, h, -p)), "topo": ((-w, -h, -p), (w, -h, -p), (w, -h, p), (-w, -h, p))}

        def visivel(c):
            (x0, y0), (x1, y1), (x2, y2) = [proj(*v) for v in c[:3]]
            return (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)
        for nome, _, c in faces:
            v = visivel(cantos[nome])
            if (v > 0) == (nome in ("frente", "dir")):
                q.forma(poli(*(proj(*v) for v in cantos[nome])), c, borda=8)
        if visivel(cantos["frente"]) > 0:  # a arte da frente acompanha o giro
            cola = lambda pt: proj(pt[0], pt[1], -p - 1)
            q.forma(ret(-w + 24, -h + 24, 2 * w - 48, 2 * h - 48, 12), "FFB45E", cola)
            q.forma(elipse(0, -70, 128), "FFE9B8", cola)
            q.forma(poli((-w + 24, 90), (-90, 20), (30, 80), (130, 10), (w - 24, 70), (w - 24, h - 24), (-w + 24, h - 24)), "2B1D6B", cola)
            q.forma(ret(-20, -90, 40, 150, 14), TINTA, cola)
            q.forma(elipse(0, -118, 30), TINTA, cola)
            for k, s in enumerate(par.get("linhas") or []):
                q.texto(str(s).upper(), min(84, 84 * (2 * w - 90) / largura(str(s).upper(), 84)), BRANCO if k else OURO, cola, lugar(0, 160 + 96 * k), borda=6)
    segredo(q, t, 540, 1240, .62, olhar=(.2 * math.sin(t * 2), -1), mao_e=(-190, -70), mao_d=(190, -70))


def prova(q, t, ev, par, dur, cor):
    """Papel que chega e é descartado. quando: a palavra que traz o papel e a que o risca. titulo: a matéria ou o documento."""
    quarto(q, t, ROSA, onde="prova")
    a, z = (ev + [1e9, 1e9])[:2]
    a = max(a - .3, 0)
    cai = vai(t, z + .55, .6)
    P = lugar(540 + 60 * cai, 1500 - 815 * salta(t, a, .5) + 1200 * cai * cai, 1, -4 + 40 * cai + treme(t, z, 5))
    segredo(q, t, 540, 1160, .85, olhar=(0, -.7 + .9 * cai), mao_e=(-190, -40), mao_d=(190, -40), testa=-.5)
    q.forma(ret(-290, -330, 580, 660, 16), BRANCO, P, borda=9)
    q.texto(str(par.get("titulo", "PROVA")).upper(), 92, TINTA, P, lugar(-60, -240))
    for k in range(5):
        q.forma(ret(-240, -130 + 80 * k, 480 - (k * 97) % 190, 20, 10), "C9BFE6", P)
    q.traco(arco(200, -240, 60, 0, 6.28 * vai(t, a + .3, .3)), 11, ROSA, P, contorno=0)
    if t > a + .5:
        q.texto(str(par.get("nota", "?")), 74, ROSA, P, lugar(200, -240))
    for k, (u, v) in enumerate((((-250, -280), (250, 280)), ((250, -280), (-250, 280)))):
        f = vai(t, z + .14 * k, .14)
        if f > 0:
            q.traco([u, (u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f)], 48, ROSA, P, contorno=9)


def _icone(q, nome, t, *L):
    if nome == "nota":
        q.traco([(-28, 40), (-28, -52), (46, -70), (46, 22)], 15, BRANCO, *L)
        q.forma(elipse(-46, 42, 27, 20), BRANCO, *L, borda=7)
        q.forma(elipse(28, 24, 27, 20), BRANCO, *L, borda=7)
    elif nome == "silencio":
        q.forma(poli((-62, -24), (-28, -24), (14, -62), (14, 62), (-28, 24), (-62, 24)), BRANCO, *L, borda=7)
        q.traco([(36, -26), (80, 26)], 14, ROSA, *L)
        q.traco([(80, -26), (36, 26)], 14, ROSA, *L)
    elif nome == "rosto":
        q.forma(elipse(0, 0, 66, 74), "FFD2A8", *L, borda=7)
        for s in (-1, 1):
            q.forma(elipse(s * 25, -8, 8, 11), TINTA, *L)
            q.traco([(s * 40, -30), (s * 14, -38)], 7, TINTA, *L, contorno=0)
        q.traco(arco(0, 52, 24, math.pi * 1.15, math.pi * 1.85), 7, TINTA, *L, contorno=0)
        q.forma(elipse(30, 20 + 14 * (t % 1), 7, 11), AZUL, *L)


def sobrou(q, t, ev, par, dur, cor):
    """O que chega inteiro enche o coração; o que chega quebrado cai. quando: balão, quebra, um por ícone e a palavra que completa. balao: o nome do que se quebra."""
    quarto(q, t, ROSA, onde="sobrou")
    icones = par.get("icones") or ["nota", "silencio", "rosto"]
    ev = ev + [1e9] * (3 + len(icones) - len(ev))
    a, quebra, chegam, tudo = ev[0], ev[1], ev[2:2 + len(icones)], ev[2 + len(icones)]
    cheio = sum(.27 * vai(t, x + .35, .3) for x in chegam) + .2 * vai(t, tudo, .3)
    nome = str(par.get("balao", "DIÁLOGO")).upper()
    e = salta(t, max(a - .1, 0))
    if t < a - .1:  # pensamento que se forma até a primeira resposta
        for k, (x, y, r) in enumerate(((650, 830, 22), (690, 760, 34), (540, 480, 0))):
            s = salta(t, .12 + .12 * k)
            if r:
                q.forma(elipse(x, y, r * s), BRANCO, borda=8)
            elif s > 0:
                for borda in (9, 0):
                    for dx, dy, rr in ((-150, 20, 100), (0, -30, 140), (150, 10, 110), (60, 60, 110), (-70, 60, 105)):
                        q.forma(elipse(x + dx * s, y + dy * s, rr * s), BRANCO, borda=borda)
                for j in range(3):
                    q.forma(elipse(x - 90 + 90 * j, y + 10 - 20 * max(math.sin(t * 6 - j * .8), 0), 26 * s), ROXO)
    if e > 0 and t < quebra:
        B = lugar(540, 440, e, 2 * math.sin(t * 3))
        q.forma(ret(-300, -120, 600, 220, 60), BRANCO, B, borda=9)
        q.forma(poli((-40, 90), (50, 90), (-10, 170)), BRANCO, B, borda=9)
        q.forma(ret(-280, 60, 560, 38), BRANCO, B)
        q.texto(nome, 120, TINTA, B, lugar(0, -8))
    elif t >= quebra:  # cacos com as letras
        u = t - quebra
        for k, ch in enumerate(nome):
            vx, x0 = (k - len(nome) / 2 + .5) * 150, (k - len(nome) / 2 + .5) * 74
            y = 440 - 330 * u + 1500 * u * u
            if y < 2100:
                C = lugar(540 + x0 + vx * u, y, 1, (k * 71 % 90 - 45) * u * 5)
                q.forma(poli((-46, -70), (30, -84), (56, 10), (20, 78), (-52, 50)), BRANCO, C, borda=8)
                q.texto(ch, 96, TINTA, C)
    peito = (540, 1080)
    for k, (nome_i, x) in enumerate(zip(icones, chegam)):
        e = salta(t, max(x - .1, 0))
        if e <= 0:
            continue
        ang = math.pi * (1.22 + .56 * k / max(len(icones) - 1, 1))
        ox, oy = 540 + 420 * math.cos(ang), 860 + 430 * math.sin(ang) + 10 * math.sin(t * 3 + k)
        f = vai(t, x + .1, .3)
        q.traco(curva((ox, oy + 90), ((ox + 540) / 2, 760), (540 + (ox - 540) * .22, 840), 14)[:max(2, round(15 * f))], 12, ROSA, contorno=0, alfa=70)
        q.forma(elipse(ox, oy, 104 * e), ROXO, borda=9)
        _icone(q, nome_i, t, lugar(ox, oy, e))
    if tudo < 1e8 and t > tudo:
        for k in range(10):
            g = 2 * math.pi * k / 10 + t
            r = 230 + 60 * vai(t, tudo, .3)
            q.traco([(peito[0] + r * math.cos(g), peito[1] + r * math.sin(g)), (peito[0] + (r + 60) * math.cos(g), peito[1] + (r + 60) * math.sin(g))], 14, OURO, contorno=0, alfa=60)
    segredo(q, t, 540, 1090, 1.0, olhar=(.5 * math.sin(t * 2), -.8), choro=vai(t, tudo, .4), testa=.6, mao_e=(-176, 110), mao_d=(176, 110), coracao=cheio)


def porta(q, t, ev, par, dur, cor):
    """A fechadura da casa como filtro: um lado bate e fica de fora, o outro passa. quando: quem fica, 'fora', quem passa e a palavra em que entra."""
    a, bate, b, passa = (ev + [1e9] * 4)[:4]
    luz = vai(t, passa, .4)
    q.forma(ret(-400, -400, 1880, 2800), "3A2380", prof=.4)
    for k in range(4):
        q.forma(ret(90 + 236 * k, 40, 200, 1500, 20), "31206F", prof=.5)
    fx, fy = 540, 640
    q.forma(buraco(fx, fy, 6.6), OURO, borda=14)
    q.forma(buraco(fx, fy, 5.4), "05030F")
    if luz > 0:
        q.forma(buraco(fx, fy, 5.4), "FFE9B8", alfa=255 - 235 * luz)
        q.forma(elipse(fx, fy + 40, 330), "FFE9B8", alfa=255 - 70 * luz, desfoque=70)
    nome = str(par.get("fora", "IDIOMA")).upper()
    if t > a - .15:  # a placa vem, bate e cai
        vem, u = vai(t, max(a - .15, 0), .35), max(t - bate, 0)
        x = -300 + (fx - 330 + 300) * vem + (40 * math.sin(min(u * 14, math.pi)) - 260 * u if u else 0)
        y = fy - 40 + 1500 * u * u
        if y < 2100:
            C = lugar(x, y, 1, -8 - 160 * u)
            w = largura(nome, 104) + 70
            q.forma(ret(-w / 2, -84, w, 168, 24), ROSA, C, borda=10)
            q.texto(nome, 104, BRANCO, C, borda=6)
    if t > b - .15:  # a cena chega inteira, encolhe e atravessa
        vem, entra = salta(t, max(b - .15, 0), .45), vai(t, passa, .5)
        e = .56 * vem * (1 - .8 * entra)
        if entra < .98:
            C = lugar(fx + 250 * (1 - entra), fy - 20 + 260 * (1 - entra), e, 6 * (1 - entra))
            q.forma(ret(-486, -286, 972, 572, 30), BRANCO, C, borda=9)
            campo(q, t, (C,))
    segredo(q, t, 540, 1240, .64, olhar=(-.7 if t < b - .15 else .7 * (1 - luz), -.9), mao_e=(-190, -30 - 60 * luz), mao_d=(190, -30 - 60 * luz), testa=.3)
    if luz > 0:
        for x in (270, 810):
            interroga(q, t, passa + .2, x, 1180, 200, OURO, "!")


def balanca(q, t, ev, par, dur, cor):
    """Dois pesos na balança. quando: a palavra em que o lado direito desce. esquerda, direita: os nomes."""
    quarto(q, t, OURO, onde="balanca")
    a = ev[0] if ev else .5
    g = -7 + 2 * math.sin(t * 3) * (1 - vai(t, a, .2)) + 24 * salta(t, a, .6)
    cx, cy = 540, 470 + treme(t, a + .2, 12)
    q.traco([(cx, cy), (cx, 1000)], 34, OURO)
    q.forma(ret(cx - 170, 985, 340, 50, 20), OURO, borda=9)
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
    pontas = [(cx - 330 * c, cy - 330 * s), (cx + 330 * c, cy + 330 * s)]
    q.traco(pontas, 30, OURO)
    q.forma(elipse(cx, cy, 44), BRANCO, borda=9)
    for k, ((x, y), nome) in enumerate(zip(pontas, (par.get("esquerda", "FRASE"), par.get("direita", "CENA")))):
        for d in (-120, 120):
            q.traco([(x, y), (x + d, y + 230)], 8, ACO, contorno=0)
        q.forma([[("m", (x - 160, y + 230)), ("l", (x + 160, y + 230)), ("b", (x + 130, y + 310), (x - 130, y + 310), (x - 160, y + 230))]], ACO, borda=9)
        if k:
            C = lugar(x, y + 142, .29)
            q.forma(ret(-486, -286, 972, 572, 30), BRANCO, C, borda=9)
            campo(q, t, (C,))
        else:
            q.forma(ret(x - 92, y + 172, 184, 58, 14), BRANCO, borda=8)
            for m in (0, 1):
                q.forma(ret(x - 70, y + 186 + 18 * m, 140 - 50 * m, 9, 4), "A79BD0")
        q.texto(str(nome).upper(), 66, OURO if k else BRANCO, lugar(x, y + 358, 1 + .3 * k * salta(t, a, .4)), borda=8)
    segredo(q, t, 540, 1240, .6, olhar=(.9 * vai(t, a, .3), -.7), choro=vai(t, a + .3, .4), testa=.8, mao_e=(-150, 110), mao_d=(150, 110))


def legendas(q, t, ev, par, dur, cor):
    """Chave que liga e acende a legenda em todas as telas. quando: a palavra que liga e a que espalha."""
    quarto(q, t, cor, onde="legendas")
    a, b = (ev + [1e9, 1e9])[:2]
    lig = vai(t, a, .22)
    nome = str(par.get("titulo", "LEGENDA")).upper()
    w = largura(nome, 84)  # título e chave formam um grupo só, no meio
    esq = 540 - (w + 50 + 300) / 2
    q.texto(nome, 84, BRANCO, lugar(esq + w / 2, 330), borda=9)
    q.forma(ret(esq + w + 50, 260, 300, 140, 70), LIMA if lig > .5 else "6A6090", borda=10)
    q.forma(elipse(esq + w + 120 + 160 * lig, 330, 54), BRANCO, borda=9)
    for k in range(6):
        x, y = 220 + 320 * (k % 3), 590 + 260 * (k // 3)
        C = lugar(x, y, salta(t, .06 * k, .4))
        q.forma(ret(-140, -100, 280, 200, 22), "0B0620", C, borda=8, cor_borda="4A3AA8")
        q.forma(ret(-124, -84, 248, 168, 12), ("31407F", "7E5C9E", "2F6E78", "8A4B62", "3F7A4E", "9A6A34")[k], C)
        q.forma(elipse(-50 + 20 * math.sin(t * 2 + k), -16, 30), ("FFE9B8", OURO, BRANCO, ROSA, LIMA, "FFD2A8")[k], C)
        q.forma(poli((-124, 50), (-30, -10), (40, 40), (124, -20), (124, 84), (-124, 84)), TINTA, C, alfa=110)
        f = vai(t, (a if k == 1 else b + .07 * k), .25)
        if f > 0:
            q.forma(ret(-104 * f, 40, 208 * f, 34, 9), OURO, C, borda=5)
            q.forma(ret(-84 * f, 53, 168 * f, 8, 4), TINTA, C)
    segredo(q, t, 540, 1190, .72, olhar=(.4, -.9), mao_e=(-170, 60), mao_d=(190, 40 - 190 * lig), boca=1 + .3 * lig)


def ordem(q, t, ev, par, dur, cor):
    """O que vem primeiro, depois e por último. quando: a palavra de cada passo. passos: os nomes, na mesma ordem."""
    quarto(q, t, cor, onde="ordem")
    nomes = [str(x).upper() for x in par.get("passos") or ["CENA", "CHORO", "FRASE"]]
    for k, (nome, a) in enumerate(zip(nomes, ev)):
        e = salta(t, max(a - .12, 0), .4)
        if e <= 0:
            continue
        atual = k == max(n for n, x in enumerate(ev) if t >= x - .12)
        C = lugar(540, 400 + 200 * k, e * (1.06 if atual else .92), 1.5 * math.sin(t * 2 + k))
        q.forma(ret(-330, -82, 660, 164, 36), (OURO, AZUL, BRANCO)[k % 3], C, borda=10, alfa=0 if atual else 70)
        q.forma(elipse(-236, 0, 58), TINTA, C)
        q.texto(str(k + 1), 66, BRANCO, C, lugar(-236, 0))
        q.texto(nome, min(92, 92 * 400 / max(largura(nome, 92), 1)), TINTA, C, lugar(60, 0))
    n = sum(t >= x for x in ev)
    segredo(q, t, 540, 1200, .74, olhar=(0, -.95 + .2 * n), choro=vai(t, ev[1], .4) if len(ev) > 1 and "CHORO" in nomes[1] else 0, testa=.5, mao_e=(-190, 40 - 30 * n), mao_d=(190, 40 - 30 * n))


def pergunta(q, t, ev, par, dur, cor):
    """O Segredo olha para quem assiste e aponta. quando: a palavra que chama a pessoa e a que abre o balão."""
    quarto(q, t, cor, onde="pergunta")
    a, b = (ev + [1e9, 1e9])[:2]
    p = vai(t, a, .25)
    q.forma(elipse(540, 640, 460 + 20 * math.sin(t * 2)), cor, alfa=200)
    segredo(q, t, 540, 960, 1.18, olhar=(0, .1), mao_e=(-180, 110), mao_d=(150 - 150 * p, 110 - 60 * p), testa=.2, inclina=5 * math.sin(t * 1.6), boca=1 + .25 * abs(math.sin(t * 7)))
    if p > 0:  # a mão cresce na direção da tela
        q.forma(elipse(540, 1050, 54 + 26 * p), OURO, borda=10)
        q.forma(elipse(540, 1050, 30 + 12 * p), "F0A92B", borda=6)
    ops = [str(x).upper() for x in par.get("opcoes") or []]
    for k, (nome, a) in enumerate(zip(ops, ev[1:])):  # as duas respostas possíveis, uma de cada lado do meio
        e = salta(t, max(a - .1, 0))
        if e > 0:
            C = lugar(540 + (-215 if k == 0 else 215), 410, e * (1 + .04 * math.sin(t * 5 + 3 * k)), -4 if k == 0 else 4)
            q.forma(ret(-185, -90, 370, 180, 40), (OURO, BRANCO)[k], C, borda=10)
            q.texto(nome, min(96, 96 * 300 / max(largura(nome, 96), 1)), TINTA, C)
    e = salta(t, max(b - .1, 0)) if not ops else 0
    if e > 0:
        B = lugar(540, 400, e, 3 * math.sin(t * 2))
        q.forma(ret(-160, -92, 320, 170, 60), BRANCO, B, borda=10)
        q.forma(poli((-44, 66), (44, 66), (0, 136)), BRANCO, B, borda=10)
        q.forma(ret(-130, 30, 260, 44), BRANCO, B)
        for k in range(3):
            q.forma(elipse(-70 + 70 * k, -8 - 16 * max(math.sin(t * 6 - k * .8), 0), 21), ROXO, B)


ESTILO = ("[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
          "Style: Cena,Anton,20,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
MARCAS = {"assistir": (1, 2), "medidor": (1, 3), "caixa3d": (1, 1), "prova": (2, 2), "sobrou": (4, 7), "porta": (4, 4), "balanca": (1, 1), "legendas": (2, 2), "ordem": (2, 3), "pergunta": (2, 3)}  # quantas palavras cada cena espera em quando
CENAS = {f.__name__: f for f in (assistir, medidor, caixa3d, prova, sobrou, porta, balanca, legendas, ordem, pergunta)}
PASSAGEM = .32  # a fechadura se abre e revela a cena seguinte


def quadro(nome, t, ev, par, dur, cor, abre=None, fala=False):
    """Um instante de uma cena. abre: 0 a 1, o quanto a fechadura de entrada já abriu."""
    recorte = ""
    if abre is not None and abre < 1:
        e = .3 + 46 * abre ** 2.2
        n = lambda p: f"{round(p[0])} {round(p[1])}"
        recorte = "\\clip(" + " ".join(f"{o[0]} {n(o[1])}" for o in buraco(540, 700, e)[0]) + ")"
    q = Quadro((540 + 6 * math.sin(t * .7), 800, 1.0 + .07 * min(t / max(dur, 1), 1)), recorte)
    q.fala = fala
    CENAS[nome](q, t, list(ev), par, dur, cor)
    return q


def eventos(roteiro, cor, falas=()):
    """roteiro: [(nome, início, fim, tempos absolutos, parâmetros)]. Devolve os eventos ASS, com a passagem de uma cena para a outra."""
    saida, falando = [], lambda t: any(w["ini"] <= t < w["fim"] for w in falas)
    for nome, a, z, ev, par in roteiro:
        n0, n1 = round(a * QPS), round((z + (PASSAGEM if z != roteiro[-1][2] and any(abs(r[1] - z) < .01 for r in roteiro) else 0)) * QPS)
        qs = [(k / QPS, (k + 1) / QPS, quadro(nome, k / QPS - a, [x - a for x in ev], par, z - a, cor, (k / QPS - a + 1 / QPS) / PASSAGEM, falando(k / QPS))) for k in range(n0, n1)]
        saida.append(linhas(qs))
    prontos = []
    for k, bloco in enumerate(saida):  # a cena que entra fica por cima da que sai
        for l in bloco:
            cam, resto = l[10:].split(",", 1)
            prontos.append(f"Dialogue: {int(cam) + 1000 * k},{resto}")
    return prontos
