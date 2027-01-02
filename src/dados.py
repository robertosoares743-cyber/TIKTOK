"""Vídeo de dado ou documento, sem fala de criador: foto real em movimento, número animado e a nossa voz.

    python -m src.dados pautas/dados/<id>.yaml voz      grava e confere a narração
    python -m src.dados pautas/dados/<id>.yaml montar   monta em saida/revisao, com a ficha, a capa e a folha de conferência ao lado
    python -m src.dados pautas/dados/<id>.yaml envio    faz a cópia que cabe no limite de envio do navegador, em saida/envio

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

import numpy as np
import yaml

from . import gates, sons, transcrever, tresd3d, voz
from .core import fala, ff, legenda
from .core.erros import ErroModulo
from .core.fala import por_extenso

R = Path(__file__).resolve().parents[1]
FPS = 30
KIT = R / "saida/prova/kit/fonte/salario-minimo"  # a metade do produto do formato aprovado (fora do Git)
LETRAS = R / "src/letras"  # Anton, de licença livre (OFL); a Segoe UI é do Windows e vem do próprio sistema
LICENCAS = re.compile(r"^(CC0( 1\.0)?|CC BY ([1-3]\.0|2\.5|4\.0)( br)?|(domínio público|public domain)( \(.+\))?)$", re.I)  # uso comercial e edição; SA, NC e ND ficam de fora
COR = "scale=out_range=tv:out_color_matrix=bt709:flags=accurate_rnd"  # foto JPEG vem em faixa cheia e a sombra não: sem igualar, o preto vira cinza
ZOOM, PERTO, AVISA, PARA = .15, .28, 2.0, 2.5  # quanto a foto cresce no plano, a aproximação na palavra-chave, e a ampliação que avisa e a que reprova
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
        if not f.get("ordem") and not LICENCAS.match(f["licenca"].strip()): e.append(f"foto {k}: licença {f['licenca']} não libera")
        if not f.get("url") or not f.get("autor"): e.append(f"foto {k}: falta autor ou endereço")
    for n, f in enumerate(p["falas"]):
        pt, en = voz.frases(f["pt"]), voz.frases(f["en"])
        if len(pt) != len(en): e.append(f"fala {n}: {len(pt)} frase(s) em português e {len(en)} em inglês")
        for x in pt:
            if len(x.split()) > 18: e.append(f"fala {n}: frase com {len(x.split())} palavras")
        if re.search(r"\bingl[eê]s|tradu", f["pt"], re.I): e.append(f"fala {n}: o vídeo não fala de inglês")
        if n > 2 and not f.get("explica") and any(p["fotos"].get(x["f"], {}).get("tresd") for x in f["fotos"]): e.append(f"fala {n}: 3D só na abertura ou em explicação (marque explica: true); no resto, imagem real")
        e += [f"fala {n}: foto {x['f']} não está na lista" for x in f["fotos"] if x["f"] not in p["fotos"]]
    e += abertura(p) + desejo(p) + prova_de_fato(p) + palavras(p) + repete(p) + [x for x in ampliacao(p, PARA) if nova(p)]
    if p.get("prova"): return e  # amostra de abertura: não publica, então não precisa de pergunta final nem descrição
    if not p["falas"][-1]["pt"].strip().endswith("?"): e.append("a última fala precisa ser a pergunta")
    if "?" in " ".join(f["pt"] for f in p["falas"][-1:])[:-1]: e.append("um pedido só no fim")
    if not p.get("fontes"): e.append("faltam as fontes")
    return e


def nova(p): return p["id"][:10] >= "2027-01-01"  # regras da AUDITORIA_ZERO_A_CEM.md: as peças de antes já saíram


def prova_de_fato(p):
    """Cada frase leva o trecho da fonte que a sustenta, ou diz que é opinião ou ligação. Nasceu do erro da ilha proibida, desmentida pela própria fonte."""
    if not nova(p) or p.get("prova"): return []
    e = [f"fala {n}: falta o fato (url e trecho da fonte), ou marque opiniao ou ligacao" for n, f in enumerate(p["falas"][:-1]) if not (f.get("opiniao") or f.get("ligacao") or f.get("fato") and all(x.get("url") and x.get("trecho") for x in f["fato"]))]
    return e + [f"foto {k}: falta dizer o que ela mostra (mostra)" for k, f in p["fotos"].items() if not f.get("mostra")]


def palavras(p):
    """Toda palavra marcada existe na fala: antes, o erro de digitação só aparecia depois de desenhar tudo."""
    e, ditas = [], [[limpa(w) for w in f["pt"].split()] for f in p["falas"]]
    def ver(em, onde):
        n, _, alvo = str(em).partition(":"); alvo, _, vez = alvo.partition("#")
        if not n.isdigit() or int(n) >= len(ditas) or ditas[int(n)].count(limpa(alvo)) < int(vez or 1): e.append(f"{onde}: '{em}' não está na fala")
        elif not vez and ditas[int(n)].count(limpa(alvo)) > 1 and nova(p): e.append(f"{onde}: '{em}' aparece mais de uma vez; diga qual com #1 ou #2")
    for c in p["cenas"]:
        for x in (c, *(i for i in c.get("itens", []) if isinstance(i, dict))): [ver(x[k], f"cena {c['t']} da fala {c['de']}") for k in ("em", "ate_em") if x.get(k)]
    if p.get("virada"): ver(p["virada"], "virada")
    for n, f in enumerate(p["falas"]):
        for x in f["fotos"]: [ver(f"{n}:{w}", f"foto {x['f']}") for w in (x.get("em"), x.get("perto"), *x.get("marcas", [])) if w]
    return e


def repete(p, pasta=R / "pautas/dados"):
    """Mesmo título, mesma pergunta ou mesmo fecho de um vídeo recente da conta: o público percebe o molde."""
    if not nova(p) or p.get("prova"): return []
    junto = lambda t: " ".join(re.findall(r"\w+", str(t).lower())); gancho = lambda q: next((junto(" ".join(c["l"])) for c in q.get("cenas", []) if c["t"] == "gancho"), ""); e = []
    for arq in sorted(pasta.glob("*.yaml"))[-14:]:
        q = yaml.safe_load(arq.read_text(encoding="utf-8"))
        if q["id"] == p["id"] or q.get("prova") or len(q.get("falas", [])) < 3: continue
        outra = q.get("conta", "@cortesecreto.br") != p.get("conta", "@cortesecreto.br")
        if junto(q["titulo"]) == junto(p["titulo"]): e.append(f"título igual ao de {q['id']}")
        if gancho(q) and gancho(q) == gancho(p): e.append(f"texto de abertura igual ao de {q['id']}")
        if junto(voz.frases(q["falas"][-1]["pt"])[-1]) == junto(voz.frases(p["falas"][-1]["pt"])[-1]): e.append(f"pergunta final igual à de {q['id']}")
        a, b = (" ".join(junto(z["falas"][-2]["pt"]).split()[:3]) for z in (q, p))
        if a == b: e.append(f"fecho começa igual ao de {q['id']} ('{a}')")
        if outra and len(ga := gates._janelas(" ".join(f["pt"] for f in p["falas"]))) and len(ga & gates._janelas(" ".join(f["pt"] for f in q["falas"]))) / len(ga) > .15: e.append(f"roteiro parecido com o de {q['id']}, da outra conta")
    return e


def recorte(iw, ih, x, alvo):
    """Pedaço da foto que o plano mostra, em pontos do arquivo: largura, altura, canto."""
    ar = 1080 / alvo; lw = min(iw, ih * ar) / x.get("s", 1); lh = lw / ar
    return lw, lh, min(max(x.get("cx", .5) * iw - lw / 2, 0), iw - lw), min(max(x.get("cy", .5) * ih - lh / 2, 0), ih - lh)


def ampliacao(p, lim):
    """Foto pequena esticada vira borrão. Conta o auge do zoom."""
    e = []
    for n, f in enumerate(p["falas"]):
        for x in f["fotos"]:
            o = p["fotos"].get(x["f"], {})
            if o.get("tresd") or not (R / o.get("arq", "?")).is_file(): continue
            lw = recorte(*tamanho(str(R / o["arq"])), x, 760 if x.get("quadro") else 900 if p.get("forma") == "meia" else 1920)[0]; v = 1080 / lw * (1 + ZOOM + (PERTO if x.get("perto") else 0))
            if v > lim: e.append(f"fala {n}: foto {x['f']} ampliada {v:.1f} vezes; use quadro: 1, s menor ou outra foto")
    return e


def avisos(p):
    """O que merece olho antes de montar, sem reprovar."""
    e = ampliacao(p, AVISA); usos = {}
    for n, f in enumerate(p["falas"]):
        for x in f["fotos"]: usos.setdefault(x["f"], []).append(n)
        for a, b in zip(voz.frases(f["pt"]), voz.frases(f["en"])):
            if len(b) / max(1, len(a)) > 1.3: e.append(f"fala {n}: inglês bem mais comprido que o português ({len(b)} letras para {len(a)})")
    e += [f"foto {k} em {len(v)} falas: {v}" for k, v in usos.items() if len(v) > 2 and not p["fotos"].get(k, {}).get("tresd")]
    if sum(bool(re.match("E\\b", z)) for f in p["falas"] for z in voz.frases(f["pt"])) > 3: e.append("mais de 3 frases começam com 'E'")
    return e


# INTRO_3D.md: o que faz a pessoa sair antes de saber do que se trata
FRACO = re.compile(r"^(ol[áa]|oi|fala|salve|e a[íi]|bem-vind|voc[êe]s? sabia|hoje|separei|vamos|antes de|o crit[ée]rio|a lista|existem|h[áa] )\b|\b(tem um costume|n[ãa]o entra nest[ea]|neste v[íi]deo)\b", re.I)


# As três listas abaixo nasceram na sessão do YouTube (src/intro.py e src/desejo.py, 30/12/2026): lá, a segunda frase com contexto foi onde mais gente saiu.
ABRE = re.compile(r"\?|\d|\b(ningu[ée]m|nenhum\w*|perd\w+|nunca|at[ée] hoje|segredo|mist[ée]rio|proibid\w+|imposs[íi]vel|escond\w+|sumi\w+|desaparec\w+|sem resposta|de prop[óo]sito|invis[íi]vel|salva\w*|mat(a|ou|ar)|errad[oa]|mentira|quase|sozinh[oa]|arranc(ou|aram)|explodi(u|ram)|ca(iu|[íi]ram)|engoli(u|ram)|sobreviv(eu|e|eram)|jogaram|n[ãa]o (pode|entra|existe|volta|sai)\w*)\b", re.I)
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
    certo = [x for f in p["falas"] for x in voz.frases(f["pt"])]; dito = falado(p); pausas, ganhos, k = {}, {}, 0
    if e := [x for t in dito["frases"] for x in fala.estranho(t)]: raise ErroModulo("número e palavra não combinam na fala: " + "; ".join(e))
    for f in p["falas"]:
        n = len(voz.frases(f["pt"]))
        if f.get("pausa"): pausas[k + n - 1] = float(f["pausa"])
        if f.get("forte"): ganhos.update({j: 1.0 for j in range(k, k + n)})
        k += n
    v = voz.narrar(cv, dito["som"], S, "n.wav", pausas=pausas, ganhos=ganhos)
    assert len(v["frases"]) == len(certo), "a divisão das frases mudou ao juntar as falas"
    ws = transcrever.ouvir(cfg, [(S / "n.wav", 0, v["duracao"] + .3)], S)
    fr = v["frases"]
    for n, f in enumerate(fr):
        fim = fr[n + 1]["ini"] if n + 1 < len(fr) else f["fim"] + 1
        f["dito"], f["texto"] = f["texto"], certo[n]
        f["palavras"] = legenda.casar(f["texto"], f["ini"], f["fim"], [w for w in ws if f["ini"] - .12 <= (w["ini"] + w["fim"]) / 2 < fim - .12])

    def chave(t):  # o Whisper separa a vírgula e o símbolo do número: "13 ,75 %"
        t = re.sub(r"(?<=\d)\.(?=\d{3})", "", re.sub(r"\s+(?=[,.%-])", "", t))
        return [re.sub(r"\W", "", w) for w in por_extenso(t).lower().split()]
    ruins = trocadas(chave(" ".join(f["texto"] for f in fr)), chave(" ".join(w["p"] for w in ws)), chave(" ".join((p.get("dizer") or {}).values())))
    v["falado"] = dito["frases"] + [repr((pausas, ganhos))]
    (S / "v.json").write_text(json.dumps(v, ensure_ascii=False, default=float), encoding="utf-8")
    return v, ruins


def falado(p):
    """O que a voz vai ler de verdade, com número por extenso e o nome trocado pelo som certo."""
    som = " ".join(x for f in p["falas"] for x in voz.frases(f["pt"]))
    for a, b in (p.get("dizer") or {}).items(): som = som.replace(a, b)  # só o som muda: a legenda mostra o nome certo
    return {"som": som, "frases": [voz.dizer({}, x) for x in voz.frases(som)]}


def trocadas(dito, ouvido, nomes=()):
    """Palavra que a voz trocou ou engoliu. O gênero do número e a grafia do nome próprio não contam: o Whisper escreve 41 e Voynich do jeito dele."""
    sem = lambda w: re.sub("entas$", "entos", {"uma": "um", "duas": "dois"}.get(w, w)); a, b, r = [*map(sem, dito)], [*map(sem, ouvido)], []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        x, y = "".join(a[i:j]), "".join(b[k:l])
        if op == "equal" or x and y and difflib.SequenceMatcher(None, x, y).ratio() >= .7 or y in nomes and y: continue
        r.append((" ".join(dito[max(0, i - 2):j + 1]), "ouvi: " + " ".join(ouvido[max(0, k - 2):l + 1])))
    return r


@lru_cache(None)
def _fonte(nome):
    """Avanço de cada letra e altura de linha, lidos do próprio arquivo da fonte (sem biblioteca extra)."""
    b = next(a for a in (LETRAS / nome, Path("C:/Windows/Fonts") / nome) if a.is_file()).read_bytes(); u = lambda f, o: struct.unpack_from(">" + f, b, o)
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
        self.FIM = round(max(v["frases"][-1]["fim"] + 1.1, 0 if self.meia or p.get("prova") else min(61.3, v["frases"][-1]["fim"] + (1.5 if nova(p) else 3))), 1); self.F.append(self.FIM)
        self.ws = [{**w, "nossa": True} for f in v["frases"] for w in f["palavras"]]
        self.Y = dict(tit=92, sub=156, topo=230, base=720, fonte=823, leg=942, en=993, cred=872, gan=(150, 315)) if self.meia else dict(tit=330, sub=402, topo=500, base=1110, fonte=1478, leg=1290, en=1378, cred=1540, gan=(330, 488), aviso=1178)

    def ev(self, a, b, est, txt, cam=5): self.L.append(f"Dialogue: {cam},{hora(max(a, 0))},{hora(b)},{est},,0,0,0,,{txt}")

    def por(self, a, b, est, y, t, x=540, ef="", cam=5, fs=None, larg=None, sobe=0):
        tam, arq = {"Leg": (70 if self.meia else 76, 0), "En": (34 if self.meia else 40, 1), "Gan": (150 if self.meia else 165, 2), "Num": (150 if self.meia else 190, 0), "Ti": (60 if self.meia else 66, 0), "St": (40, 0), "Val": (76, 0), "Rot": (44, 0), "Fonte": (32, 1), "Cred": (26, 1), "Marca": (34, 0)}[est]
        tam = fs or tam; w = largura(t, tam, ("segoeuib.ttf", "segoeui.ttf", "Anton-Regular.ttf")[arq]); lim = larg or self.max
        if w > lim: tam = int(tam * lim / w)
        onde = f"\\move({x},{y + sobe},{x},{y},0,180)\\fad(120,80)" if sobe else f"\\pos({x},{y})"
        self.ev(a, b, est, f"{{{onde}\\fs{tam}{ef}}}{t}", cam)

    def des(self, a, b, x, y, c, forma, ef="", cam=1, al=5): self.ev(a, b, "Rot", f"{{\\an{al}\\pos({x},{y})\\bord0\\shad0\\1c{c}{ef}\\p1}}{forma}{{\\p0}}", cam)

    def quando(self, em, padrao):
        """'3:466' = a palavra 466 na fala 3."""
        if not em: return padrao
        n, alvo = str(em).split(":", 1); alvo, _, vez = alvo.partition("#"); achadas = [w for f in self.falas[int(n)]["fr"] for w in f["palavras"] if limpa(w["p"]) == limpa(alvo)]
        if len(achadas) >= int(vez or 1): return max(self.F[int(n)], achadas[int(vez or 1) - 1]["ini"] - .05)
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
            if t == "fonte" and self.meia: self.des(a, b, 540, (Y["tit"] + Y["sub"]) // 2 - (0 if c.get("sub") else 30), PRETO, chapa(1400, 210 if c.get("sub") else 120), ef="\\1a&H50&\\blur30", cam=0)
            self.por(a, b, "Ti", Y["tit"], c["tit"], sobe=0 if self.meia else 14)
        if c.get("sub"): self.por(a, b, "St", Y["sub"], c["sub"], sobe=0 if self.meia else 14)
        if c.get("fonte"): w = int(min(960 if self.meia else 860, largura(c["fonte"], 32, "segoeui.ttf") + 70)); self.des(a, b, 540, Y["fonte"], PRETO, ret(w, 60, 18), cam=3); self.por(a, b, "Fonte", Y["fonte"], c["fonte"], larg=w - 40)
        getattr(self, "c_" + t)(a, b, c)

    def c_gancho(self, a, b, c):
        """O título grande. Em tela cheia ele cresce até ocupar a largura, em branco, com a palavra entre *asteriscos* (ou a última linha) na cor do vídeo."""
        if not self.meia:
            ls = c["l"] if any("*" in l for l in c["l"]) else [*c["l"][:-1], f"*{c['l'][-1]}*"]; nus = [l.replace("*", "") for l in ls]; fs = int(min(c.get("fs", 330), 660 / .72 / len(ls), *(100 * 880 / largura(l, 100, "Anton-Regular.ttf") for l in nus))); y = c.get("topo", 290) + .285 * fs
            self.des(a, b, 540, round(y + .36 * fs * (len(ls) - 1)), PRETO, chapa(int(max(largura(l, fs, "Anton-Regular.ttf") for l in nus)) + 40, int(.72 * fs * len(ls)) + 20), ef="\\1a&H8C&\\blur70", cam=0)
            for k, l in enumerate(ls): self.por(a, b, "Gan", round(y + .72 * fs * k), re.sub(r"\*(.+?)\*", lambda m: f"{{\\1c{self.cor}&}}{m[1]}{{\\1c{BRANCO}&}}", l), ef=f"\\1c{BRANCO}" + ("" if a == 0 else POP), fs=fs, larg=2000)
            return
        ys = c.get("y") or self.Y["gan"]; cc = cor(CORES[c["cor"]][0]) if c.get("cor") else self.cor
        for y, l in zip(ys if len(c["l"]) > 1 else ys[-1:], c["l"]): self.por(a, b, "Gan", y, l, ef=f"\\1c{cc}" + ("" if a == 0 else POP), larg=940 if self.meia else 880)

    def c_fonte(self, a, b, c): pass

    def c_numero(self, a, b, c):
        i = self.quando(c.get("em"), a + .1); casas, v0, v1 = c.get("casas", 0), c.get("inicio", 0), c["v"]; y = c.get("y") or (420 if self.meia else 760)
        fmt = lambda v: c.get("fmt", "{}").format(f"{v:,.{casas}f}".replace(",", "x").replace(".", ",").replace("x", "."))
        fs = c.get("fs") or (150 if self.meia else 190); w = largura(fmt(v1), fs); fs = int(fs * min(1, self.max / w)); k0, n = round(i * FPS), max(2, round(min(c.get("dura", .8), .3 * max(.1, b - i)) * FPS))
        for k in range(n): self.por((k0 + k) / FPS, (k0 + k + 1) / FPS, "Num", y, fmt(v0 + (v1 - v0) * suave(k / (n - 1))), fs=fs, larg=2000)
        self.por((k0 + n) / FPS, b, "Num", y, fmt(v1), fs=fs, larg=2000, ef=f"\\3c{cor(CORES[c.get('cor', 'azul')][0])}\\bord9" + PULSO); self.sons += [(k / FPS, "tique", -7) for k in range(k0, k0 + n - 1, 3)] + [((k0 + n) / FPS, "golpe")]
        for q, r in enumerate(c.get("rot", [])): self.por(i + .1 + .15 * q, b, "Rot", y + (130 if self.meia else 160) + q * 62, r, ef="\\fad(150,0)")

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
        """Círculo vermelho que pulsa no detalhe. alvo: [x, y] da tela, ou alvo_foto: [x, y] da foto, de 0 a 1, e aí ele anda com o zoom; r: o raio."""
        r = c.get("r", 160)
        if c.get("alvo_foto"):
            for k, (i, f, x, y) in enumerate(self.segue(a, b, c["alvo_foto"])): cresce = 1 + .5 * max(0, 1 - k / 5); self.ev(i, f, "Rot", f"{{\\an5\\pos({x:.0f},{y:.0f})\\bord14\\shad0\\3c{cor('FF2D2D')}\\1a&HFF&\\p1}}{arco(round(r * cresce * (1 + .05 * np.sin(k / 3))))}{{\\p0}}", 6)
            self.sons.append((a, "clique")); return
        x, y = c["alvo"]
        self.ev(a, b, "Rot", f"{{\\an5\\pos({x},{y})\\bord14\\shad0\\3c{cor('FF2D2D')}\\1a&HFF&\\t(0,250,\\fscx108\\fscy108)\\t(250,500,\\fscx100\\fscy100)\\t(700,950,\\fscx108\\fscy108)\\t(950,1200,\\fscx100\\fscy100)\\p1}}{arco(r)}{{\\p0}}", 6)

    def segue(self, a, b, ponto):
        """Onde o ponto da foto está na tela, de 2 em 2 quadros, com a mesma conta do zoom."""
        for c in self.planos:
            if self.p["fotos"][c[0]].get("tresd") or c[2] <= a + .02 or c[1] >= b - .02: continue
            j = c[3]; alvo = 760 if j["quadro"] else 1920; iw, ih = tamanho(str(R / self.p["fotos"][c[0]]["arq"])); lw, lh, x0, y0 = recorte(iw, ih, j, alvo); n = quadros(c[1], c[2]); z, x, y = caminho(j, n, iw, ih, alvo)
            for k in range(0, n, 2):
                i = c[1] + k / FPS
                if i < a - .01 or i >= b - .01: continue
                em = {"on": k}; zz = eval(z, em); px, py = ((ponto[0] * iw - x0) / lw - eval(x, em)) * zz * 1080, ((ponto[1] * ih - y0) / lh - eval(y, em)) * zz * alvo + (470 if j["quadro"] else 0)
                yield i, min(b, c[2], i + 2 / FPS), px, py

    def c_rotulo(self, a, b, c):
        """O nome da parte com uma seta até ela, para a imagem se explicar sem som. y: altura do nome; alvo: [x, y] da parte."""
        if c.get("alvo_foto"): *_, x, y = list(self.segue(a, b, c["alvo_foto"]))[-1]; x, y = round(x), round(y)
        else: x, y = c["alvo"]
        fs = 58; w = int(largura(c["txt"], fs)) + 70; cc = cor(CORES[c.get("cor", "laranja")][2]); d = 1 if y > c["y"] else -1; y0, y1 = c["y"] + d * 46, y - d * 14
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


def quadros(a, b): return round(b * FPS) - round(a * FPS)


def planos(p, T):
    """Os planos na ordem: (foto, começo, fim, jeito). A troca cai no começo de uma palavra; plano que passaria de 4 s vira dois, o segundo mais perto."""
    C, vez, no = [], 0, lambda t: round(t * FPS) / FPS - .012
    for n, f in enumerate(T.falas):
        escuro = f.get("escuro", any(c["de"] <= n <= c.get("ate", c["de"]) and c["t"] in ("numero", "barras", "lista", "faixa") for c in p["cenas"]))
        fs, a, z = [dict(x) for x in f["fotos"]], T.F[n], T.F[n + 1]
        while (z - a) / len(fs) > 4.0 and not any(p["fotos"][x["f"]].get("tresd") for x in fs): fs = [y for x in fs for y in (x, {**{k: v for k, v in x.items() if k != "em"}, "s": x.get("s", 1) * 1.28})]
        cortes, ws = [a], [w["ini"] - .05 for q in f["fr"] for w in q["palavras"]]
        for k, x in enumerate(fs[1:], 1):
            meta = a + (z - a) * k / len(fs); perto = [w for w in ws if abs(w - meta) < .5 and w - cortes[-1] > .8 and z - w > .8]
            cortes.append(no(T.quando(f"{n}:{x['em']}", meta) if x.get("em") else min(perto, key=lambda w: abs(w - meta)) if perto and nova(p) else meta))
        for x, i, j in zip(fs, cortes, [*cortes[1:], z]):
            em = T.quando(f"{n}:{x['perto']}", 0) if x.get("perto") else -1; vez += 1
            C.append((x["f"], i, j, {"cx": x.get("cx", .5), "cy": x.get("cy", .5), "s": x.get("s", 1), "quadro": x.get("quadro", 0), "fx": x.get("fx"), "fy": x.get("fy"), "mov": x.get("mov") or ("entra" if vez % 2 else "sai"), "volta": vez % 4 > 1,
                                      "perto": quadros(i, em) if i <= em < j - .2 else None, "marcas": [round(T.quando(f"{n}:{w}", i) - i, 2) for w in x.get("marcas", [])], "esc": int(bool(x.get("escuro", escuro)))}))
    return C


def caminho(j, n, iw, ih, alvo):
    """Zoom e canto do recorte em cada quadro (on), numa conta que o FFmpeg e o Python leem igual. O ponto (fx, fy) da foto fica no lugar e o resto cresce em volta."""
    lw, lh, x0, y0 = recorte(iw, ih, j, alvo); u, v = (.5 if q is None else min(1, max(0, (q * t - o) / l)) for q, t, o, l in ((j["fx"], iw, x0, lw), (j["fy"], ih, y0, lh))); pr = f"min(1,on/{n})"
    z = {"entra": f"(1+{ZOOM}*{pr})", "sai": f"({1 + ZOOM}-{ZOOM}*{pr})", "desliza": f"{1 + ZOOM}", "parada": f"(1.02+.05*{pr})"}[j["mov"]]
    if j["perto"] is not None: z = f"({z}+{PERTO}*(1-pow(1-min(1,max(0,(on-{j['perto']})/7)),3)))"
    lado = (f"(1-{pr})" if j["volta"] else pr) if j["mov"] == "desliza" else f"{u:.4f}"
    return z, f"({lado}*(1-1/{z}))", f"({v:.4f}*(1-1/{z}))"


@lru_cache(None)
def _marca(arq): return hashlib.md5(Path(arq).read_bytes()).hexdigest()[:12]  # foto trocada com o mesmo nome não reaproveita o clipe velho


def sombra(arq):
    """Escurece de leve o alto e a faixa da legenda, sem borda: o texto se lê em qualquer foto e a tarja cinza some."""
    y = np.arange(1920.); sobe = lambda a, b: np.clip((y - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((y - a) / (b - a), 0, 1))
    q = np.zeros((1920, 1080, 4), np.uint8); q[..., 3] = (255 * np.maximum(.34 * (1 - sobe(330, 700)), .48 * sobe(1010, 1300) * (1 - .4 * sobe(1540, 1880))) + np.random.default_rng(1).random((1080, 1920))).astype(np.uint8).T
    arq.write_bytes(b"P7\nWIDTH 1080\nHEIGHT 1920\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n" + q.tobytes())
    return arq


def trilha(p, T):
    """Os efeitos e a hora de cada um: o ar chega antes do corte, a tensão termina na revelação, e corte com golpe ou tensão não leva ar."""
    ef = [(x[0], x[1], x[2] if len(x) > 2 else 0) for x in T.sons] + [(T.quando(x["em"], 0) if x.get("em") else float(x.get("t", 0)), x["nome"], x.get("db", 0)) for x in p.get("sons", [])]
    tensao = [T.F[n + 1] for n, f in enumerate(T.falas[:-1]) if f.get("pausa")]; cheio = [t for t, n, _ in ef if n == "golpe"] + tensao
    if nova(p): ef += [(0, "abre", 0)] + [(t, "sobe", -3) for t in tensao if t >= .8]
    return sorted([*ef, *((max(0, x - .14), "passagem", 0) for x in T.F[1:-1] if all(abs(x - t) > .4 for t in cheio))])


def montar(p, S, saida, cfg):
    tresd_max = cfg["molde_novo"]["tresd_max"]; v = json.loads((S / "v.json").read_text(encoding="utf-8"))
    if nova(p) and v.get("falado", [])[:-1] != falado(p)["frases"]: raise ErroModulo("o texto mudou depois da narração: rode o passo voz de novo")
    T = Tela(p, v); H = 900 if T.meia else 1920; F = T.F; C = T.planos = planos(p, T)

    def clipe(c):
        k, a, b, j = c; n = quadros(a, b)
        if (d3 := p["fotos"][k]).get("tresd"):  # a cena começa do zero neste plano e dura o tempo da fala
            pl = tresd3d.planos(d3["tresd"]).index(d3["plano"]); nome = S / f"d-{hashlib.md5(repr((d3['tresd'], pl, n, H, j['marcas'])).encode() + tresd3d.assinatura(d3['tresd'])).hexdigest()[:12]}.mp4"
            if not nome.exists(): tresd3d.desenhar(d3["tresd"], nome.with_suffix(".tmp.mp4"), [0] * (pl + 1), n / FPS, tam=(1080, H), fps=FPS, marcas=j["marcas"]).replace(nome)
            return nome
        arq = R / p["fotos"][k]["arq"]; iw, ih = tamanho(str(arq)); alvo = 760 if j["quadro"] and not T.meia else H
        nome = S / f"c-{hashlib.md5(repr((j, n, _marca(str(arq)), alvo, ZOOM, PERTO, 2)).encode()).hexdigest()[:12]}.mp4"
        if nome.exists(): return nome
        lw, lh, x, y = recorte(iw, ih, j, alvo); z, zx, zy = caminho(j, n, iw, ih, alvo); g1, g2 = 1350, 1350 * alvo // 1080 // 2 * 2; quina = lambda q, i, h: f"x{q}='W*({zx}+{i}/{z})':y{q}='H*({zy}+{h}/{z})'"
        mexe = f"crop={int(lw)}:{int(lh)}:{int(x)}:{int(y)},scale={g1}:{g2}:flags=lanczos,setsar=1,format=yuv444p,loop={n}:1,setpts=N/{FPS}/TB,perspective={quina(0, 0, 0)}:{quina(1, 1, 0)}:{quina(2, 0, 1)}:{quina(3, 1, 1)}:sense=source:eval=frame:interpolation=cubic,scale=1080:{alvo}:flags=bicubic"
        tom = (",gblur=sigma=7,colorchannelmixer=rr=.36:gg=.39:bb=.48" if T.meia else ",gblur=sigma=2.5,colorchannelmixer=rr=.60:gg=.62:bb=.68") if j["esc"] else ""
        if alvo == H: vf = mexe + tom
        else: vf = f"split[q][w];[w]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=9,scale=1080:1920,colorchannelmixer=rr=.50:gg=.53:bb=.62,loop={n}:1,setpts=N/{FPS}/TB[f];[q]{mexe}{tom}[m];[f][m]overlay=0:470"
        ff.ffmpeg([str(w) for w in ["-framerate", FPS, "-i", arq, "-vf", vf + ",format=yuv420p", "-frames:v", n, "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", nome.with_suffix(".tmp.mp4")]], cwd=S)
        nome.with_suffix(".tmp.mp4").replace(nome)
        return nome
    if e := abertura_tempo(p, T, C) + parte_3d(p, C, tresd_max): raise ErroModulo("; ".join(e))  # antes de gastar a montagem
    trava = Lock()  # a placa desenha um plano 3D por vez

    def feito(c):
        if not p["fotos"][c[0]].get("tresd"): return clipe(c)
        with trava: return clipe(c)
    igual = lambda c: repr((c[0], quadros(c[1], c[2]), c[3])); unicos = {igual(c): c for c in C}  # dois planos iguais não podem ser gravados ao mesmo tempo no mesmo arquivo
    with ThreadPoolExecutor(2) as ex: prontos = dict(zip(unicos, ex.map(feito, unicos.values())))
    arqs = [prontos[igual(c)] for c in C]
    T.legendas()
    if T.meia: T.produto()
    else:
        T.por(0, T.FIM, "Marca", 236, p.get("conta", "@cortesecreto.br"))
        for c in C:  # foto de outro lugar, bicho ou pessoa diz isso na tela durante todo o plano
            if av := p["fotos"][c[0]].get("aviso"): w = int(largura(av, 42)) + 60; T.des(c[1], c[2], 540, T.Y["aviso"], PRETO, ret(min(w, 860), 66, 20), ef="\\1a&H48&", cam=3); T.por(c[1], c[2], "Rot", T.Y["aviso"] - 2, av, fs=42, larg=800)
    for c in p["cenas"]: T.cena(c)
    cred = lambda k: "Ilustração 3D nossa" if p["fotos"][k].get("tresd") else f"Foto: {p['fotos'][k]['autor']}, {p['fotos'][k]['licenca']}" if not p["fotos"][k].get("credito") else p["fotos"][k]["credito"]
    for c in C:
        if not (T.meia and c[3]["esc"]): T.por(c[1], c[2], "Cred", T.Y["cred"], cred(c[0]))
    (S / "t.ass").write_text(T.texto(), encoding="utf-8")
    B = len(arqs); g = [f"[{k}:v]{'' if T.meia else COR + ',format=yuv420p,'}setpts=N/{FPS}/TB,setsar=1[t{k}]" for k in range(B)] + ["".join(f"[t{k}]" for k in range(B)) + f"concat=n={B}:v=1[top]"]
    ent = [z for s in arqs for z in ("-i", s)] + ["-i", S / "n.wav", "-i", S / "ef.wav"]
    if T.meia:
        q = quadros(0, T.T[0]); ent += ["-i", KIT / "base.mp4"]; vel = T.T[0] / 20.35
        g += [f"[{B + 2}:v]trim=end=20.35,crop=1080:754:0:1166,setpts={vel:.4f}*(PTS-STARTPTS),fps={FPS},trim=end_frame={q},setpts=N/{FPS}/TB,tpad=stop_mode=add:color=0xEDEDF1:stop_duration={T.FIM - T.T[0] + 1},trim=end_frame={quadros(0, T.FIM)},setsar=1,format=yuv420p[bai]", "[top]pad=1080:1166:0:0:0x05080C[a];[a][bai]vstack[base]"]
    else: ent += ["-i", sombra(S / "sombra.pam")]; g.append(f"[{B + 2}:v]loop=-1:1,setpts=N/{FPS}/TB,{COR},format=yuva420p[som];[top][som]overlay=0:0:shortest=1[base]")
    letras = LETRAS.as_posix().replace(":", "\\:"); g.append(f"[base]ass=t.ass:fontsdir='{letras}',format=yuv420p[v]")
    g.append(f"[{B}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,apad=whole_dur={T.FIM}[n];[n][{B + 1}:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000[a2]")
    sons.trilha([x for x in trilha(p, T) if x[0] < T.FIM - .3], T.FIM, cfg["molde_novo"]["sons_db"], S / "ef.wav")
    ff.ffmpeg([str(x) for x in [*ent, "-filter_complex", ";".join(g), "-map", "[v]", "-map", "[a2]", "-t", T.FIM, *([] if T.meia else ["-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]), "-c:v", "libx264", "-preset", "veryfast", "-b:v", "5M" if T.meia else "6M", "-maxrate", "8M", "-bufsize", "10M", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", saida]], cwd=S)
    ult = v["frases"][-1]
    ficha = {"id": p["id"], "conta": p.get("conta", "@cortesecreto.br"), "formato": "produto" if T.meia else "dados", "criador": "sem criador (dados oficiais)", "monetizacao": p["monetizacao"], "idioma": "pt-BR", "duracao_s": round(ff.sondar(saida)["duracao"], 2),
             "molde_novo": True, "embalagem": {"formato_casa": p.get("formato_casa", "")}, "cta": {"tipo": p.get("pedido", "comentar"), "falado_em_s": round(ult["ini"], 2)}, "conducao": "tela", "voz": {"motor": "piper", "voz": "pt_BR-faber-medium", "licenca": "dados da voz faber em CC0; modelo de partida treinado com Hi-Fi TTS, CC BY 4.0"},
             "roteiro": [f["pt"] for f in p["falas"]], "fontes": p["fontes"], "fotos": p["fotos"], "descricao": p.get("descricao", ""), "entrada_mestre": p.get("entrada_mestre", "")}
    ficha["motivos"] = reprova(p, T, saida, cfg); ficha["status"] = "reprovado" if ficha["motivos"] else "em revisão"; ficha["ao_postar"] = ["ligar Conteúdo gerado por IA", "verificação de música", "verificação de conteúdo", "conferir o @ da conta"]
    ff.ffmpeg(["-i", saida, "-frames:v", 1, "-q:v", 2, saida.with_name(saida.stem + "_capa.jpg")]); folha(saida, C)
    saida.with_suffix(".json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1), encoding="utf-8")
    return T


def reprova(p, T, saida, cfg):
    """O vídeo pronto, medido: antes isto só aparecia na tela e o arquivo saía como bom."""
    i, som, a = ff.sondar(saida), ff.medir_som(saida), cfg["audio"]; e = gates.movimento(cfg, {**p, "molde_novo": True}, ff.parados(saida, cfg["molde_novo"]["parado_max_s"]), ff.comeco_mexe(saida) if vale_abertura(p) else None)
    if nova(p) and not T.meia and not p.get("prova"): e += gates.centralizado(cfg, T.texto()) + ([] if 61 <= i["duracao"] <= 65.1 else [f"o vídeo tem {i['duracao']:.1f} s; o padrão é de 61 a 65 s"])
    if (i["largura"], i["altura"]) != (1080, 1920): e.append(f"resolução {i['largura']}x{i['altura']}")
    if abs(som["input_i"] - a["lufs"]) > a["lufs_tolerancia"]: e.append(f"volume em {som['input_i']:.1f} LUFS; o certo é {a['lufs']}")
    if som["input_tp"] > a["pico_max_db"] + .1: e.append(f"pico de som em {som['input_tp']:.1f} dB")
    return e


def folha(video, C):
    """Uma imagem por lote de 15 planos, com o meio de cada um: é o que se olha, frase por frase, antes de mostrar o vídeo."""
    for antiga in video.parent.glob(f"{video.stem}_folha*.jpg"): antiga.unlink()
    for k in range(0, len(C), 15):
        q = [round((c[1] + c[2]) / 2 * FPS) for c in C[k:k + 15]]
        ff.ffmpeg(["-i", video, "-vf", f"select='{'+'.join(f'eq(n,{x})' for x in q)}',scale=360:-2,tile=5x3", "-frames:v", 1, "-q:v", 3, video.with_name(f"{video.stem}_folha{k // 15 + 1}.jpg")])


def envio(p, video, mb=9.6):
    """Cópia que cabe nos 10 MB do envio pelo navegador, com a maior nitidez que o tamanho deixa."""
    saida = R / "saida/envio" / f"{p['id'][11:]}.mp4"; saida.parent.mkdir(parents=True, exist_ok=True); dur = ff.sondar(video)["duracao"]; taxa = int(mb * 8e6 / dur / 1000 - 112)
    for passo in (1, 2): ff.ffmpeg(["-i", video, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{taxa}k", "-maxrate", "3500k", "-bufsize", "5000k", "-pass", passo, "-passlogfile", f"envio-{saida.stem}", *(["-an", "-f", "null", "NUL"] if passo == 1 else ["-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", saida])], cwd=saida.parent)
    for resto in saida.parent.glob(f"envio-{saida.stem}-*.log*"): resto.unlink()
    return saida


if __name__ == "__main__":
    from .pipeline import Projeto
    p = ler(sys.argv[1]); S = R / "saida/trabalho/dados" / p["id"]; S.mkdir(parents=True, exist_ok=True); cfg = Projeto().cfg
    if e := conferir(p, cfg["molde_novo"].get("tresd_liberado")): print(p["id"], "REPROVADO", *e, sep="\n  "); sys.exit(1)
    for x in avisos(p): print("  aviso:", x)
    SAI = R / ("saida/prova" if p.get("prova") else "saida/revisao") / f"{p['id']}.mp4"
    if sys.argv[2] == "voz":
        v, ruins = gravar_voz(p, S, cfg); print(p["id"], round(v["duracao"] + 1.1, 1), "s", len(v["frases"]), "frases"); [print("   ", *r, sep=" | ") for r in ruins]
        if ruins and not p.get("voz_conferida"): print("  REPROVADO voz: palavra trocada ou engolida; corrija, ou ouça e marque voz_conferida: true"); sys.exit(1)
    elif sys.argv[2] == "envio":
        if (m := json.loads(SAI.with_suffix(".json").read_text(encoding="utf-8")).get("motivos")): print("  REPROVADO", *m, sep="\n  "); sys.exit(1)
        if m := gates.leitura(R, p.get("conta", "@cortesecreto.br")): print("  REPROVADO", *m, sep="\n  "); sys.exit(1)
        x = envio(p, SAI); print(x, round(x.stat().st_size / 1e6, 2), "MB")
    else:
        montar(p, S, SAI, cfg); m = json.loads(SAI.with_suffix(".json").read_text(encoding="utf-8"))["motivos"]
        print(p["id"], ff.sondar(SAI), ff.medir_som(SAI), "movimento no 1º segundo:", round(ff.comeco_mexe(SAI), 2))
        if m: print("  REPROVADO", *m, sep="\n  "); sys.exit(1)
