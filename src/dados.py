"""Vídeo de dado ou documento, sem fala de criador: foto real em movimento, número animado e a nossa voz.

    python -m src.dados pautas/dados/<id>.yaml voz      grava e confere a narração
    python -m src.dados pautas/dados/<id>.yaml montar   monta em saida/revisao, com a ficha ao lado

forma "cheia" ocupa a tela toda; "meia" é o formato fixo de finanças com o produto embaixo (CLAUDE.md, "Produto próprio na metade da tela").
Nasceu em 30/12/2026 para o leque amplo (TEMAS_AMPLOS.md): as travas de main.py só aceitam vídeo com fala de criador cadastrado."""
import difflib
import hashlib
import json
import re
import struct
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from threading import Lock

import yaml

from . import sons, transcrever, tresd3d, voz
from .core import ff, legenda
from .core.erros import ErroModulo
from .core.fala import por_extenso

R = Path(__file__).resolve().parents[1]
FPS = 30
KIT = R / "saida/prova/kit/fonte/salario-minimo"  # letras e a metade do produto do formato aprovado (fora do Git)
LICENCAS = re.compile(r"^(cc0|domínio público|public domain|cc by \d)", re.I)  # as mesmas de gates.imagem_real: uso comercial e edição
cor = lambda h: f"&H00{h[4:]}{h[2:4]}{h[:2]}"
OURO, PRETO, BRANCO, ROXO, LIMA = map(cor, ("FFC83D", "0B0E12", "FFFFFF", "6B2AD6", "D7FF3E"))
CORES = {"azul": ("3E86E8", "85B4F5", "235CA8"), "laranja": ("E07A2F", "F2A065", "A9561B"), "cinza": ("97A1B0", "BCC4CF", "6B7482"), "verde": ("2FAE76", "74D6A9", "1D7A50"),
         "vermelho": ("E0453F", "F28A86", "A02B26"), "roxo": ("8A5CF0", "B79AF8", "5E37B5"), "ouro": ("FFC83D", "FFE08F", "BF8F1A")}
hora = lambda s: f"{int(s // 3600)}:{int(s // 60 % 60):02d}:{s % 60:05.2f}"
suave = lambda v: 1 - (1 - max(0, min(1, v))) ** 3
limpa = lambda s: re.sub(r"[^\w,.%-]", "", s).strip(".,").lower()


def ler(arq):
    p = yaml.safe_load(Path(arq).read_text(encoding="utf-8"))
    for f in p["falas"]:
        f["fotos"] = [x if isinstance(x, dict) else {"f": x} for x in f["fotos"]]
    return p


def conferir(p, liberado=False):
    """O que dá para reprovar antes de gastar voz e montagem."""
    e = []
    for k, f in p["fotos"].items():
        if f.get("tresd"):  # cena desenhada por nós (src/tresd): sem licença de terceiro; o Matheus liberou em 30/12/2026 na abertura e nas explicações
            if not (tresd3d.AQUI / f"{f['tresd']}.glsl").is_file(): e.append(f"3D {k}: a cena {f['tresd']} não existe")
            elif f.get("plano") not in tresd3d.planos(f["tresd"]): e.append(f"3D {k}: planos de {f['tresd']}: {', '.join(tresd3d.planos(f['tresd']))}")
            if not p.get("prova") and not liberado: e.append(f"3D {k}: o 3D em tela cheia está desligado (molde_novo.tresd_liberado)")
            continue
        if not (R / f["arq"]).is_file(): e.append(f"foto {k}: arquivo não existe")
        if not LICENCAS.match(f["licenca"]) or "SA" in f["licenca"] or "NC" in f["licenca"] or "ND" in f["licenca"]:
            if not f.get("ordem"): e.append(f"foto {k}: licença {f['licenca']} não libera")
        if not f.get("url") or not f.get("autor"): e.append(f"foto {k}: falta autor ou endereço")
    for n, f in enumerate(p["falas"]):
        pt, en = voz.frases(f["pt"]), voz.frases(f["en"])
        if len(pt) != len(en): e.append(f"fala {n}: {len(pt)} frase(s) em português e {len(en)} em inglês")
        for x in pt:
            if len(x.split()) > 18: e.append(f"fala {n}: frase com {len(x.split())} palavras")
        if re.search(r"\bingl[eê]s|tradu", f["pt"], re.I): e.append(f"fala {n}: o vídeo não fala de inglês")
        if n > 2 and not f.get("explica") and any(p["fotos"].get(x["f"], {}).get("tresd") for x in f["fotos"]): e.append(f"fala {n}: 3D só na abertura ou em explicação (marque explica: true); no resto, imagem real")
        e += [f"fala {n}: foto {x['f']} não está na lista" for x in f["fotos"] if x["f"] not in p["fotos"]]
    e += abertura(p) + desejo(p)
    if p.get("prova"): return e  # amostra de abertura: não publica, então não precisa de pergunta final nem descrição
    if not p["falas"][-1]["pt"].strip().endswith("?"): e.append("a última fala precisa ser a pergunta")
    if "?" in " ".join(f["pt"] for f in p["falas"][-1:])[:-1]: e.append("um pedido só no fim")
    if not p.get("fontes"): e.append("faltam as fontes")
    return e


# INTRO_3D.md: o que faz a pessoa sair antes de saber do que se trata
FRACO = re.compile(r"^(ol[áa]|oi|fala|salve|e a[íi]|bem-vind|voc[êe]s? sabia|hoje|separei|vamos|antes de|o crit[ée]rio|a lista|existem?|h[áa] )\b|\b(tem um costume|n[ãa]o entra nest[ea]|neste v[íi]deo)\b", re.I)


# As três listas abaixo nasceram na sessão do YouTube (src/intro.py e src/desejo.py, 30/12/2026): lá, a segunda frase com contexto foi onde mais gente saiu.
ABRE = re.compile(r"\?|\d|\b(ningu[ée]m|nenhum\w*|perd\w+|nunca|at[ée] hoje|segredo|mist[ée]rio|proibid\w+|imposs[íi]vel|escond\w+|sumi\w+|desaparec\w+|sem resposta|de prop[óo]sito|invis[íi]vel|salva\w*|mat(a|ou|ar)|errad[oa]|mentira|n[ãa]o|quase|sozinh[oa])\b", re.I)
CONTEXTO = re.compile(r"\b(segundo (o|a|os|as|um|uma|dados)|de acordo com|conforme|projeto de|publicou|divulgou|lei|decreto|portaria)\b|\b(a conta|o dado|o n[úu]mero|a estimativa|o c[áa]lculo) ([ée]|vem|foi)\b", re.I)
UTILIDADE = re.compile(r"sal[áa]rio m[íi]nimo|\bferiad|\b(imposto|INSS|FGTS|IPVA|IPTU|prazo|lei|decreto)\b|calend[áa]rio d|regras? novas?|o que muda|\breajuste|\bcomo (pedir|sacar|declarar|consultar)", re.I)
MOTIVOS = ("mistério", "segredo", "história", "número", "perigo", "dilema", "e se")


def desejo(p):
    """O tema dá vontade de ver? (PAUTA_DESEJO.md e ESTUDO_TOP50.md)"""
    if not vale_abertura(p) or p.get("prova"): return []
    e = [] if p.get("motivo") in MOTIVOS else [f"tema: falta o motivo ({', '.join(MOTIVOS)})"]
    if UTILIDADE.search(p["titulo"]): e.append("tema: o título é utilidade pública; troque o tema ou mostre o número que espanta")
    return e


def vale_abertura(p): return bool(p.get("intro")) or p["id"][:10] >= "2026-12-31"


def abertura(p):
    """O começo no papel: frase curta, sem saudação nem contexto, pergunta escrita no primeiro quadro e a virada marcada."""
    if not vale_abertura(p): return []
    e, f = [], p["falas"][0]; x = voz.frases(f["pt"])[0]; n = len(x.split())
    if n > 10: e.append(f"abertura: a primeira frase tem {n} palavras; o máximo é 10")
    if FRACO.search(x): e.append("abertura: começa por saudação, critério ou contexto; comece pela dúvida, pela contradição ou pelo número")
    if not ABRE.search(x): e.append("abertura: a primeira frase não abre dúvida: faça uma pergunta, negue algo ou mostre o número")
    if m := CONTEXTO.search(" ".join(voz.frases(" ".join(f["pt"] for f in p["falas"]))[:2])): e.append(f"abertura: contexto cedo demais ('{m[0]}'); fonte, data e lei vêm depois da virada")
    if not any(c["de"] == 0 and c["t"] == "gancho" and not c.get("em") for c in p["cenas"]): e.append("abertura: falta o texto na tela desde o primeiro quadro")
    if not p.get("virada"): e.append("abertura: falta marcar a virada (virada: 'fala:palavra')")
    return e


def parte_3d(p, C, maximo):
    """Imagem real no resto: o 3D não passa da parte combinada do vídeo. C: os planos, com começo e fim em segundos."""
    tot = sum(c[2] - c[1] for c in C); d3 = sum(c[2] - c[1] for c in C if p["fotos"][c[0]].get("tresd"))
    return [f"3D em {d3 / tot:.0%} do vídeo; o máximo é {maximo:.0%}, o resto é imagem real"] if d3 > tot * maximo and not p.get("prova") else []


def abertura_tempo(p, T, C):
    """O começo no relógio, com a voz já gravada: som até 0,5 s, promessa até 3 s, duas imagens em 3 s, virada até 6,5 s."""
    if not vale_abertura(p): return []
    e, f = [], T.falas[0]["fr"][0]; v = T.quando(p["virada"], 0)
    if f["ini"] > .5: e.append(f"a voz só entra em {f['ini']:.1f} s")
    if f["fim"] > 3.1: e.append(f"a primeira frase só termina em {f['fim']:.1f} s")
    if not any(.6 <= c[1] <= 3.1 for c in C): e.append("a imagem não troca nos primeiros 3 s")
    if v > 6.5: e.append(f"a virada só chega em {v:.1f} s")
    return ["abertura: " + x for x in e]


def gravar_voz(p, S, cfg):
    m = cfg["molde_novo"]
    cv = {**voz.do_idioma(cfg["voz"], "pt-BR"), "pausas_s": m["pausas_s"], "ritmo": m["ritmo_voz"]}
    certo = [x for f in p["falas"] for x in voz.frases(f["pt"])]; som = " ".join(certo)
    for a, b in (p.get("dizer") or {}).items(): som = som.replace(a, b)  # só o som muda: a legenda mostra o nome certo
    v = voz.narrar(cv, som, S, "n.wav")
    assert len(v["frases"]) == len(certo), "a divisão das frases mudou ao juntar as falas"
    ws = transcrever.ouvir(cfg, [(S / "n.wav", 0, v["duracao"] + .3)], S)
    ruins, fr = [], v["frases"]
    for n, f in enumerate(fr):
        fim = fr[n + 1]["ini"] if n + 1 < len(fr) else f["fim"] + 1
        f["dito"], f["texto"] = f["texto"], certo[n]
        f["palavras"] = legenda.casar(f["texto"], f["ini"], f["fim"], [w for w in ws if f["ini"] - .12 <= (w["ini"] + w["fim"]) / 2 < fim - .12])

    def chave(t):  # o Whisper separa a vírgula e o símbolo do número: "13 ,75 %"
        t = re.sub(r"(?<=\d)\.(?=\d{3})", "", re.sub(r"\s+(?=[,.%-])", "", t))
        return [re.sub(r"\W", "", w) for w in por_extenso(t).lower().split()]
    dito, ouvido = chave(" ".join(f["dito"] for f in fr)), chave(" ".join(w["p"] for w in ws))
    for op, i, j, k, l in difflib.SequenceMatcher(None, dito, ouvido, autojunk=False).get_opcodes():
        if op != "equal": ruins.append((" ".join(dito[max(0, i - 2):j + 1]), "ouvi: " + " ".join(ouvido[max(0, k - 2):l + 1])))
    (S / "v.json").write_text(json.dumps(v, ensure_ascii=False, default=float), encoding="utf-8")
    return v, ruins


@lru_cache(None)
def _fonte(nome):
    """Avanço de cada letra e altura de linha, lidos do próprio arquivo da fonte (sem biblioteca extra)."""
    b = (KIT / "letras" / nome).read_bytes(); u = lambda f, o: struct.unpack_from(">" + f, b, o)
    tab = {b[12 + 16 * k:16 + 16 * k].decode(): u("I", 20 + 16 * k)[0] for k in range(u("H", 4)[0])}
    n, cm, mapa = u("H", tab["hhea"] + 34)[0], tab["cmap"], {}
    for k in range(u("H", cm + 2)[0]):
        s = cm + u("HHI", cm + 4 + 8 * k)[2]
        if u("H", s)[0] != 4: continue
        q = u("H", s + 6)[0] // 2; fim, ini, delta, desl = (u(f"{q}{c}", s + o) for c, o in (("H", 14), ("H", 16 + 2 * q), ("h", 16 + 4 * q), ("H", 16 + 6 * q)))
        for j in range(q):
            for c in range(ini[j], min(fim[j], 0x2FFF) + 1):
                g = c if not desl[j] else u("H", s + 16 + 6 * q + 2 * j + desl[j] + 2 * (c - ini[j]))[0]
                if g or not desl[j]: mapa[c] = (g + delta[j]) & 0xFFFF
    return (lambda c: u("H", tab["hmtx"] + 4 * min(mapa.get(ord(c), 0), n - 1))[0]), sum(u("HH", tab["OS/2"] + 74))


def largura(t, fs, nome="segoeuib.ttf"):
    av, alt = _fonte(nome)  # no .ass o tamanho é a altura da linha inteira
    return sum(av(c) for c in re.sub(r"\{[^}]*\}", "", t)) * fs / alt


@lru_cache(None)
def tamanho(arq):
    i = ff.sondar(arq)
    return i["largura"], i["altura"]


def chapa(w, h): return f"m 0 0 l {w} 0 l {w} {h} l 0 {h}"


def ret(w, h, r):
    k = round(r * .448)
    return f"m {r} 0 l {w - r} 0 b {w - k} 0 {w} {k} {w} {r} l {w} {h - r} b {w} {h - k} {w - k} {h} {w - r} {h} l {r} {h} b {k} {h} 0 {h - k} 0 {h - r} l 0 {r} b 0 {k} {k} 0 {r} 0"


def arco(r):
    k = round(.552 * r)
    return f"m {2 * r} {r} b {2 * r} {r + k} {r + k} {2 * r} {r} {2 * r} b {r - k} {2 * r} 0 {r + k} 0 {r} b 0 {r - k} {r - k} 0 {r} 0 b {r + k} 0 {2 * r} {r - k} {2 * r} {r}"


POP = "\\fscx70\\fscy70\\t(0,140,\\fscx105\\fscy105)\\t(140,230,\\fscx100\\fscy100)"
PULSO = "\\t(900,1050,\\fscx112\\fscy112)\\t(1050,1250,\\fscx100\\fscy100)"


class Tela:
    """Os textos e desenhos por cima da foto, em um arquivo .ass. Tudo centrado em x = 540."""

    def __init__(self, p, v):
        self.p, self.meia, self.L, self.sons = p, p.get("forma") == "meia", [], []
        self.max = 1000 if self.meia else 800
        self.cor = OURO if self.meia or not p.get("cor") else cor(CORES[p["cor"]][1])  # cada vídeo de tela cheia tem a sua cor
        self.falas, k = [], 0
        for f in p["falas"]:
            n = len(voz.frases(f["pt"])); self.falas.append({**f, "fr": v["frases"][k:k + n]}); k += n
        self.F = [round(max(0, f["fr"][0]["ini"] - .1) * FPS) / FPS - .012 for f in self.falas]; self.F[0] = 0
        self.FIM = round(max(v["frases"][-1]["fim"] + 1.1, 0 if self.meia or p.get("prova") else min(61.3, v["frases"][-1]["fim"] + 3)), 1); self.F.append(self.FIM)
        self.ws = [{**w, "nossa": True} for f in v["frases"] for w in f["palavras"]]
        self.Y = dict(tit=92, sub=156, topo=230, base=720, fonte=823, leg=942, en=993, cred=872, gan=(150, 315)) if self.meia else dict(tit=330, sub=402, topo=500, base=1110, fonte=1478, leg=1290, en=1378, cred=1540, gan=(960, 1125))

    def ev(self, a, b, est, txt, cam=5): self.L.append(f"Dialogue: {cam},{hora(max(a, 0))},{hora(b)},{est},,0,0,0,,{txt}")

    def por(self, a, b, est, y, t, x=540, ef="", cam=5, fs=None, larg=None):
        tam, arq = {"Leg": (70 if self.meia else 76, 0), "En": (34 if self.meia else 40, 1), "Gan": (150 if self.meia else 165, 2), "Num": (150 if self.meia else 190, 0), "Ti": (60 if self.meia else 66, 0), "St": (40, 0), "Val": (76, 0), "Rot": (44, 0), "Fonte": (32, 1), "Cred": (26, 1), "Marca": (34, 0)}[est]
        tam = fs or tam; w = largura(t, tam, ("segoeuib.ttf", "segoeui.ttf", "Anton-Regular.ttf")[arq]); lim = larg or self.max
        if w > lim: tam = int(tam * lim / w)
        self.ev(a, b, est, f"{{\\pos({x},{y})\\fs{tam}{ef}}}{t}", cam)

    def des(self, a, b, x, y, c, forma, ef="", cam=1, al=5): self.ev(a, b, "Rot", f"{{\\an{al}\\pos({x},{y})\\bord0\\shad0\\1c{c}{ef}\\p1}}{forma}{{\\p0}}", cam)

    def quando(self, em, padrao):
        """'3:466' = a palavra 466 na fala 3."""
        if not em: return padrao
        n, alvo = str(em).split(":", 1)
        for f in self.falas[int(n)]["fr"]:
            for w in f["palavras"]:
                if limpa(w["p"]) == limpa(alvo): return max(self.F[int(n)], w["ini"] - .05)
        raise ErroModulo(f"a palavra {alvo} não está na fala {n}")

    def legendas(self):
        gr = legenda.agrupar(self.ws, 5 if self.meia else 4, 26 if self.meia else 22)
        for n, x in enumerate(gr):
            for k, w in enumerate(x):
                b = x[k + 1]["ini"] if k + 1 < len(x) else (gr[n + 1][0]["ini"] if n + 1 < len(gr) else w["fim"] + .6)
                self.por(w["ini"], b, "Leg", self.Y["leg"], " ".join(f"{{\\c{self.cor}&}}{z['p']}{{\\c{BRANCO}&}}" if j == k else z["p"] for j, z in enumerate(x)))
        lim = 58 if self.meia else 44
        for f in self.falas:
            for fr, t in zip(f["fr"], voz.frases(f["en"])):
                ps, partes = t.split(), max(1, -(-len(t) // lim)); alvo, pt, atual = len(t) / partes, [], ""
                for w in ps:
                    if atual and len(pt) < partes - 1 and len(atual) + len(w) / 2 > alvo: pt.append(atual); atual = w
                    else: atual = f"{atual} {w}".strip()
                pt.append(atual); tot, a = sum(map(len, pt)), fr["ini"]
                for z in pt: d = (fr["fim"] + .12 - fr["ini"]) * len(z) / tot; self.por(a, a + d, "En", self.Y["en"], z); a += d

    def bloco(self, a, b, x, base, w, h, nome):
        """Barra em perspectiva que cresce quadro a quadro."""
        c, claro, esc = map(cor, CORES[nome]); n, d = 21, 46
        for k in range(n + 1):
            hh = max(2, round(h * suave(k / n))); i = a + k / FPS; f = b if k == n else i + 1 / FPS
            for cc, q in ((c, f"m {x} {base - hh} l {x + w} {base - hh} l {x + w} {base} l {x} {base}"), (claro, f"m {x} {base - hh} l {x + d} {base - hh - d // 2} l {x + w + d} {base - hh - d // 2} l {x + w} {base - hh}"), (esc, f"m {x + w} {base - hh} l {x + w + d} {base - hh - d // 2} l {x + w + d} {base - d // 2} l {x + w} {base}")):
                self.ev(i, f, "Rot", f"{{\\an7\\pos(0,0)\\bord0\\shad0\\1c{cc}\\p1}}{q}{{\\p0}}", 2)

    def cena(self, c):
        a, b, Y, t = self.F[c["de"]], self.F[c.get("ate", c["de"]) + 1], self.Y, c["t"]
        if c.get("em") and t != "numero": a = self.quando(c["em"], a)
        if c.get("ate_em"): b = self.quando(c["ate_em"], b)
        if c.get("tit"):
            if t == "fonte": self.des(a, b, 540, (Y["tit"] + Y["sub"]) // 2 - (0 if c.get("sub") else 30), PRETO, chapa(1400, 210 if c.get("sub") else 120), ef="\\1a&H50&\\blur30", cam=0)
            self.por(a, b, "Ti", Y["tit"], c["tit"])
        if c.get("sub"): self.por(a, b, "St", Y["sub"], c["sub"])
        if c.get("fonte"): w = int(min(960 if self.meia else 860, largura(c["fonte"], 32, "segoeui.ttf") + 70)); self.des(a, b, 540, Y["fonte"], PRETO, ret(w, 60, 18), cam=3); self.por(a, b, "Fonte", Y["fonte"], c["fonte"], larg=w - 40)
        getattr(self, "c_" + t)(a, b, c)

    def c_gancho(self, a, b, c):
        ys = c.get("y") or self.Y["gan"]; cc = cor(CORES[c["cor"]][0]) if c.get("cor") else self.cor
        for y, l in zip(ys if len(c["l"]) > 1 else ys[-1:], c["l"]): self.por(a, b, "Gan", y, l, ef=f"\\1c{cc}" + ("" if a == 0 else POP), larg=940 if self.meia else 880)

    def c_fonte(self, a, b, c): pass

    def c_numero(self, a, b, c):
        i = self.quando(c.get("em"), a + .1); casas, v0, v1 = c.get("casas", 0), c.get("inicio", 0), c["v"]; y = c.get("y") or (420 if self.meia else 760)
        fmt = lambda v: c.get("fmt", "{}").format(f"{v:,.{casas}f}".replace(",", "x").replace(".", ",").replace("x", "."))
        fs = c.get("fs") or (150 if self.meia else 190); w = largura(fmt(v1), fs); fs = int(fs * min(1, self.max / w)); k0, n = round(i * FPS), max(2, round(c.get("dura", .8) * FPS))
        for k in range(n): self.por((k0 + k) / FPS, (k0 + k + 1) / FPS, "Num", y, fmt(v0 + (v1 - v0) * suave(k / (n - 1))), fs=fs, larg=2000)
        self.por((k0 + n) / FPS, b, "Num", y, fmt(v1), fs=fs, larg=2000, ef=f"\\3c{cor(CORES[c.get('cor', 'azul')][0])}\\bord9" + PULSO); self.sons.append((i, "golpe"))
        for q, r in enumerate(c.get("rot", [])): self.por(a + .1 + .15 * q, b, "Rot", y + (130 if self.meia else 160) + q * 62, r, ef="\\fad(150,0)")

    def c_barras(self, a, b, c):
        its, Y = c["itens"], self.Y; n = len(its); topo = max(x["v"] for x in its); alt = Y["base"] - Y["topo"] - 110; vao = (900 if self.meia else 780) // n; w = min(230, int(vao * .66)); base = Y["base"] - (0 if self.meia else 20)
        self.des(a, b, 540, base + 2, cor("5A6675"), chapa(vao * n + 20, 4), cam=2)
        for k, x in enumerate(its):
            i = self.quando(x.get("em"), a + .15 + k * .25); cx = 540 - vao * n // 2 + vao * k + vao // 2; h = max(6, round(alt * x["v"] / topo))
            self.bloco(i, b, cx - w // 2 - 20, base, w, h, x.get("cor", "azul")); self.por(i + .35, b, "Val", base - h - 75, x["txt"], x=cx, ef=POP + PULSO, larg=vao - 10); self.sons.append((i, "golpe"))
            self.por(a + .1, b, "Rot", base + 42, x["n"], x=cx, fs=38, larg=vao - 16)
            if x.get("n2"): self.por(a + .1, b, "Rot", base + 88, x["n2"], x=cx, fs=32, larg=vao - 16, ef=f"\\1c{cor('E3E8EF')}")

    def c_lista(self, a, b, c):
        its = c["itens"]; n = len(its); W = 940 if self.meia else 800; x0 = 540 - W // 2; topo, base = self.Y["topo"], self.Y["base"] + 30; passo = min(112 if not self.meia else 96, (base - topo) // n); alt = int(passo * .82); com = [x["v"] for x in its if "v" in x]
        ini = topo + ((base - topo) - passo * n) // 2
        for k, x in enumerate(its):
            i = self.quando(x.get("em"), a + .12 + k * .18); y = ini + passo * k + alt // 2; cc = cor(CORES[x.get("cor", "azul")][0])
            self.des(a, b, 540, y, cor("1A212B"), ret(W, alt, 14), cam=1, ef="\\1a&H30&")
            larg = max(24, round(W * x["v"] / max(com))) if "v" in x else W
            if "v" in x or x.get("cheia"): self.des(i, b, x0, y, cc, ret(larg, alt, 12), cam=2, al=4, ef=f"\\clip({x0},0,{x0},1920)\\t(0,450,.6,\\clip({x0},0,{x0 + larg + 2},1920))")
            else: self.des(i, b, x0, y, cc, chapa(12, alt), cam=2, al=4)
            fs = min(44, int(alt * .52)); vw = largura(x.get("txt", ""), fs + 4) + 30
            tn = min(1, (W - 70 - vw) / max(1, largura(x["n"], fs)))
            self.ev(i, b, "Rot", f"{{\\an4\\pos({x0 + 34},{y - 2})\\fs{int(fs * tn)}\\fad(140,0)}}{x['n']}")
            if x.get("txt"): self.ev(i + .1, b, "Rot", f"{{\\an6\\pos({x0 + W - 24},{y - 2})\\fs{fs + 4}{POP}}}{x['txt']}")
            if x.get("em"): self.sons.append((i, "clique"))

    def c_faixa(self, a, b, c):
        W = 860 if self.meia else 780; x, i = 540 - W // 2, a; tot = sum(i["v"] for i in c["itens"]); y = c.get("y") or (430 if self.meia else 780); hh = 150 if self.meia else 190
        for k, it in enumerate(c["itens"]):
            w = round(W * it["v"] / tot); i = self.quando(it.get("em"), (i + .45) if k else a + .1); m = x + w // 2
            self.des(i, b, x, y, cor(CORES[it.get("cor", "azul")][0]), chapa(max(8, w - 6), hh), ef="\\fscx0\\t(0,450,.6,\\fscx100)", cam=2, al=4)
            fora = w < largura(it["txt"], 76) + 20
            self.por(i + .2, b, "Val", y if not fora else y - hh // 2 - 50, it["txt"], x=m if not fora else max(m, 200) if m < 540 else min(m, 860), ef=POP, larg=W); lados = 1 if k % 2 == 0 else -1
            self.por(i + .3, b, "Rot", y + lados * (hh // 2 + 50) + (-60 if fora and lados < 0 else 0), it["n"], x=max(x + int(largura(it["n"], 40)) // 2, min(x + W - int(largura(it["n"], 40)) // 2, m)), fs=40, larg=W); self.sons.append((i, "golpe")); x += w

    def c_alvo(self, a, b, c):
        """Círculo vermelho que pulsa no detalhe. alvo: [x, y]; r: o raio."""
        x, y = c["alvo"]; r = c.get("r", 160)
        self.ev(a, b, "Rot", f"{{\\an5\\pos({x},{y})\\bord14\\shad0\\3c{cor('FF2D2D')}\\1a&HFF&\\t(0,250,\\fscx108\\fscy108)\\t(250,500,\\fscx100\\fscy100)\\t(700,950,\\fscx108\\fscy108)\\t(950,1200,\\fscx100\\fscy100)\\p1}}{arco(r)}{{\\p0}}", 6)

    def c_rotulo(self, a, b, c):
        """O nome da parte com uma seta até ela, para a imagem se explicar sem som. y: altura do nome; alvo: [x, y] da parte."""
        x, y = c["alvo"]; fs = 58; w = int(largura(c["txt"], fs)) + 70; cc = cor(CORES[c.get("cor", "laranja")][2]); d = 1 if y > c["y"] else -1; y0, y1 = c["y"] + d * 46, y - d * 14
        self.ev(a, b, "Rot", f"{{\\an7\\pos(0,0)\\bord3\\3c{PRETO}\\shad0\\1c{BRANCO}\\fad(120,0)\\p1}}m {534} {y0} l {546} {y0} l {x + 6} {y1 - d * 24} l {x + 24} {y1 - d * 24} l {x} {y1 + d * 10} l {x - 24} {y1 - d * 24} l {x - 6} {y1 - d * 24}{{\\p0}}", 6)
        self.des(a, b, 540, c["y"], cc, ret(w, 96, 24), POP, cam=7); self.por(a, b, "Rot", c["y"] - 2, c["txt"], fs=fs, ef="\\bord0" + POP, cam=8, larg=2000); self.sons.append((a, "clique"))

    def c_selo(self, a, b, c):
        y = c.get("y") or (430 if self.meia else 760); cc = cor(CORES[c.get("cor", "vermelho")][0]); fs = 120 if not self.meia else 104; w = largura(c["txt"], fs, "Anton-Regular.ttf"); fs = int(fs * min(1, (self.max - 90) / w)); w = int(largura(c["txt"], fs, "Anton-Regular.ttf"))
        gira = "\\frz4"; self.des(a, b, 540, y, cc, ret(w + 90, int(fs * 1.35), 22), cam=3, ef=gira + POP); self.por(a, b, "Gan", y, c["txt"], fs=fs, ef=f"\\1c{BRANCO}\\bord0" + gira + POP, larg=2000); self.sons.append((a, "golpe"))
        for q, r in enumerate(c.get("rot", [])): self.por(a + .25, b, "Rot", y + int(fs * 1.1) + 20 + q * 62, r)

    def produto(self):
        """A metade de baixo do formato aprovado: faixas fixas e como comprar, por cima da planilha em movimento."""
        FIM, ouro = self.FIM, OURO; des, por = self.des, self.por
        des(0, FIM, 540, 960, PRETO, chapa(1080, 120)); des(0, FIM, 540, 902, ouro, chapa(1080, 4), cam=2); des(0, FIM, 540, 1018, ouro, chapa(1080, 4), cam=2); des(0, FIM, 540, 1092, ROXO, chapa(1080, 146))
        tx = lambda a, b, y, t, fs, c, x=540, ef="", al=5: self.ev(a, b, "Rot", f"{{\\an{al}\\pos({x},{y})\\bord0\\shad0\\fs{fs}\\1c{c}{ef}}}{t}")
        tx(0, FIM, 1064, "Organização Financeira 2027", 62, BRANCO); tx(0, FIM, 1125, "link no comentário e no perfil", 50, ouro)
        T = self.T = [FIM - 11.75, FIM - 9.2, FIM - 5.8]; lar = cor("E08A00"); linha = cor("D9DBE2")
        des(T[0], FIM, 540, 1217, cor("FDFDFE"), chapa(1080, 104), cam=2); des(T[0], FIM, 540, 1269, linha, chapa(1080, 3), cam=3)
        for a, b, t in ((T[0], T[1], "1. Toque no nome da conta"), (T[1], T[2], "2. Abra o link do perfil"), (T[2], FIM, "Ou copie do comentário fixado")): tx(a, b, 1215, t, 64, PRETO, ef=POP)

        def marca(a, b, x, y, r, cam=4, ef=""):
            u = r / 90; des(a, b, x, y, LIMA, arco(r), ef, cam); des(a, b, x, y - round(r * .14), PRETO, arco(round(r * .3)), ef, cam + 1); des(a, b, x, y + round(r * .32), PRETO, f"m {16 * u:.0f} 0 l {40 * u:.0f} 0 l {56 * u:.0f} {56 * u:.0f} l 0 {56 * u:.0f}", ef, cam + 1)

        def anel(a, b, x, y, w, h): self.ev(a, b, "Rot", f"{{\\an5\\pos({x},{y})\\bord7\\shad0\\3c{lar}\\fscx130\\fscy150\\alpha&HFF&\\1a&HFF&\\t(0,220,\\fscx100\\fscy100\\3a&H00&)\\t(1200,1350,\\fscx104\\fscy108)\\t(1350,1550,\\fscx100\\fscy100)\\p1}}{ret(w, h, 26)}{{\\p0}}", 6)

        def dedo(a, b, x0, y0, x, y):
            for c, r, cam in ((BRANCO, 44, 8), (lar, 18, 9)): self.ev(a, b, "Rot", f"{{\\an5\\move({x0},{y0},{x},{y},0,650)\\bord{5 if r > 20 else 0}\\3c{PRETO}\\shad0\\1c{c}\\t(700,820,\\fscx72\\fscy72)\\t(820,980,\\fscx100\\fscy100)" + "".join(f"\\t({k},{k + 130},\\fscx72\\fscy72)\\t({k + 130},{k + 300},\\fscx100\\fscy100)" for k in (1200, 1650, 2100, 2550, 3000)) + f"\\p1}}{arco(r)}{{\\p0}}", cam)
        a, b = T[0], T[1]; des(a, b, 540, 1405, PRETO, ret(800, 170, 85), POP); marca(a, b, 240, 1405, 54, ef=POP); tx(a, b, 1403, "@cortesecreto.br", 62, BRANCO, x=580, ef=POP); dedo(a + .3, b, 960, 1720, 850, 1478)
        a, b = T[1], T[2]; des(a, b, 540, 1620, linha, ret(948, 668, 30)); des(a, b, 540, 1618, BRANCO, ret(940, 660, 30), cam=2); marca(a, b, 540, 1350, 56, ef=POP); tx(a, b, 1446, "@cortesecreto.br", 62, PRETO, ef=POP)
        tx(a, b, 1540, "Organização Financeira 2027", 56, cor("0B57D0"), ef=POP); anel(a + .95, b, 540, 1543, 830, 78); dedo(a + .2, b, 980, 1760, 930, 1600); des(a, b, 540, 1680, cor("FE2C55"), ret(420, 96, 20), cam=3); tx(a, b, 1677, "Seguir", 50, BRANCO)
        for x in (240, 540, 840): des(a, b, x, 1850, cor("E9EAEF"), ret(280, 180, 16), cam=3)
        a, b = T[2], FIM; des(a, b, 540, 1441, linha, ret(968, 308, 30), POP); des(a, b, 540, 1438, BRANCO, ret(960, 300, 30), POP, cam=2); marca(a, b, 140, 1380, 52, ef=POP)
        tx(a + .15, b, 1330, "Fixado por @cortesecreto.br", 38, cor("6B7078"), x=220, ef="\\b0", al=4); tx(a + .15, b, 1381, "@cortesecreto.br", 46, PRETO, x=220, al=4); tx(a + .35, b, 1446, "A planilha deste vídeo:", 52, PRETO, x=220, ef="\\b0", al=4); tx(a + .6, b, 1522, "cakto-rho.vercel.app", 58, PRETO, x=220, ef="\\b0", al=4); anel(a + 1.0, b, 496, 1526, 620, 84)
        self.sons += [(T[0] + 1.2, "clique"), (T[1] + 1.3, "clique"), (T[2] + 1, "clique")]

    def texto(self):
        est = lambda n, t, c, neg=1, b=0, f="Segoe UI", al=5: f"Style: {n},{f},{t},{c},{c},{PRETO},{PRETO},{-neg},0,0,0,100,100,0,0,1,{b},0,{al},20,20,0,1"
        g = 0 if self.meia else 6
        return "\n".join(["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]", "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
                          est("Leg", 70, BRANCO, 1, g), est("En", 34, cor("E3E8EF"), 0, g and 4), est("Gan", 150, OURO, 0, 9, "Anton"), est("Num", 150, BRANCO, 1, 6), est("Ti", 60, BRANCO, 1, 5), est("St", 40, cor("E3E8EF"), 1, 4), est("Val", 76, BRANCO, 1, 5), est("Rot", 44, BRANCO, 1, 4), est("Fonte", 32, BRANCO, 0), est("Cred", 26, BRANCO, 0, 3), est("Marca", 34, BRANCO, 1, 4),
                          "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text", *self.L]) + "\n"


def montar(p, S, saida, tresd_max=.5):
    v = json.loads((S / "v.json").read_text(encoding="utf-8")); T = Tela(p, v); H = 900 if T.meia else 1920; F = T.F
    nq = lambda a, b: round(b * FPS) - round(a * FPS)
    # cada foto em movimento é um clipe guardado pelo que mostra; plano que passaria do tempo máximo muda de enquadramento
    C, vez = [], 0
    for n, f in enumerate(T.falas):
        escuro = f.get("escuro", any(c["de"] <= n <= c.get("ate", c["de"]) and c["t"] in ("numero", "barras", "lista", "faixa") for c in p["cenas"]))
        fs = [dict(x) for x in f["fotos"]]; dur = F[n + 1] - F[n]
        while dur / len(fs) > 4.0 and not any(p["fotos"][x["f"]].get("tresd") for x in fs): fs = [y for x in fs for y in (x, {**x, "s": x.get("s", 1) * 1.28})]
        for k, x in enumerate(fs):
            a, b = F[n] + dur * k / len(fs), F[n] + dur * (k + 1) / len(fs)
            C.append((x["f"], a, b, x.get("cx", .5), x.get("cy", .5), x.get("s", 1), x.get("quadro", 0), 1 if vez % 2 == 0 else -1, int(bool(x.get("escuro", escuro))))); vez += 1

    def clipe(c):
        k, a, b, cx, cy, s, quadro, sinal, esc = c
        if (d3 := p["fotos"][k]).get("tresd"):  # a cena começa do zero neste plano e dura o tempo da fala
            n, pl, glsl = nq(a, b), tresd3d.planos(d3["tresd"]).index(d3["plano"]), (tresd3d.AQUI / f"{d3['tresd']}.glsl").read_bytes() + (tresd3d.AQUI / "base.glsl").read_bytes()
            nome = S / f"d-{hashlib.md5(repr((d3['tresd'], pl, n, H)).encode() + glsl).hexdigest()[:12]}.mp4"
            if not nome.exists(): tresd3d.desenhar(d3["tresd"], nome.with_suffix(".tmp.mp4"), [0] * (pl + 1), n / FPS, tam=(1080, H), fps=FPS).replace(nome)
            return nome
        arq = R / p["fotos"][k]["arq"]; n = nq(a, b); iw, ih = tamanho(str(arq))
        alvo = 760 if quadro and not T.meia else H; ar = 1080 / alvo; lw = min(iw, ih * ar) / s; lh = lw / ar; x = min(max(cx * iw - lw / 2, 0), iw - lw); y = min(max(cy * ih - lh / 2, 0), ih - lh)
        nome = S / f"c-{hashlib.md5(repr((c, n, str(arq), iw, ih, alvo)).encode()).hexdigest()[:12]}.mp4"
        if nome.exists(): return nome
        pr = f"min(1,n/{n})"; e = f"(1+.15*{pr})" if sinal > 0 else f"(1+.15*(1-{pr}))"
        g1 = 2160 if alvo < H or T.meia else 1620; g2 = g1 * alvo // 1080  # folga para o zoom andar menos de um ponto por quadro
        mexe = f"crop={int(lw)}:{int(lh)}:{int(x)}:{int(y)},scale={g1}:{g2}:flags=bicubic,scale=w='trunc({g1 + 16}*{e}/2)*2':h=-2:eval=frame:flags=bilinear,crop={g1}:{g2}:(iw-{g1})/2:(ih-{g2})/2,scale=1080:{alvo}"
        tom = (",gblur=sigma=7,colorchannelmixer=rr=.36:gg=.39:bb=.48" if T.meia else ",gblur=sigma=4,colorchannelmixer=rr=.42:gg=.45:bb=.52") if esc else ""
        if alvo == H: vf = mexe + tom
        else: vf = f"split[q][w];[w]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=9,scale=1080:1920,colorchannelmixer=rr=.42:gg=.45:bb=.55[f];[q]{mexe}{tom}[m];[f][m]overlay=0:{470}"
        ff.ffmpeg([str(z) for z in ["-loop", "1", "-framerate", FPS, "-i", arq, "-vf", vf + ",format=yuv420p", "-frames:v", n, "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", nome.with_suffix(".tmp.mp4")]], cwd=S)
        nome.with_suffix(".tmp.mp4").replace(nome)
        return nome
    if e := abertura_tempo(p, T, C) + parte_3d(p, C, tresd_max): raise ErroModulo("; ".join(e))  # antes de gastar a montagem
    trava = Lock()  # a placa desenha um plano 3D por vez

    def feito(c):
        if not p["fotos"][c[0]].get("tresd"): return clipe(c)
        with trava: return clipe(c)
    with ThreadPoolExecutor(2) as ex: arqs = list(ex.map(feito, C))
    T.legendas()
    if T.meia: T.produto()
    else:
        T.por(0, T.FIM, "Marca", 236, p.get("conta", "@cortesecreto.br"))
        T.des(0, T.FIM, 540, 1430, PRETO, chapa(1400, 380), ef="\\1a&HA8&\\blur60" if all(f.get("tresd") for f in p["fotos"].values()) else "\\1a&H62&\\blur45", cam=0)  # sombra macia: a legenda se lê em cima de qualquer foto
    for c in p["cenas"]: T.cena(c)
    cred = lambda k: "Ilustração 3D nossa" if p["fotos"][k].get("tresd") else f"Foto: {p['fotos'][k]['autor']}, {p['fotos'][k]['licenca']}" if not p["fotos"][k].get("credito") else p["fotos"][k]["credito"]
    for c in C:
        if not (T.meia and c[8]): T.por(c[1], c[2], "Cred", T.Y["cred"], cred(c[0]))
    (S / "t.ass").write_text(T.texto(), encoding="utf-8")
    B = len(arqs); g = [f"[{k}:v]setpts=N/{FPS}/TB,setsar=1[t{k}]" for k in range(B)] + ["".join(f"[t{k}]" for k in range(B)) + f"concat=n={B}:v=1[top]"]
    ent = [z for s in arqs for z in ("-i", s)] + ["-i", S / "n.wav", "-i", S / "ef.wav"]
    if T.meia:
        q = nq(0, T.T[0]); ent += ["-i", KIT / "base.mp4"]; vel = T.T[0] / 20.35
        g += [f"[{B + 2}:v]trim=end=20.35,crop=1080:754:0:1166,setpts={vel:.4f}*(PTS-STARTPTS),fps={FPS},trim=end_frame={q},setpts=N/{FPS}/TB,tpad=stop_mode=add:color=0xEDEDF1:stop_duration={T.FIM - T.T[0] + 1},trim=end_frame={nq(0, T.FIM)},setsar=1,format=yuv420p[bai]", "[top]pad=1080:1166:0:0:0x05080C[a];[a][bai]vstack[base]"]
    else: g.append("[top]null[base]")
    letras = (KIT / "letras").as_posix().replace(":", "\\:"); g.append(f"[base]ass=t.ass:fontsdir='{letras}',format=yuv420p[v]")
    g.append(f"[{B}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,apad=whole_dur={T.FIM}[n];[n][{B + 1}:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000[a2]")
    sons.trilha([(x, "passagem") for x in F[1:-1]] + [(t, n) for t, n in T.sons if t < T.FIM - .3], T.FIM, -19, S / "ef.wav")
    ff.ffmpeg([str(x) for x in [*ent, "-filter_complex", ";".join(g), "-map", "[v]", "-map", "[a2]", "-t", T.FIM, "-c:v", "libx264", "-preset", "veryfast", "-b:v", "5M" if T.meia else "6M", "-maxrate", "8M", "-bufsize", "10M", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", saida]], cwd=S)
    ult = v["frases"][-1]
    ficha = {"id": p["id"], "conta": p.get("conta", "@cortesecreto.br"), "formato": "produto" if T.meia else "dados", "criador": "sem criador (dados oficiais)", "monetizacao": p["monetizacao"], "idioma": "pt-BR", "duracao_s": round(ff.sondar(saida)["duracao"], 2),
             "molde_novo": True, "embalagem": {"formato_casa": p.get("formato_casa", "")}, "cta": {"tipo": "comentar", "falado_em_s": round(ult["ini"], 2)}, "conducao": "tela", "voz": {"motor": "piper", "voz": "pt_BR-faber-medium", "licenca": "dados da voz em CC0"},
             "roteiro": [f["pt"] for f in p["falas"]], "fontes": p["fontes"], "fotos": p["fotos"], "descricao": p.get("descricao", ""), "entrada_mestre": p.get("entrada_mestre", "")}
    saida.with_suffix(".json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1), encoding="utf-8")
    return T


if __name__ == "__main__":
    from .pipeline import Projeto
    p = ler(sys.argv[1]); S = R / "saida/trabalho/dados" / p["id"]; S.mkdir(parents=True, exist_ok=True); cfg = Projeto().cfg
    if e := conferir(p, cfg["molde_novo"].get("tresd_liberado")): print(p["id"], "REPROVADO", *e, sep="\n  "); sys.exit(1)
    if sys.argv[2] == "voz":
        v, ruins = gravar_voz(p, S, cfg); print(p["id"], round(v["duracao"] + 1.1, 1), "s", len(v["frases"]), "frases"); [print("   ", *r, sep=" | ") for r in ruins]
    else:
        SAI = R / ("saida/prova" if p.get("prova") else "saida/revisao") / f"{p['id']}.mp4"; montar(p, S, SAI, cfg["molde_novo"]["tresd_max"]); mx = ff.comeco_mexe(SAI)
        if vale_abertura(p) and mx < cfg["molde_novo"]["comeco_min"]: print("  REPROVADO abertura: a imagem quase não se mexe no primeiro segundo")
        print("  movimento no 1º segundo:", round(mx, 2)); print(p["id"], ff.sondar(SAI), ff.medir_som(SAI), "parado >= 1 s:", ff.parados(SAI, 1.0))
