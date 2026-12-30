"""Motor de desenho próprio: cada quadro é calculado em código e vira vetor (ASS), que o ffmpeg pinta sem programa novo.

Nasce do FALTAS_E_CORRECOES.md e do NUNCA_ESTATICO.md (29/12/2026): animação construída quadro a quadro, com personagem fixo.
Um caminho é uma lista de contornos; um contorno é [("m", p), ("l", p), ("b", p1, p2, p3)...]. As letras também são caminho, então giram em 3D."""
import functools
import math
import struct
from pathlib import Path

LETRA = Path(__file__).parent / "letras" / "Anton-Regular.ttf"
PALCO = .86
QPS = 30  # quadros desenhados por segundo
TINTA, BRANCO, OURO, ACO, ROXO, NOITE, AZUL, ROSA, LIMA = "0E0826", "FFF6E9", "FFC93C", "C9CEE8", "6C4DFF", "1A1145", "55B8FF", "FF5C74", "B6F23C"


# ---------- tempo ----------
def vai(t, a, d=.35):
    """0 a 1 entre a e a+d, suave."""
    x = min(max((t - a) / d, 0), 1)
    return x * x * (3 - 2 * x)


def salta(t, a, d=.4):
    """Entra passando um pouco do ponto e volta: peso na chegada."""
    x = min(max((t - a) / d, 0), 1)
    return 0 if x == 0 else 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2


def treme(t, a, forca=14, d=.5):
    x = t - a
    return forca * math.exp(-6 * x) * math.sin(x * 55) if 0 <= x < d else 0


# ---------- formas ----------
def poli(*ps):
    return [[("m", ps[0])] + [("l", p) for p in ps[1:]]]


def elipse(x, y, rx, ry=None):
    ry = rx if ry is None else ry
    a, b = rx * .5523, ry * .5523
    return [[("m", (x, y - ry)), ("b", (x + a, y - ry), (x + rx, y - b), (x + rx, y)), ("b", (x + rx, y + b), (x + a, y + ry), (x, y + ry)),
             ("b", (x - a, y + ry), (x - rx, y + b), (x - rx, y)), ("b", (x - rx, y - b), (x - a, y - ry), (x, y - ry))]]


def ret(x, y, w, h, r=0):
    r = min(r, w / 2, h / 2)
    if r <= 0:
        return poli((x, y), (x + w, y), (x + w, y + h), (x, y + h))
    k = r * .45
    return [[("m", (x + r, y)), ("l", (x + w - r, y)), ("b", (x + w - k, y), (x + w, y + k), (x + w, y + r)), ("l", (x + w, y + h - r)),
             ("b", (x + w, y + h - k), (x + w - k, y + h), (x + w - r, y + h)), ("l", (x + r, y + h)), ("b", (x + k, y + h), (x, y + h - k), (x, y + h - r)),
             ("l", (x, y + r)), ("b", (x, y + k), (x + k, y), (x + r, y))]]


def curva(p0, p1, p2, n=10):
    return [tuple((1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c for a, b, c in zip(p0, p1, p2)) for u in (k / n for k in range(n + 1))]


def arco(x, y, r, a0, a1, n=24, ry=None):
    return [(x + r * math.cos(a0 + (a1 - a0) * k / n), y + (ry or r) * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


def buraco(x, y, e=1):
    """A fechadura: círculo e saia."""
    r = 30 * e
    a = [(x + r * math.cos(v), y - 14 * e + r * math.sin(v)) for v in (math.radians(140 + 260 * k / 20) for k in range(21))]
    return poli(*a, (x + 34 * e, y + 58 * e), (x - 34 * e, y + 58 * e))


def lugar(x=0, y=0, e=1, gira=0, ex=1, ey=1):
    c, s = math.cos(math.radians(gira)), math.sin(math.radians(gira))
    return lambda p: (x + e * (c * p[0] * ex - s * p[1] * ey), y + e * (s * p[0] * ex + c * p[1] * ey))


def mover(caminho, *fs):
    def f(p):
        for g in fs:
            p = g(p)
        return p
    return [[(o[0], *map(f, o[1:])) for o in c] for c in caminho]


# ---------- letras ----------
@functools.lru_cache(1)
def _fonte():
    b = LETRA.read_bytes()
    tab = {b[12 + 16 * k:16 + 16 * k].decode(): struct.unpack(">II", b[20 + 16 * k:28 + 16 * k]) for k in range(struct.unpack(">H", b[4:6])[0])}
    u = lambda f, o: struct.unpack_from(">" + f, b, o)
    unid, longo = u("H", tab["head"][0] + 18)[0], u("h", tab["head"][0] + 50)[0]
    n, nh = u("H", tab["maxp"][0] + 4)[0], u("H", tab["hhea"][0] + 34)[0]
    loca = [v * (1 if longo else 2) for v in u(f"{n + 1}{'I' if longo else 'H'}", tab["loca"][0])]
    avanco = [u("H", tab["hmtx"][0] + 4 * min(k, nh - 1))[0] for k in range(n)]
    cm, mapa = tab["cmap"][0], {}
    for k in range(u("H", cm + 2)[0]):
        s = cm + u("HHI", cm + 4 + 8 * k)[2]
        if u("H", s)[0] != 4:
            continue
        q = u("H", s + 6)[0] // 2
        fim, ini, delta, desl = (u(f"{q}{c}", s + o) for c, o in (("H", 14), ("H", 16 + 2 * q), ("h", 16 + 4 * q), ("H", 16 + 6 * q)))
        for j in range(q):
            for c in range(ini[j], min(fim[j], 0xFFFE) + 1):
                g = c if not desl[j] else u("H", s + 16 + 6 * q + 2 * j + desl[j] + 2 * (c - ini[j]))[0]
                if g or not desl[j]:
                    mapa[c] = (g + delta[j]) & 0xFFFF

    def glifo(g):
        o = tab["glyf"][0] + loca[g]
        if loca[g] == loca[g + 1]:
            return []
        nc, p = u("h", o)[0], o + 10
        if nc < 0:  # letra com acento: junta as partes
            saida = []
            while True:
                fl, outro = u("HH", p)
                p += 4
                dx, dy = u("hh" if fl & 1 else "bb", p)
                p += (4 if fl & 1 else 2) + (2 if fl & 8 else 4 if fl & 64 else 8 if fl & 128 else 0)
                saida += [[(x + dx, y + dy, s) for x, y, s in c] for c in glifo(outro)]
                if not fl & 32:
                    return saida
        fins = u(f"{nc}H", p)
        p += 2 * nc
        p += 2 + u("H", p)[0]
        total, fls = fins[-1] + 1, []
        while len(fls) < total:
            f = b[p]
            p += 1
            fls += [f] * (1 + (b[p] if f & 8 else 0))
            p += bool(f & 8)
        eixos = []
        for curto, igual in ((2, 16), (4, 32)):
            v, xs = 0, []
            for f in fls[:total]:
                if f & curto:
                    v += b[p] if f & igual else -b[p]
                    p += 1
                elif not f & igual:
                    v += u("h", p)[0]
                    p += 2
                xs.append(v)
            eixos.append(xs)
        pts = [(x, y, f & 1) for x, y, f in zip(*eixos, fls)]
        return [pts[a:z + 1] for a, z in zip((0, *(f + 1 for f in fins)), fins)]
    return unid, mapa, avanco, functools.lru_cache(None)(glifo)


@functools.lru_cache(512)
def letras(texto, alt):
    """O texto como caminho, centrado em (0, 0), com maiúsculas de altura alt."""
    unid, mapa, avanco, glifo = _fonte()
    e, x, saida = alt / (unid * .86), 0, []
    for ch in texto:
        g = mapa.get(ord(ch), 0)
        for c in glifo(g):
            pts = []
            for k, (a, z) in enumerate(zip(c, c[1:] + c[:1])):  # ponto implícito entre dois de controle
                pts.append(a)
                if not a[2] and not z[2]:
                    pts.append(((a[0] + z[0]) / 2, (a[1] + z[1]) / 2, 1))
            k = next(k for k, q in enumerate(pts) if q[2])
            pts = pts[k:] + pts[:k + 1]
            f = lambda q: ((q[0] + x) * e, -q[1] * e)
            cam, k = [("m", f(pts[0]))], 1
            while k < len(pts):
                if pts[k][2]:
                    cam.append(("l", f(pts[k])))
                    k += 1
                else:
                    a, q, z = f(pts[k - 1]), f(pts[k]), f(pts[k + 1])
                    cam.append(("b", *(tuple(m + (n - m) * 2 / 3 for m, n in zip(o, q)) for o in (a, z)), z))
                    k += 2
            saida.append(cam)
        x += avanco[g] + unid * .012
    return mover(saida, lugar(-x * e / 2, alt / 2))


def largura(texto, alt):
    unid, mapa, avanco, _ = _fonte()
    return sum(avanco[mapa.get(ord(c), 0)] + unid * .012 for c in texto) * alt / (unid * .86)


# ---------- quadro ----------
class Quadro:
    """Um instante da cena. As formas saem na ordem em que são desenhadas; prof < 1 fica longe e anda menos com a câmera."""

    def __init__(self, camera=(540, 800, 1.0), recorte=""):
        self.cam, self.recorte, self.itens, self.fala = camera, recorte, [], False

    def _lente(self, prof):
        cx, cy, z = self.cam
        z = 1 + (z - 1) * prof
        # PALCO: tudo cabe entre o símbolo da conta, no alto, e a legenda, embaixo
        return lambda p: (((p[0] - 540 - (cx - 540) * prof) * z) * PALCO + 540, ((p[1] - 800 - (cy - 800) * prof) * z + 800 - 300) * PALCO + 380)

    def forma(self, caminho, cor, *lug, alfa=0, borda=0, cor_borda=TINTA, prof=1, desfoque=0):
        if alfa >= 255 or not caminho:
            return
        n = lambda p: f"{round(p[0] * 8)} {round(p[1] * 8)}"
        d = " ".join(o[0] + " " + " ".join(map(n, o[1:])) for c in mover(caminho, *lug, self._lente(prof)) for o in c)
        bgr = lambda c: f"&H{c[4:6]}{c[2:4]}{c[0:2]}&"
        z = 1 + (self.cam[2] - 1) * prof
        self.itens.append(f"{{\\an7\\pos(0,0)\\shad0\\bord{borda * z:.1f}\\1c{bgr(cor)}\\3c{bgr(cor_borda)}\\1a&H{int(alfa):02X}&\\3a&H{int(alfa):02X}&"
                          + (f"\\blur{desfoque:.0f}" if desfoque else "") + self.recorte + f"\\p4}}{d}")

    def traco(self, pontos, grosso, cor, *lug, contorno=7, alfa=0, prof=1):
        """Linha grossa de ponta redonda: braço, seta, sobrancelha. O contorno escuro vai por baixo."""
        fino = poli(*pontos, *((x + .2, y + .2) for x, y in reversed(pontos)))
        if contorno:
            self.forma(fino, TINTA, *lug, borda=grosso / 2 + contorno, cor_borda=TINTA, alfa=alfa, prof=prof)
        self.forma(fino, cor, *lug, borda=grosso / 2, cor_borda=cor, alfa=alfa, prof=prof)

    def texto(self, t, alt, cor, *lug, **k):
        self.forma(letras(t, alt), cor, *lug, **k)


def _hora(t):
    c = max(round(t * 100), 0)
    return f"{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}"


def linhas(quadros):
    """[(início, fim, Quadro)] em eventos ASS. O que não mudou de um quadro para o outro vira um evento só."""
    abertos, saida = {}, []
    for a, z, q in quadros:
        for k, item in enumerate(q.itens):
            v = abertos.get(k)
            if v and v[2] == item and abs(v[1] - a) < .001:
                v[1] = z
            else:
                if v:
                    saida.append((k, *v))
                abertos[k] = [a, z, item]
    saida += [(k, *v) for k, v in abertos.items()]
    return [f"Dialogue: {k},{_hora(a)},{_hora(z)},Cena,,0,0,0,,{item}" for k, a, z, item in sorted(saida, key=lambda s: (s[1], s[0]))]
