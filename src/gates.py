"""Travas obrigatórias. Cada função devolve a lista de motivos de reprovação."""
import re
from pathlib import Path
from datetime import date
from urllib.parse import urlparse

LIBERADAS = ("permitida", "com_condicoes")
ORDEM = "decisao_do_dono"  # o criador não publicou regra; o dono do canal decidiu usar e assume o risco
OFICIAL = "material oficial"  # imagem que a própria empresa oferece para baixar
ISCA = r"n[ãa]o vai acreditar|\bchocante\b|\burgente\b|vai mudar tudo|\bbomba\b"
CRIME = r"\b(fraud\w+|corrup\w+|crimin\w+|golp(?:e|ista)s?|roub(?:o|ou|ar|ada)s?|estelionat\w+|ass[ée]di\w+|agress\w+|agredi\w+|preso|presa)\b"
PESSOAL = [(r"\(?\b\d{2}\)?\s?9?\d{4}[-\s]\d{4}\b", "telefone"), (r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b", "CPF"),
           (r"[\w.+-]+@[\w-]+\.[\w.]+", "e-mail"), (r"\b\d{5}-\d{3}\b", "CEP")]


def _host(url):
    p = urlparse(str(url or ""))
    return (p.hostname or "").lower() if p.scheme in ("http", "https") else ""


def _mesmo(url):
    p = urlparse(str(url or "").strip().lower())
    return (p.hostname or "").removeprefix("www.").removeprefix("m.") + p.path.rstrip("/")


def _data(d):
    return d if isinstance(d, date) else date.fromisoformat(str(d))


def politica(nome, criador):
    """Sem política de cortes clara, o criador não é usado."""
    if not criador:
        return [f"criador '{nome}' não está em criadores.yaml"]
    p, erros = criador.get("politica"), []
    if p == "proibida":
        return [f"{criador['nome']} proíbe cortes"]
    if p == ORDEM:
        o = criador.get("ordem") or {}
        if not o.get("por") or not o.get("em"):
            erros.append(f"{criador['nome']}: a decisão do dono precisa dizer quem decidiu e quando (ordem: por, em)")
        if not criador.get("condicoes"):
            erros.append(f"política de {criador['nome']} tem condições, mas elas não estão escritas")
        if not criador.get("arroba"):
            erros.append(f"{criador['nome']} sem o @ que vai no crédito")
        return erros
    if p not in LIBERADAS:
        return [f"política de cortes de {criador['nome']} ainda não foi confirmada"]
    if not _host(criador.get("politica_fonte")) or not criador.get("verificada_em"):
        erros.append(f"política de {criador['nome']} sem link ou sem data de verificação")
    if p == "com_condicoes" and not criador.get("condicoes"):
        erros.append(f"política de {criador['nome']} tem condições, mas elas não estão escritas")
    if not criador.get("arroba"):
        erros.append(f"{criador['nome']} sem o @ que vai no crédito")
    return erros


def pagamento(cfg, pauta, criador, hoje=None):
    """Ou o TikTok paga (recompensas) ou o criador paga (campeonato). Nunca os dois no mesmo vídeo."""
    tipo, erros, hoje = pauta["monetizacao"], [], hoje or date.today()
    if tipo not in cfg["monetizacao"]["tipos"]:
        return [f"monetizacao '{tipo}' não existe; use {', '.join(cfg['monetizacao']['tipos'])}"]
    if tipo == "recompensas" and pauta["conducao"] == "texto" and not cfg["monetizacao"]["so_texto_vale"]:
        erros.append("sem voz nossa não entra nas Recompensas: o TikTok trata trecho de outra pessoa só com texto por cima como não original")
    if ((criador or {}).get("tipo") == "oficial") != (tipo == "nenhuma"):
        erros.append("material oficial de empresa só entra em vídeo que não rende dinheiro: use monetizacao: nenhuma" if tipo != "nenhuma" else "monetizacao 'nenhuma' é só para material oficial de empresa")
    camp = (criador or {}).get("campeonato") or {}
    if camp:  # a autorização destes criadores é o próprio campeonato
        if not camp.get("inscrito"):
            erros.append(f"falta a inscrição no campeonato de {criador['nome']}: é ela que dá a autorização")
        if camp.get("ate") and hoje > _data(camp["ate"]) or camp.get("de") and hoje < _data(camp["de"]):
            erros.append(f"o campeonato de {criador['nome']} não está aberto hoje")
        if tipo == "recompensas":
            erros.append("a autorização deste criador vem de campeonato pago, e promoção paga não entra no Programa de Recompensas")
    elif tipo == "campeonato":
        erros.append("o criador não tem campeonato cadastrado")
    return erros


def regras(pauta, criador, hoje=None, publicar=False):
    """O que o próprio criador escreveu sobre cortes: espera depois do episódio e, para publicar, o link no nosso perfil."""
    r, erros, hoje = (criador or {}).get("regras") or {}, [], hoje or date.today()
    perfil = r.get("perfil") or {}
    if publicar and perfil and not perfil.get("feito"):
        erros.append(f"{criador['nome']} exige {perfil['link']} no perfil da nossa conta")
    if not (espera := r.get("espera_h")):
        return erros
    for n, f in enumerate(pauta["fontes"], 1):
        try:
            dias = (hoje - _data(f.get("publicado_em"))).days
        except ValueError:
            erros.append(f"fonte {n}: falta publicado_em (AAAA-MM-DD); {criador['nome']} pede {espera} h de espera")
            continue
        if (dias - 1) * 24 < espera:  # sem a hora exata, o primeiro dia não conta
            erros.append(f"fonte {n}: {criador['nome']} pede {espera} h depois do episódio antes de publicar cortes")
    return erros


def conducao(cfg, p):
    """O vídeo é nosso e o trecho original é a prova: dá para conferir na pauta, antes de montar."""
    m, erros = cfg["monetizacao"], []
    nossas = [bool(t["narracao"]) for t in p["trechos"]]
    if p["conducao"] == "texto":  # podcast: só se ouve quem fala; o nosso comentário vai escrito no painel
        ditos = [t["comentario"] for t in p["trechos"]]
        if (n := len(set(filter(None, ditos)))) < m["comentarios_min"]:
            erros.append(f"corte cru: {n} comentários nossos; o formato pede ao menos {m['comentarios_min']}")
        if not ditos[0] or not ditos[-1]:
            erros.append("o nosso comentário precisa abrir e fechar o vídeo")
        erros += [f"trecho {n}: comentário com mais de {m['comentario_palavras']} palavras não dá tempo de ler" for n, d in enumerate(ditos, 1) if len(d.split()) > m["comentario_palavras"]]
    else:
        if p["conducao"] == "tela":
            erros += [f"trecho {n}: podcast não leva voz de IA por cima; a narração precisa de cartela e de imagens próprias" for n, t in enumerate(p["trechos"], 1) if t["narracao"] and not t["cartela"] and not t.get("cenas")]
        if sum(nossas) < m["narracoes_min"]:
            erros.append(f"corte cru: {sum(nossas)} narrações nossas; o formato pede ao menos {m['narracoes_min']}")
        if p.get("molde_novo") and not p.get("oficial"):  # MILHOES.md e AUDITORIA_ESPECTADOR.md: o momento real abre, a nossa leitura fecha
            if nossas[0]:
                erros.append("o vídeo precisa abrir na fala original, com som; a nossa voz vem depois")
            if not nossas[-1]:
                erros.append("a nossa narração precisa fechar o vídeo")
        elif not nossas[0] or not nossas[-1]:
            erros.append("a nossa narração precisa abrir e fechar o vídeo")
        if all(nossas) and not p.get("oficial"):
            erros.append("falta o trecho original que prova o que contamos")
    if not p["tese"].strip():
        erros.append("falta a tese: a nossa leitura do momento em uma frase")
    if not p["cta"] and not p["pergunta"].strip().endswith("?"):
        erros.append("falta a pergunta que fecha o vídeo")
    return erros


def embalagem(cfg, p):
    """MILHOES.md, 29/12/2026: promessa, prova de demanda e formato da casa são decididos antes do roteiro."""
    if not p.get("molde_novo"):
        return []
    e, casa, erros = p["embalagem"], cfg["molde_novo"]["formatos_casa"], []
    if not e["promessa"]:
        erros.append("embalagem: falta a promessa que título e capa fazem e o vídeo cumpre")
    if not re.search(r"https?://\S+", e["demanda"]):
        erros.append("embalagem: falta a prova de demanda, com link")
    elif not re.search(r"\d[\d.,]*\s*(mil|milh\w+)?\s*(de )?(visualiza|curtida|views)", e["demanda"], re.I) and not re.search(r"\bnão prova", e["demanda"], re.I):
        erros.append("embalagem: a demanda pede o número do vídeo que estourou (visualizações ou curtidas); se não há, escreva que não prova e por que a pauta vale mesmo assim")
    if e["formato_casa"] not in casa:
        erros.append(f"embalagem: formato_casa precisa ser um destes: {', '.join(casa)}")
    return erros


def enquadre(cfg, p):
    """Cena ampliada demais fica borrada e corta o rosto."""
    if not p.get("molde_novo"):
        return []
    teto, base = cfg["molde_novo"]["ampliacao_max"], 1920 / 1080
    erros = [f"trecho {n}: cena em {i['em']:.1f} s ampliada {base * i['zoom']:.1f} vezes; o máximo é {teto}" for n, t in enumerate(p["trechos"], 1)
             for i in t["imagens"] if not i.get("foto") and base * i["zoom"] > teto + .01]
    perto = max([z["escala"] for z in p.get("zooms") or []] + [1])
    for lado, larg, alt in (("cheio", 1080, 1920), ("cima", 1080, 960), ("baixo", 1080, 960)):
        if (b := p["quadro"].get(lado)) or lado == "cheio":
            b = b or [0, 0, 1, 1]
            k = max(alt / (b[3] * 1080), larg / (b[2] * 1920)) * perto
            if k > teto + .01:
                erros.append(f"quadro.{lado} amplia a fala original {k:.1f} vezes, contando os zooms; o máximo é {teto}")
    return erros


def animacoes(cfg, p):
    """VISUAL.md, 29/12/2026: comparação disputa na tela e número dito se move; enfeite sem função não entra."""
    from .animacao import faltas, partes, tempos
    com = [(n, t["animacao"]) for n, t in enumerate(p["trechos"], 1) if t.get("animacao")]
    erros = [f"trecho {n}: {e}" for n, a in com for e in faltas(a)]
    if p.get("molde_novo") and not any(t.get("cenas") for t in p["trechos"]) and len(com) < cfg["molde_novo"]["animacoes_min"]:
        erros.append("falta uma animação que explique uma ideia do vídeo (campo animacao num trecho de narração)")
    for n, a in com if p.get("molde_novo") else []:
        if faltas(a):
            continue
        ditas = [{"p": w, "ini": k} for k, w in enumerate(p["trechos"][n - 1]["narracao"].split())]
        if len(a.get("na") or []) != partes(a):
            erros.append(f"trecho {n}: ponha em animacao.na as {partes(a)} palavras da narração em que cada elemento aparece")
        elif not tempos(a, ditas):
            erros.append(f"trecho {n}: as palavras de animacao.na precisam estar na narração, nesta ordem: {', '.join(map(str, a['na']))}")
    return erros


def cena_por_frase(cfg, p):
    """Toda frase nossa tem na tela o que ela diz (FALTAS_E_CORRECOES.md, 3). Foto de fundo solta reprova: correção do Matheus em 29/12/2026."""
    if not p.get("molde_novo"):
        return []
    from .animacao import chave
    from .cenas import CENAS, MARCAS
    m, erros = cfg["molde_novo"], []
    if any(t.get("cenas") for t in p["trechos"]) and not (cfg["canal"]["contas"].get(p["conta"]) or {}).get("personagem"):
        erros.append(f"a {p['conta']} não tem personagem próprio: as cenas desenhadas são do Segredo, de outra conta")
    todas = [c.get("cena") for t in p["trechos"] for c in t.get("cenas") or []]
    erros += [f"cena {c} aparece {todas.count(c)} vezes; o máximo é {m['cena_max']}: a mesma cena repetida arrasta" for c in dict.fromkeys(todas) if todas.count(c) > m["cena_max"]]
    for n, t in enumerate(p["trechos"], 1):
        if not t["narracao"]:
            continue
        ditas = [(chave(w), k) for k, f in enumerate(_frases(t["narracao"])) for w in f.split()]
        if t.get("cenas"):
            onde, vistas, antes = 0, set(), len(erros)
            for c in t["cenas"]:
                nome, quando = c.get("cena"), [chave(w) for w in c.get("quando") or []]
                if nome not in CENAS:
                    erros.append(f"trecho {n}: a cena '{nome}' não existe; use {', '.join(CENAS)}")
                    break
                if not MARCAS[nome][0] <= len(quando) <= MARCAS[nome][1]:
                    erros.append(f"trecho {n}: a cena {nome} pede de {MARCAS[nome][0]} a {MARCAS[nome][1]} palavras em quando")
                for w in quando:
                    k = next((k for k in range(onde, len(ditas)) if ditas[k][0] == w), None)
                    if k is None:
                        erros.append(f"trecho {n}: '{w}' não é dita na narração, nesta ordem (cena {nome})")
                        break
                    vistas.add(ditas[k][1])
                    onde = k + 1
            erros += [f"trecho {n}: frase sem nada na tela que a mostre: {f[:60]}" for k, f in enumerate(_frases(t["narracao"])) if k not in vistas and len(erros) == antes]
            continue
        if not t["imagens"]:
            erros.append(f"trecho {n}: a nossa voz corre sem cena nem imagem do que ela diz; ponha cenas ou imagens")
        onde = 0
        for i in t["imagens"]:
            nome = str(i.get("foto") or f"cena em {i.get('em')}")
            k = next((k for k in range(onde, len(ditas)) if i.get("na") and ditas[k][0] == chave(i["na"])), None)
            if k is None:
                erros.append(f"trecho {n}: {nome} está solta; diga em na a palavra da narração em que ela entra, ou troque por uma cena desenhada")
                continue
            onde, frase = k + 1, {w[:5] for w, f in ditas if f == ditas[k][1] and len(w) >= 4}
            if not frase & {chave(w)[:5] for w in str(i.get("mostra") or "").split()}:
                erros.append(f"trecho {n}: {nome} não mostra o que a frase diz; em mostra, descreva o que aparece com a palavra falada")
    return erros


def roteiro(cfg, p):
    """FALTAS_E_CORRECOES.md, 29/12/2026: frase curta, e o fim retoma o começo para o vídeo emendar quando repete."""
    if not p.get("molde_novo"):
        return []
    teto, erros = cfg["molde_novo"]["frase_max"], []
    nossas = [t["narracao"] for t in p["trechos"] if t["narracao"]]
    for f in (f for t in nossas for f in _frases(t) if len(f.split()) > teto):
        erros.append(f"frase de {len(f.split())} palavras; o máximo é {teto}: {f[:50]}...")
    raiz = lambda t: {w[:4] for w in _palavras(t, p["idioma"]) if len(w) >= 5}
    if nossas and not raiz(p["gancho"]) & raiz(" ".join(_frases(nossas[-1])[-2:])):
        erros.append("o fim não retoma o começo: a última frase precisa voltar a uma ideia do gancho")
    return erros


def movimento(cfg, p, parados, comeco=None):
    """NUNCA_ESTATICO.md e INTRO_3D.md: medido no vídeo pronto."""
    if not p.get("molde_novo"): return []
    lento = comeco is not None and p["id"][:10] >= "2026-12-31" and comeco < cfg["molde_novo"]["comeco_min"]
    return [f"tela parada por {d:.1f} s em {a:.1f} s" for a, d in parados] + ([f"o primeiro segundo quase não se mexe ({comeco:.1f}); comece com a imagem já andando"] if lento else [])


def abertura(cfg, p, ps):
    """No vídeo montado: a fala real abre e ocupa a parte mínima."""
    if not p.get("molde_novo") or p.get("oficial"):
        return []
    m, total, erros = cfg["molde_novo"], ps[-1]["t1"], []
    um = next((x["t0"] for x in ps if x["voz"]), total)
    if not m["abertura_s"][0] <= um <= m["abertura_s"][1]:
        erros.append(f"a fala original abre por {um:.1f} s; o molde pede de {m['abertura_s'][0]} a {m['abertura_s'][1]} s")
    deles = sum(x["t1"] - x["t0"] for x in ps if not x["voz"])
    if deles < total * m["original_min"]:
        erros.append(f"fala original em {deles / total:.0%} do vídeo; o mínimo é {m['original_min']:.0%}")
    return erros


def imagem_real(p):
    """Tela só com arte criada não segura ninguém: toda narração corre sobre foto ou cena real (ordem de 26/12/2026)."""
    erros = []
    for n, t in enumerate(p["trechos"], 1):
        if p["conducao"] == "tela" and t["narracao"] and not t["imagens"] and not (p.get("molde_novo") and t.get("cenas")):
            erros.append(f"trecho {n}: narração sem imagem real; ponha em imagens fotos ou cenas do assunto")
        for i in t["imagens"]:
            if not i.get("foto"):
                if "em" not in i:
                    erros.append(f"trecho {n}: cada imagem precisa de foto ou do tempo (em) no original")
                continue
            if not i["_arquivo"].is_file():
                erros.append(f"trecho {n}: não achei a foto {i['foto']}")
            if not _host(i.get("url")) or not i.get("autor") or not i.get("licenca"):
                erros.append(f"trecho {n}: a foto {i['foto']} precisa de url, autor e licenca")
            elif i["licenca"] == OFICIAL and p.get("oficial"):
                continue
            elif not re.match(r"(CC0|CC BY \d|Domínio público)", str(i["licenca"])):
                erros.append(f"trecho {n}: a licença da foto {i['foto']} não libera este uso: {i['licenca']}")
    return erros


def capa_real(p):
    """Capa e primeiro quadro mostram o assunto: em vídeo de jogo, o próprio jogo, nunca foto genérica (THUMBNAIL.md, ordem de 28/12/2026)."""
    if not p.get("oficial"):
        return []
    erros, capa = [], p["capa"].get("_arquivo")
    if capa and capa.parent not in {Path(a).parent for a in p["_arquivos"]}:
        erros.append("capa genérica: use imagem oficial do próprio jogo")
    um = next((t["imagens"][0] for t in p["trechos"] if t["imagens"]), None)
    if um and um.get("foto") and um["licenca"] != OFICIAL:
        erros.append("o primeiro quadro precisa mostrar o próprio jogo, não foto genérica")
    return erros


def ritmo_imagem(cfg, p, ps, falas=()):
    """Imagem parada demais vira apresentação de slides. Com na, cada imagem fica o tempo que a fala dá a ela: mede a mais longa, não a média."""
    from .animacao import tempos
    teto, erros = cfg["molde_novo"]["imagem_max_s"] if p.get("molde_novo") else cfg["montagem"]["imagem_max_s"], []
    for x in ps:
        imgs = p["trechos"][x["trecho"]]["imagens"] if x["voz"] else []
        if not imgs:
            continue
        maior, ditas = (x["t1"] - x["t0"]) / len(imgs), [f for f in falas if f["nossa"] and x["t0"] - .01 <= f["ini"] < x["t1"]]
        if ditas and all(i.get("na") for i in imgs):
            pontos = [x["t0"], *tempos({"na": [i["na"] for i in imgs]}, ditas)[1:], x["t1"]]
            maior = max(z - a for a, z in zip(pontos, pontos[1:]))
        if maior > teto:
            erros.append(f"trecho {x['trecho'] + 1}: imagem de {maior:.1f} s; o máximo é {teto} s, ponha mais imagens")
    return erros


def gestos(cfg, p, roteiro):
    """Dentro de uma cena desenhada também acontece algo a cada poucos segundos: conta a entrada da cena e cada palavra que faz algo entrar."""
    teto, erros = cfg["molde_novo"]["imagem_max_s"], []
    for nome, a, z, marcas, _ in roteiro:
        pontos = sorted({a, *(x for x in marcas if a < x < z), z})
        maior = max(y - x for x, y in zip(pontos, pontos[1:]))
        if maior > teto:
            erros.append(f"cena {nome}, em {a:.1f} s: {maior:.1f} s sem nada novo na tela; o máximo é {teto} s")
    return erros


def fonte_repetida(cfg, p, ps, usados):
    """A mesma fala em dois vídeos da conta é conteúdo reaproveitado. usados: [{id, arquivo, trechos: [(início, fim)]}] do que já foi aprovado."""
    if not p.get("molde_novo"):
        return []
    total, soma, de = ps[-1]["t1"], 0, set()
    for t in (t for t in p["trechos"] if t["fim"]):
        arq, dentro = str(p["fontes"][t["fonte"]].get("arquivo")), []
        for u in usados:
            for a, z in u["trechos"] if u["arquivo"] == arq else []:
                a, z = max(a, t["ini"]), min(z, t["fim"])
                if z > a:
                    dentro.append((a, z))
                    de.add(u["id"])
        fim = 0
        for a, z in sorted(dentro):
            soma += max(z - max(a, fim), 0)
            fim = max(fim, z)
    teto = cfg["molde_novo"]["fonte_repetida_max"]
    return [f"{soma:.1f} s de fala já publicada em {', '.join(sorted(de))}: {soma / total:.0%} do vídeo; o máximo é {teto:.0%}"] if soma / total > teto else []


def oficial(cfg, p, ps):
    """Imagem oficial de jogo é evidência do que contamos, não o vídeo: ocupa no máximo a parte definida em config.yaml."""
    if not p.get("oficial"):
        return []
    total, deles = ps[-1]["t1"], 0.0
    for x in ps:
        i = p["trechos"][x["trecho"]]["imagens"]
        deles += (x["t1"] - x["t0"]) * (sum(not k.get("foto") or k["licenca"] == OFICIAL for k in i) / len(i) if i else 1)
    teto = cfg["monetizacao"]["oficial_max"]
    return [f"imagem oficial em {deles / total:.0%} do vídeo; o máximo é {teto:.0%}"] if deles > total * teto + .05 else []


def proporcao(cfg, ps, comentarios=None):
    """O mesmo, medido no vídeo montado: duração, parte com condução nossa e tamanho de cada trecho original.

    comentarios: em podcast, o texto do painel em cada trecho, que faz o papel da narração."""
    m, total, erros = cfg["monetizacao"], ps[-1]["t1"], []
    a, b = m["duracao"]
    if not a <= total <= b:
        erros.append(f"duração de {total:.1f} s; o formato monetizável vai de {a} a {b} s")
    if comentarios:
        com = sum(p["t1"] - p["t0"] for p in ps if comentarios[p["trecho"]])
        if com < total * m["comentario_min"]:
            erros.append(f"comentário nosso em {com / total:.0%} do vídeo; o mínimo é {m['comentario_min']:.0%}")
        seguido, atual = 0.0, None
        for p in ps:
            dito = comentarios[p["trecho"]]
            seguido, atual = (seguido if dito == atual else 0.0) + p["t1"] - p["t0"], dito
            if seguido > m["trecho_max_s"]:
                erros.append(f"mais de {m['trecho_max_s']} s sem comentário novo: divida o trecho")
                break
        return erros
    narrado = sum(p["t1"] - p["t0"] for p in ps if p["voz"])
    if narrado < total * m["narracao_min"]:
        erros.append(f"narração nossa em {narrado / total:.0%} do vídeo; o mínimo é {m['narracao_min']:.0%}")
    seguido = 0.0
    for p in ps:
        seguido = 0.0 if p["voz"] else seguido + p["t1"] - p["t0"]
        if seguido > m["trecho_max_s"]:
            erros.append(f"trecho original de mais de {m['trecho_max_s']} s seguidos: divida com comentário nosso")
            break
    return erros


def _janelas(t, n=4):
    ps = re.findall(r"\w+", t.lower())
    return {tuple(ps[i:i + n]) for i in range(len(ps) - n + 1)}


def assinatura(p):
    """O desenho do vídeo: ordem de narração, cartela e trecho."""
    return p["formato"] + ":" + "".join("C" if t["cartela"] else "N" if t["narracao"] else "T" if t["comentario"] else "o" for t in p["trechos"])


def sequencia(p):
    return [c.get("cena") for t in p["trechos"] for c in t.get("cenas") or []]


def leitura(raiz, conta):
    """MELHORIA_SISTEMA.md, 1: sem ler as métricas do que já saiu na conta, vídeo novo não é aprovado."""
    import csv
    import time
    velho = lambda r: not r["video"].isdigit() or time.time() - (int(r["video"]) >> 32) > 48 * 3600  # o número do vídeo guarda a hora em que ele saiu; antes de dois dias a retenção ainda não diz nada
    arq = raiz / "registro" / "videos.csv"
    if not arq.exists():
        return []
    with open(arq, encoding="utf-8", newline="") as f:
        faltam = [r["id"] or r["video"] for r in csv.DictReader(f, delimiter=";") if r["conta"] == conta and not r.get("medido_em") and not str(r.get("verificacao", "")).startswith("apagado") and velho(r)]
    return [f"{len(faltam)} vídeo(s) da {conta} sem leitura de métricas ({', '.join(faltam[:3])}): leia no TikTok Studio e rode registro antes de aprovar outro"] if faltam else []


def repetido(cfg, p, anteriores):
    """Mesmo molde trocando só o trecho é produção em massa. `anteriores`: fichas aprovadas, da mais nova para a mais velha."""
    erros, meu = [], _janelas(" ".join(t["narracao"] or t["comentario"] for t in p["trechos"]))
    if anteriores and anteriores[0].get("assinatura") == assinatura(p):
        erros.append(f"mesma estrutura do último vídeo aprovado ({anteriores[0]['id']}): varie a ordem ou as cartelas")
    if p.get("nova"):  # auditoria de 28/12/2026: o molde também não volta na mesma conta dentro da janela, nem o começo do gancho
        meus = [f for f in anteriores if f.get("conta", p["conta"]) == p["conta"]][:cfg["monetizacao"]["molde_janela"]]
        if sum(f.get("assinatura") == assinatura(p) for f in meus) >= cfg["monetizacao"]["molde_max"]:
            erros.append(f"molde repetido: esta estrutura já saiu {cfg['monetizacao']['molde_max']} vezes nos últimos {len(meus)} vídeos da conta")
        g2 = lambda t: " ".join(re.findall(r"\w+", str(t).lower())[:2])
        erros += [f"gancho começa igual ao de {f['id']}" for f in meus if g2(p["gancho"]) and g2(f.get("gancho")) == g2(p["gancho"])]
    if cenas := sequencia(p):  # trocar o texto e repetir as mesmas cenas na mesma ordem também é molde
        import difflib
        erros += [f"mesmas cenas desenhadas de {f['id']}, na mesma ordem: varie" for f in anteriores
                  if f.get("cenas") and difflib.SequenceMatcher(None, cenas, f["cenas"], autojunk=False).ratio() > cfg["molde_novo"]["cenas_parecidas"]]
    abre = " ".join(re.findall(r"\w+", (p["trechos"][0]["narracao"] or p["trechos"][0]["comentario"]).lower())[:4])
    for f in anteriores:
        dele = " ".join(f.get("roteiro") or [])
        if meu and len(meu & _janelas(dele)) / len(meu) > cfg["monetizacao"]["parecido_max"]:
            erros.append(f"roteiro parecido demais com o de {f['id']}")
        if abre and dele.lower() and " ".join(re.findall(r"\w+", dele.lower())[:4]) == abre:
            erros.append(f"abertura igual à de {f['id']}")
    return erros


def origem(cfg, pauta, criador):
    """A matéria-prima é a live ou o episódio original, nunca uma conta de cortes."""
    erros, canais = [], {_mesmo(c) for c in (criador or {}).get("canais") or []}
    if not pauta["fontes"]:
        erros.append("pauta sem fonte")
    for n, f in enumerate(pauta["fontes"], 1):
        host = _host(f.get("url"))
        if not host:
            erros.append(f"fonte {n}: falta o link da live ou do episódio original")
        elif any(host == b or host.endswith("." + b) for b in cfg["direitos"]["fontes_barradas"]):
            erros.append(f"fonte {n}: {host} é rede de cortes, não a origem")
        if not f.get("canal") or _mesmo(f["canal"]) not in canais:
            erros.append(f"fonte {n}: o canal não está entre os oficiais do criador em criadores.yaml")
        if not f.get("plataforma"):
            erros.append(f"fonte {n}: falta a plataforma, que entra no crédito")
    return erros


def _palavras_de(x, fora=("cena", "quando", "na", "tipo", "alvo", "icones", "legenda", "volta")):
    """Tudo o que uma cena ou animação escreve na tela, sem os campos que só dizem quando e como."""
    if isinstance(x, dict):
        return [w for k, v in x.items() if k not in fora for w in _palavras_de(v)]
    return [w for v in x for w in _palavras_de(v)] if isinstance(x, (list, tuple)) else [str(x)] if x not in (None, True, False, "") else []


def textos(p):
    return [("resumo", p["resumo"]), ("tese", p["tese"]), ("gancho", p["gancho"]), *((f"contexto {n}", c["texto"]) for n, c in enumerate(p["contexto"], 1)),
            *((f"trecho {n}", f"{t['rotulo']} {t['cartela']} {t['narracao']} {t['comentario']}") for n, t in enumerate(p["trechos"], 1)),
            *((f"trecho {n}, {onde}", " ".join(_palavras_de(x))) for n, t in enumerate(p["trechos"], 1) for onde, x in (("cena", t.get("cenas")), ("animação", t.get("animacao")))),
            ("pergunta", p["pergunta"]), ("pedido", p.get("cta") or ""), ("frase", p["frase"]), ("capa", p["capa"]["texto"]), ("descrição", p["descricao"])]


def linguagem(pauta):
    erros = []
    for onde, t in textos(pauta):
        if m := re.search(ISCA, t, re.I):
            erros.append(f"{onde}: isca enganosa: {m[0]}")
        erros += [f"{onde}: expõe {nome}" for rx, nome in PESSOAL if re.search(rx, t)]
        if (m := re.search(CRIME, t, re.I)) and not _host(pauta["fato_fonte"]):
            erros.append(f"{onde}: '{m[0]}' é acusação e exige o link em fato_fonte")
    return erros


def edicao(cfg, p):
    """Corte cru não passa."""
    tx, z, erros = cfg["texto"], cfg["zona"], []
    n = len(p["gancho"].replace("*", "").split())
    if not 1 <= n <= tx["gancho_palavras"]:
        erros.append(f"o gancho tem {n} palavras; precisa ter de 1 a {tx['gancho_palavras']}")
    if not p["resumo"].strip():
        erros.append("falta o resumo do vídeo em uma frase")
    erros += [f"o modelo {p['formato']} pede {campo}: {oque}" for campo, oque in p["molde"]["exige"].items() if not p[campo].strip()]
    if p["fato_fonte"] and not _host(p["fato_fonte"]):
        erros.append("fato_fonte precisa ser um link")
    if len(p["frase"].split()) > 14:
        erros.append("a frase-âncora passa de 14 palavras: não cabe num print")
    if p["formato"] == "top":
        itens = [n for n, t in enumerate(p["trechos"]) if t["rotulo"]]
        if len(itens) < 3:
            erros.append("o top pede ao menos 3 itens com rótulo")
        nossa = lambda n: 0 <= n < len(p["trechos"]) and bool(p["trechos"][n]["narracao"])
        if any(not nossa(n - 1) and not nossa(n + 1) and not p["trechos"][n]["comentario"] for n in itens):
            erros.append("cada item do top precisa de comentário nosso antes ou depois")
    if not 1 <= len(p["capa"]["texto"].split()) <= tx["capa_palavras"]:
        erros.append(f"a capa precisa ter de 1 a {tx['capa_palavras']} palavras")
    if not p["descricao"].strip():
        erros.append("falta a descrição da publicação")
    a, b = cfg["molde_novo"]["hashtags"] if p.get("molde_novo") else (3, 5)
    if not a <= len(p["hashtags"]) <= b:
        erros.append(f"use de {a} a {b} hashtags")
    erros += [f"zoom {n}: escala de 1.1 a 1.3" for n, x in enumerate(p["zooms"], 1) if not 1.1 <= x["escala"] <= 1.3]
    for nome in ("y_gancho", "y_contexto", "y_capa"):
        y = p["quadro"].get(nome)
        if y and not z["y0"] + 60 <= y <= z["y1"] - 60:
            erros.append(f"{nome} fora da área que a interface do TikTok deixa livre")
    if (p["quadro"].get("layout") or p["molde"]["layout"]) == "dividida" and not (p["quadro"].get("cima") and p["quadro"].get("baixo")):
        erros.append("a tela dividida pede as áreas quadro.cima (rosto) e quadro.baixo (ação)")
    return erros


def legenda_en(cfg, p):
    """Ordem do Matheus em 29/12/2026: todo vídeo em português leva uma legenda pequena em inglês, para quem é de fora."""
    if not p.get("en_exigida"):
        return []
    erros = [f"trecho {n}: falta a legenda em inglês (campo en)" for n, t in enumerate(p["trechos"], 1)
             if not t["en"] and (t["narracao"] or not p["sem_fala"])]
    return erros + [f"trecho {n}: o campo en está em português; escreva em inglês" for n, t in enumerate(p["trechos"], 1) if t["en"] and re.search(PORTUGUES, t["en"], re.I)]


def assunto_ingles(p, falas=()):
    """Ordem do Matheus em 29 e 30/12/2026: o vídeo não fala de inglês, de idioma nem de tradução; nem a nossa voz, nem a tela, nem a fala original. A legenda pequena em inglês continua."""
    if not p.get("molde_novo"):
        return []
    erros = []
    for onde, t in [*textos(p), ("fala original", " ".join(w["p"] for w in falas))]:
        t = re.sub(r"(campeonato|futebol|time|clube|técnico|jogador|cantora?|atriz|ator|rei|príncipe) ingl[eê]s", "", t, flags=re.I)  # nacionalidade não é o assunto
        if m := re.search(r"\bingl[eê]s\b|\bidiomas?\b|\btradu[zç]\w*", t, re.I):
            erros.append(f"{onde}: fala de '{m[0]}'; o vídeo não comenta inglês nem tradução. Reescreva ou corte")
    return erros


def ingles_junto(p, ps, falas):
    """Correção do Matheus em 29/12/2026: o inglês diz o mesmo que está sendo falado, na mesma hora."""
    if not p.get("molde_novo"):
        return []
    from .core.legenda import por_frase
    erros = []
    for n, t in enumerate(p["trechos"]):
        seus = [x for x in ps if x["trecho"] == n]
        if not t["en"] or not seus:
            continue
        pt, en = len(por_frase([w for w in falas if seus[0]["t0"] - .01 <= w["ini"] < seus[-1]["t1"] - .01])), len(_frases(t["en"]))
        if pt != en:
            erros.append(f"trecho {n + 1}: a fala tem {pt} frases e o inglês tem {en}; escreva uma frase em inglês para cada frase dita, na mesma ordem")
    return erros


def centralizado(cfg, texto):
    """Ordem do Matheus em 29/12/2026: frase, escrita e imagem sempre no meio da tela."""
    z, erros = cfg["zona"], set()
    if z["x0"] + z["x1"] != 1080:
        erros.add("a zona de texto não está no meio: as margens dos lados precisam ser iguais")
    for l in texto.splitlines():
        campos = l.split(",", 9)
        if not l.startswith("Dialogue") or campos[3] in ("Marca", "Painel") or "\\p1" in l:  # a marca é símbolo e nome, um grupo já medido; Painel são os rótulos de cada lado de uma comparação
            continue
        m = re.search(r"\\an(\d)\\pos\((-?[\d.]+),", campos[9])
        if m and (float(m[2]) != 540 or m[1] not in "258"):
            erros.add(f"texto fora do meio da tela ({campos[3]}): {re.sub(r'{[^}]*}', '', campos[9])[:40]}")
    return sorted(erros)


def legenda(p, ps, falas):
    erros = []
    if not p["sem_fala"]:
        if not any(not w["nossa"] for w in falas) and any(not x["voz"] for x in ps):
            erros.append("falta a legenda da fala original: rode transcrever")
        elif not p["legenda_revisada"]:
            erros.append("legenda não revisada: confira nomes e gírias e marque legenda_revisada: true")
    return erros


def tecnico(cfg, medida, fps, som, esperado, texto, creditos, marcacoes, com_som=True):
    v, a, erros = cfg["video"], cfg["audio"], []
    if (medida["largura"], medida["altura"]) != (v["largura"], v["altura"]):
        erros.append(f"resolução {medida['largura']}x{medida['altura']}")
    if not v["fps_min"] - .1 <= fps <= v["fps_max"] + .1:
        erros.append(f"{fps:.0f} quadros por segundo")
    if abs(medida["duracao"] - esperado) > .3:
        erros.append(f"o vídeo saiu com {medida['duracao']:.1f} s e deveria ter {esperado:.1f} s")
    if abs(medida.get("imagem", esperado) - esperado) > .3:  # o som pode seguir até o fim com a imagem congelada
        erros.append(f"a imagem para em {medida['imagem']:.1f} s e o vídeo tem {esperado:.1f} s")
    if not medida["audio"]:
        erros.append("sem áudio")
    elif com_som:
        if abs(som["input_i"] - a["lufs"]) > a["lufs_tolerancia"]:
            erros.append(f"volume em {som['input_i']:.1f} LUFS; o certo é {a['lufs']}")
        if som["input_tp"] > a["pico_max_db"] + .1:
            erros.append(f"pico de som em {som['input_tp']:.1f} dB, acima de {a['pico_max_db']}")
    erros += [f"descrição sem {c}" for c in (*creditos, *marcacoes) if c.lower() not in texto.lower()]
    return erros


PEDIDOS = {"seguir": r"\b(segue|siga|seguir|follow)\b", "comentar": r"\b(coment\w+|responde aí|me conta|me diz|comment)\b",
           "compartilhar": r"\b(compartilh\w+|manda (?:esse|este|pra|para)|envia (?:esse|este|pra|para)|marca (?:aquele|aquela|quem|um|uma)|share)\b"}
VAZIO = r"mais conte[uú]do|mais v[ií]deos|n[ãa]o esque[çc]a|deixa (?:o|seu) like|curt[ae]\b.*coment|ativa o sininho|more content"


def _frases(t):
    return [f.strip() for f in re.split(r"(?<=[.!?…])\s+", re.sub(r"\s+", " ", str(t)).strip()) if f.strip()]


def tipo_cta(p):
    """O pedido do vídeo: seguir, comentar ou compartilhar. Sem cta, a pergunta final é o pedido de comentário."""
    if not p["cta"]:
        return "comentar"
    return next((n for n, rx in PEDIDOS.items() if re.search(rx, p["cta"], re.I)), "")


def cta(cfg, p):
    """Um pedido só, com motivo, depois de entregar valor, falado e na tela (CTA_INSCRICAO.md, 28/12/2026)."""
    if not p.get("nova") or p["conducao"] == "texto":
        return []
    erros, m, fecho = [], cfg["cta"], p["fecho"].strip()
    ditas = [(n, f) for n, t in enumerate(p["trechos"]) if t["narracao"] for f in _frases(t["narracao"])]
    onde = [n for n, f in ditas if f == fecho]
    if not onde:
        erros.append("o pedido final precisa ser falado: ponha o texto de cta (ou a pergunta) como frase da narração, igual ao que vai na tela")
    elif onde[0] == ditas[0][0]:
        erros.append("o pedido nunca vem na abertura: primeiro a entrega, depois o pedido")
    elif ditas[-1][1] != fecho and len(fecho.split()) > m["meio_palavras"]:
        erros.append(f"pedido no meio do vídeo só em frase curta, de até {m['meio_palavras']} palavras, colada numa entrega")
    if re.search(r"inscrev", " ".join(f for _, f in ditas) + " " + fecho, re.I):
        erros.append("no TikTok o pedido é 'segue', nunca 'se inscreve'")
    if p["cta"]:
        tipos = [n for n, rx in PEDIDOS.items() if re.search(rx, p["cta"], re.I)]
        if len(tipos) != 1:
            erros.append("o cta pede uma coisa só: seguir, comentar ou compartilhar")
        elif tipos[0] != "comentar" and p["pergunta"].strip():
            erros.append("um pedido por vídeo: com cta de seguir ou compartilhar, a pauta fica sem pergunta")
        if not m["palavras"][0] <= len(p["cta"].split()) <= m["palavras"][1]:
            erros.append(f"o cta tem de {m['palavras'][0]} a {m['palavras'][1]} palavras: o pedido e o motivo concreto")
        if re.search(VAZIO, p["cta"], re.I):
            erros.append("cta genérico: diga o que a pessoa ganha (o próximo vídeo, a parte 2), não 'mais conteúdo'")
    outros = [f for _, f in ditas if f != fecho and any(re.search(rx, f, re.I) for n, rx in PEDIDOS.items() if n != "comentar") or re.search(VAZIO, f, re.I) and f != fecho]
    if outros:
        erros.append(f"mais de um pedido no vídeo: tire '{outros[0][:50]}'")
    return erros


NUMERO = r"\d{2,}|\d+[.,]\d+|\d\s?%|R\$|US\$|\b(?:mil|milh[ãõ]\w+|bilh[ãõ]\w+)\b"


def fato(p):
    """Número dito ou escrito na tela precisa de fonte (auditoria de 28/12/2026)."""
    if not p.get("nova") or _host(p["fato_fonte"]):
        return []
    achado = next(((onde, m[0]) for onde, t in textos(p) if (m := re.search(NUMERO, t, re.I))), None)
    return [f"{achado[0]}: '{achado[1]}' é dado e pede o link em fato_fonte; sem fonte, não entra na tela nem na fala"] if achado else []


PORTUGUES = r"[ãõç]|\b(você|não|também|está|são|isso|aqui|porque|muito|quem|jogo)\b"


def idioma(cfg, p):
    """pt-BR é o padrão. Outro idioma é peça própria, só em tema que viaja, com tudo traduzido (INTERNACIONAL.md)."""
    if p["idioma"] == "pt-BR":
        return []
    erros = []
    if p["idioma"] not in (cfg["voz"].get("idiomas") or {}):
        return [f"idioma '{p['idioma']}' sem voz licenciada em config.yaml (voz.idiomas)"]
    if len(p["viaja"].split()) < 4:
        erros.append("pauta em outro idioma pede o campo viaja: por que o tema interessa fora do Brasil")
    if not p["adaptada_de"]:
        erros.append("pauta em outro idioma pede adaptada_de: a pauta em português que deu origem, ou 'inédita'")
    erros += [f"{onde}: texto em português numa pauta em {p['idioma']}" for onde, t in [*textos(p), ("hashtags", " ".join(map(str, p["hashtags"]))), ("cta", p["cta"])] if re.search(PORTUGUES, t, re.I)]
    if not p["sem_fala"] and not p["legenda"] and any(not t["narracao"] and not t["comentario"] for t in p["trechos"]):
        erros.append("fala original em português pede legenda traduzida e revisada: aponte o arquivo em legenda, ou marque sem_fala")
    return erros


def outra_conta(cfg, p, outras):
    """A mesma peça nunca sai em duas contas: confere título, capa, assunto e roteiro com o que é da outra (auditoria de 28/12/2026).

    outras: [{id, conta, gancho, capa, roteiro}] de pautas e fichas das outras contas."""
    limpo = lambda t: " ".join(re.findall(r"\w+", str(t or "").lower()))
    meu, erros = _janelas(" ".join(t["narracao"] or t["comentario"] for t in p["trechos"])), []
    for o in outras:
        if o["conta"] == p["conta"] or o["id"] == p["id"]:
            continue
        if o["id"][11:] == p["id"][11:]:
            erros.append(f"mesmo assunto de {o['id']}, que é da {o['conta']}")
        if limpo(o.get("gancho")) and limpo(o.get("gancho")) == limpo(p["gancho"].replace("*", "")):
            erros.append(f"gancho igual ao de {o['id']}, da {o['conta']}")
        if limpo(o.get("capa")) and limpo(o.get("capa")) == limpo(p["capa"]["texto"]):
            erros.append(f"capa igual à de {o['id']}, da {o['conta']}")
        if meu and len(meu & _janelas(" ".join(o.get("roteiro") or []))) / len(meu) > cfg["monetizacao"]["parecido_contas"]:
            erros.append(f"roteiro parecido com o de {o['id']}, da {o['conta']}: cada conta leva peça própria")
    return erros


def tela(p, ps):
    """Quanto do vídeo mostra o original, cena do original sob a nossa voz e foto. Conta foto e vídeo em separado."""
    t = {"original_s": 0.0, "cena_s": 0.0, "foto_s": 0.0, "desenho_s": 0.0}
    for x in ps:
        d, imgs = x["t1"] - x["t0"], p["trechos"][x["trecho"]]["imagens"]
        if x["voz"] and p["trechos"][x["trecho"]].get("cenas"):
            t["desenho_s"] += d
            continue
        if not x["voz"] or not imgs:
            t["original_s"] += d
            continue
        fotos = sum(bool(i.get("foto")) and i.get("licenca") != OFICIAL for i in imgs) / len(imgs)
        t["foto_s"] += d * fotos
        t["cena_s"] += d * (1 - fotos)
    return {k: round(v, 2) for k, v in t.items()}


def realidade(cfg, p, ps):
    """Narração sobre foto não é o momento real: a foto é apoio, nunca a maior parte, e o vídeo abre no real (REALIDADE_VISUAL.md)."""
    if not p.get("nova"):
        return []
    t, total, erros = tela(p, ps), ps[-1]["t1"], []
    if t["foto_s"] > total * cfg["monetizacao"]["foto_max"] + .05:
        erros.append(f"foto em {t['foto_s'] / total:.0%} do vídeo; o máximo é {cfg['monetizacao']['foto_max']:.0%}: troque por cena do episódio ou da live")
    um = next((t["imagens"][0] for t in p["trechos"] if t["imagens"]), None)
    if um and um.get("foto") and um.get("licenca") != OFICIAL and p["trechos"][0]["narracao"]:
        erros.append("o vídeo abre com foto: os 2 primeiros segundos mostram o momento real, a cena do original")
    return erros


def _palavras(t, lingua):
    import unicodedata
    from .core.fala import por_extenso
    t = por_extenso(str(t)) if lingua.startswith("pt") else str(t)
    return re.findall(r"[a-z0-9]+", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())


def pronuncia(ditas, minimo, lingua="pt", curtas=False):
    """ditas: [(texto da pauta, o que se ouviu na gravação)]. Frase engolida ou trocada pela voz reprova antes de montar (auditoria de 28/12/2026).

    Conta quantas palavras do texto foram ouvidas, aceitando a pequena diferença de quem transcreve ("repare"/"reparem").
    Pega o erro grosso; a nuance de pronúncia continua na escuta do vídeo pronto."""
    from difflib import SequenceMatcher
    erros = []
    for texto, ouvido in ditas:
        a, b = _palavras(texto, lingua), _palavras(ouvido, lingua)
        igual = lambda x: any(x == y or SequenceMatcher(None, x, y).ratio() >= .75 for y in b)
        if a and (sum(map(igual, a)) / len(a) < minimo if len(a) >= 4 else curtas and not any(map(igual, a))):  # molde novo: na frase curta, como "Verdade.", ao menos uma palavra precisa ser ouvida
            erros.append(f"a voz não disse o que está escrito: \"{texto[:70]}\" soou como \"{str(ouvido)[:70]}\"; reescreva a frase ou, depois de ouvir, marque voz_conferida: true")
    return erros
