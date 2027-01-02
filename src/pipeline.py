"""Da pauta ao vídeo aprovado. Nada aqui publica: postar é um passo separado, depois da aprovação."""
import csv
import hashlib
import json
import re
import shutil
from datetime import datetime
from pathlib import Path

import yaml

from . import editor, gates, montagem, transcrever as ouvido, voz as narrador
from .core import ff, legenda
from .core.erros import ErroModulo, GateReprovado

RAIZ = Path(__file__).resolve().parents[1]


def _yaml(arq):
    try:
        return yaml.safe_load(arq.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroModulo(f"arquivo não encontrado: {arq.name}") from None
    except yaml.YAMLError as e:
        raise ErroModulo(f"{arq.name} com erro de escrita: {str(e)[:200]}") from None


class Projeto:
    def __init__(self, raiz=RAIZ):
        self.raiz = Path(raiz)
        self.cfg = _yaml(self.raiz / "config.yaml")
        self.moldes = _yaml(self.raiz / "templates" / "formatos.yaml")
        self.criadores = _yaml(self.raiz / "criadores.yaml")["criadores"] or {}

    @staticmethod
    def validar(vid):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]{2,50}", vid):
            raise ErroModulo(f"id inválido: {vid!r}; use AAAA-MM-DD-assunto, com letras minúsculas, números e hífen")

    def trabalho(self, vid):
        self.validar(vid)
        p = self.raiz / "saida" / "trabalho" / vid
        p.mkdir(parents=True, exist_ok=True)
        return p

    def nome(self, p):
        """AAAA-MM-DD_criador_formato_slug"""
        return f"{p['id'][:10]}_{p['criador']}_{p['formato']}_{p['id'][11:]}"

    def arquivo(self, p, etapa="revisao"):
        d = self.raiz / "saida" / etapa
        d.mkdir(parents=True, exist_ok=True)
        return d / f"{self.nome(p)}.mp4"

    def pauta(self, vid):
        """Lê pautas/ID.yaml e completa o que ficou de fora."""
        self.validar(vid)
        p, seg = _yaml(self.raiz / "pautas" / f"{vid}.yaml") or {}, legenda.tempo
        if p.get("id") != vid:
            raise ErroModulo(f"o id dentro de pautas/{vid}.yaml precisa ser {vid}")
        for k in ("entrada", "resumo", "tese", "criador", "formato", "monetizacao", "gancho", "pergunta", "descricao", "fato_fonte", "legenda", "frase", "criterio", "consentimento", "cta", "viaja", "adaptada_de"):
            p[k] = str(p.get(k) or "")
        for k in ("fontes", "contexto", "hashtags", "zooms"):
            p[k] = p.get(k) or []
        p["quadro"], p["sem_fala"], p["legenda_revisada"] = p.get("quadro") or {}, bool(p.get("sem_fala")), bool(p.get("legenda_revisada"))
        p["idioma"], p["voz_conferida"] = str(p.get("idioma") or "pt-BR"), bool(p.get("voz_conferida"))
        p["fecho"] = p["cta"].strip() or p["pergunta"].strip()  # o pedido único do vídeo: falado e na tela no fim
        p["regravada"] = str(p.get("regravada") or "")  # pauta antiga remontada depois da auditoria: diz a data e passa pelas mesmas travas
        solta = self._solta(vid)  # pauta que ainda não saiu não escapa das travas pela data no nome
        p["nova"] = solta or vid[:10] >= str(self.cfg["auditoria_desde"]) or bool(p["regravada"])  # travas da auditoria de 28/12/2026 valem para pauta nova
        desde = str(self.cfg.get("legenda_en_desde") or "9999")  # legenda pequena em inglês em todo vídeo em português
        p["en_exigida"] = p["idioma"] == "pt-BR" and (solta or vid[:10] >= desde or p["regravada"] >= desde)
        p["molde_novo"] = bool(p.get("molde_novo")) or solta or max(vid[:10], p["regravada"]) >= str((self.cfg.get("molde_novo") or {}).get("desde") or "9999")
        p["embalagem"] = {k: str((p.get("embalagem") or {}).get(k) or "").strip() for k in ("promessa", "demanda", "formato_casa")}
        p["conta"] = str(p.get("conta") or self.cfg["canal"]["conta"])
        if p["conta"] not in self.cfg["canal"]["contas"]:
            raise ErroModulo(f"conta '{p['conta']}' não existe; use {', '.join(self.cfg['canal']['contas'])}")
        seu = self.cfg["canal"]["contas"][p["conta"]] or {}
        p["marca"], p["_identidade"] = seu.get("marca") or p["conta"], {k: seu.get(k, v) for k, v in self.cfg["identidade"].items()}
        if p["formato"] not in self.moldes:
            raise ErroModulo(f"formato '{p['formato']}' não existe; use {', '.join(self.moldes)}")
        p["molde"] = self.moldes[p["formato"]]
        p["contexto"] = [{"em": seg(c.get("em") or 0), "texto": str(c.get("texto") or "")} for c in p["contexto"]]
        p["zooms"] = [{"em": seg(z["em"]), "dura": seg(z.get("dura") or 1.5), "escala": float(z.get("escala") or 1.2)} for z in p["zooms"]]
        trechos = []
        for n, t in enumerate(p.get("trechos") or [], 1):
            f, ini, fala = t.get("fonte", 0), seg(t.get("inicio", 0)), str(t.get("narracao") or "").strip()
            fim = None if fala else seg(t.get("fim", 0))
            if not fala and fim <= ini:
                raise ErroModulo(f"trecho {n}: o fim precisa vir depois do início")
            if not isinstance(f, int) or not 0 <= f < len(p["fontes"]):
                raise ErroModulo(f"trecho {n}: a fonte {f} não existe")
            trechos.append({"fonte": f, "ini": ini, "fim": fim, "narracao": fala, "rotulo": str(t.get("rotulo") or "").strip(),
                            "cartela": str(t.get("cartela") or "").strip() if fala else "",
                            "imagens": [{"fonte": f, "zoom": 1.0, "x": .5, **i, **({"em": seg(i["em"])} if "em" in i else {})} for i in t.get("imagens") or []] if fala else [],
                            "animacao": dict(t.get("animacao") or {}) if fala else {}, "cenas": [dict(c) for c in t.get("cenas") or []] if fala else [], "comentario": "" if fala else str(t.get("comentario") or "").strip(), "en": str(t.get("en") or "").strip()})
        if not trechos:
            raise ErroModulo("pauta sem trechos")
        c = p.get("capa") or {}
        p["trechos"], p["capa"] = trechos, {"em": seg(c.get("em") or trechos[0]["ini"]), "texto": str(c.get("texto") or "")}
        if c.get("foto"):
            p["capa"].update(foto=str(c["foto"]), x=float(c.get("x", .5)), _arquivo=(self.raiz / str(c["foto"])).resolve())
        for lado in ("cima", "baixo", "cheio"):
            b = p["quadro"].get(lado)
            if b and not (len(b) == 4 and all(0 <= x <= 1 for x in b) and b[2] > 0 and b[3] > 0 and b[0] + b[2] <= 1.001 and b[1] + b[3] <= 1.001):
                raise ErroModulo(f"quadro.{lado}: use [x, y, largura, altura] em frações de 0 a 1")
        # podcast: "tela" quando a nossa voz fala em tela própria, entre os trechos; "texto" quando só há comentário escrito
        # oficial: material de divulgação que a própria empresa oferece para baixar; só a nossa voz conduz
        tipo = (self.criadores.get(p["criador"]) or {}).get("tipo")
        p["oficial"], podcast = tipo == "oficial", tipo in ("podcast", "oficial")
        p["conducao"] = ("tela" if any(t["narracao"] for t in trechos) else "texto") if podcast else "voz"
        if p["conducao"] == "texto":
            p["quadro"] = {"layout": "painel", **p["quadro"]}
        for i in (i for t in trechos for i in t["imagens"] if i.get("foto")):
            i["_arquivo"] = (self.raiz / str(i["foto"])).resolve()
        p["_arquivos"] = [(self.raiz / str(f.get("arquivo") or "-")).resolve() for f in p["fontes"]]
        return p

    def _solta(self, vid):
        """Verdadeiro quando há registro de publicados e este id não está nele."""
        arq = self.raiz / "registro" / "videos.csv"
        if not arq.exists():
            return False
        with open(arq, encoding="utf-8", newline="") as f:
            ids = {r["id"] for r in csv.DictReader(f, delimiter=";")}
        return vid not in ids and vid[11:] not in ids

    def usados(self, menos):
        """Os trechos de fala original de cada vídeo já aprovado, lidos da pauta dele."""
        saida = []
        for f in _aprovados(self, menos):
            arq = self.raiz / "pautas" / f"{f['id']}.yaml"
            o = _yaml(arq) if arq.exists() else {}
            for n, fonte in enumerate(o.get("fontes") or []):
                ts = [(legenda.tempo(t.get("inicio", 0)), legenda.tempo(t["fim"])) for t in o.get("trechos") or [] if t.get("fim") and t.get("fonte", 0) == n]
                saida.append({"id": f["id"], "arquivo": str(fonte.get("arquivo")), "trechos": ts})
        return saida

    def legenda(self, p):
        return self.raiz / (p["legenda"] or f"pautas/{p['id']}.legenda.tsv")


def _reprovar(motivos):
    if motivos := list(dict.fromkeys(motivos)):
        raise GateReprovado(motivos)


def _aprovados(proj, menos):
    fichas = [json.loads(a.read_text(encoding="utf-8")) for a in (proj.raiz / "saida" / "aprovados").glob("*.json")]
    return sorted((f for f in fichas if f["id"] != menos), key=lambda f: f.get("aprovado_em") or f["id"][:10], reverse=True)


def _outras(proj, p):
    """Pautas e fichas das outras contas, para a mesma peça nunca sair em duas."""
    vistas = {}
    for f in _aprovados(proj, p["id"]):
        vistas[f["id"]] = {"id": f["id"], "conta": f.get("conta") or proj.cfg["canal"]["conta"], "gancho": f.get("gancho"), "capa": "", "roteiro": f.get("roteiro")}
    for arq in [*(proj.raiz / "pautas").glob("*.yaml"), *(proj.raiz / "pautas/dados").glob("*.yaml")]:
        try:
            o = yaml.safe_load(arq.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        if not isinstance(o, dict) or not o.get("id"):
            continue
        vistas[o["id"]] = {"id": str(o["id"]), "conta": str(o.get("conta") or proj.cfg["canal"]["conta"]), "gancho": str(o.get("gancho") or "").replace("*", ""), "capa": str((o.get("capa") or {}).get("texto") or ""),
                           "roteiro": [str(t.get("narracao") or t.get("comentario") or "") for t in o.get("trechos") or [] if isinstance(t, dict)] or [str(f.get("pt") or "") for f in o.get("falas") or [] if isinstance(f, dict)]}
    return list(vistas.values())


def _antes(proj, p):
    """Travas de direito, texto e arquivo: rodam antes de ouvir, narrar ou montar qualquer coisa."""
    c = proj.criadores.get(p["criador"])
    erros = (gates.politica(p["criador"], c) + gates.pagamento(proj.cfg, p, c) + gates.regras(p, c) + gates.origem(proj.cfg, p, c) + gates.conducao(proj.cfg, p)
             + gates.linguagem(p) + gates.edicao(proj.cfg, p) + gates.imagem_real(p) + gates.capa_real(p) + gates.repetido(proj.cfg, p, _aprovados(proj, p["id"]))
             + gates.idioma(proj.cfg, p) + gates.cta(proj.cfg, p) + gates.fato(p) + gates.embalagem(proj.cfg, p) + gates.enquadre(proj.cfg, p) + gates.animacoes(proj.cfg, p) + gates.cena_por_frase(proj.cfg, p) + gates.assunto_ingles(p) + gates.roteiro(proj.cfg, p) + gates.outra_conta(proj.cfg, p, _outras(proj, p)))
    for f, arq in zip(p["fontes"], p["_arquivos"]):
        if not arq.is_file():
            erros.append(f"não achei o vídeo original {f.get('arquivo')}")
            continue
        total = ff.sondar(arq)["duracao"]
        erros += [f"trecho {n}: passa do fim de {arq.name}" for n, t in enumerate(p["trechos"], 1) if p["_arquivos"][t["fonte"]] == arq and (t["fim"] or t["ini"] + 1) > total + .1]
    return erros


def conferir(proj, vid):
    p = proj.pauta(vid)
    erros = _antes(proj, p) + gates.legenda_en(proj.cfg, p)
    if not p["sem_fala"] and not proj.legenda(p).exists() and any(not t["narracao"] for t in p["trechos"]):
        erros.append("falta a legenda da fala original: rode transcrever")
    _reprovar(erros)


def transcrever(proj, vid, ouvir=ouvido.ouvir):
    p = proj.pauta(vid)
    arq = proj.legenda(p)
    if arq.exists():
        raise ErroModulo(f"{arq.name} já existe; apague para transcrever de novo")
    itens = [(p["_arquivos"][t["fonte"]], t["ini"], t["fim"]) for t in p["trechos"] if not t["narracao"]]
    if len({x[0] for x in itens}) > 1:
        raise ErroModulo("a transcrição automática aceita uma fonte por pauta")
    if faltam := [a.name for a, _, _ in itens if not a.is_file()]:
        raise ErroModulo(f"não achei o vídeo original {faltam[0]}")
    ps = ouvir(proj.cfg, itens, proj.trabalho(vid))
    if not ps:
        raise ErroModulo("nenhuma fala encontrada; se o trecho não tem fala, marque sem_fala: true")
    arq.write_text("# início, fim e palavra. Corrija nomes e gírias e marque legenda_revisada: true na pauta.\n"
                   + "".join(f"{w['ini']:.2f}\t{w['fim']:.2f}\t{w['p']}\n" for w in ps), encoding="utf-8")
    return arq, " ".join(w["p"] for w in ps)


def _creditos(p, criador):
    return list(dict.fromkeys([*(editor.credito(criador, p["fontes"][t["fonte"]]) for t in p["trechos"]), *_fotos(p)]))


def _fotos(p):
    """Uma linha com autor e licença de cada foto usada."""
    usadas = list(dict.fromkeys(f"{i['autor']} ({i['licenca']})" for t in p["trechos"] for i in t["imagens"] if i.get("foto") and i["licenca"] != gates.OFICIAL))
    return [editor.rotulo(p["idioma"], "fotos") + ": " + ", ".join(usadas)] if usadas else []


def _marcacoes(p, criador):
    return list((criador.get("campeonato") or {}).get("marcacoes") or []) if p["monetizacao"] == "campeonato" else []


def _links(p, criador):
    """Links que o criador exige na descrição: o episódio usado e os canais dele."""
    r = criador.get("regras") or {}
    usados = [p["fontes"][t["fonte"]]["url"] for t in p["trechos"]] if r.get("link_episodio") else []
    return list(dict.fromkeys([*usados, *(r.get("links") or [])]))


def descricao(p, criador):
    """Texto da publicação: situação, pergunta, crédito, links exigidos e marcações."""
    tags = [("#" + re.sub(r"\W", "", str(h))) for h in p["hashtags"]]
    marcas = _marcacoes(p, criador)
    tags = list(dict.fromkeys([m for m in marcas] + [t for t in tags if t.lower() not in {m.lower() for m in marcas}]))
    partes = [p["descricao"].strip(), "" if p["pergunta"] in p["descricao"] else p["pergunta"], *(c if c.startswith(editor.rotulo(p["idioma"], "fotos")) else f"{editor.rotulo(p['idioma'], 'creditos')}: {c}" for c in _creditos(p, criador)), *_links(p, criador), " ".join(tags)]
    return "\n".join(x for x in partes if x) + "\n"


def ao_postar(p, vozes):
    """O que a pessoa liga no TikTok na hora de publicar."""
    passos = []
    if p["monetizacao"] == "campeonato":
        passos.append("Ligar 'Divulgar conteúdo do post' e marcar como conteúdo de marca: o criador paga pelas visualizações")
    if vozes:
        passos.append("Ligar 'Conteúdo gerado por IA': a narração é voz sintética")
    if p["molde"]["musica"] and p["conducao"] == "voz":  # EDICAO.md, seção 3: podcast fica sem música
        passos.append(f"Música: {p['molde']['musica']}")
    return passos


def _ouvir_voz(proj, p, vozes, pasta, cv, ouvir=None):
    """Ouve cada narração de volta e compara com o texto: pega a palavra que a voz trocou antes de montar."""
    if not cv.get("conferir") or p["voz_conferida"] or not vozes:
        return [], None
    lingua, ditas = str(cv.get("lingua") or "pt")[:2], []
    for v in vozes.values():
        ws = (ouvir or ouvido.ouvir)(proj.cfg, [(pasta / v["arquivo"], 0, v["duracao"] + .3)], pasta, lingua)
        for n, f in enumerate(v["frases"]):
            fim = v["frases"][n + 1]["ini"] if n + 1 < len(v["frases"]) else f["fim"] + 1
            suas = [w for w in ws if f["ini"] - .12 <= (w["ini"] + w["fim"]) / 2 < fim - .12]
            ditas.append((f["texto"], " ".join(w["p"] for w in suas)))
            if p["molde_novo"]:  # o tempo ouvido de cada palavra: é nele que a cena e a legenda entram
                f["palavras"] = legenda.casar(f["texto"], f["ini"], f["fim"], suas)
    return gates.pronuncia(ditas, cv["entendido_min"], lingua, curtas=p["molde_novo"]), len(ditas)


def _srt(falas, cfg, arq):
    """Legenda fechada do vídeo pronto, para revisar e para subir junto (INTERNACIONAL.md)."""
    h = lambda s: f"{int(s) // 3600:02d}:{int(s) // 60 % 60:02d}:{int(s) % 60:02d},{round(s % 1 * 1000) % 1000:03d}"
    grupos = legenda.agrupar(falas, cfg["texto"]["srt_palavras"], cfg["texto"]["srt_letras"])
    arq.write_text("".join(f"{n}\n{h(g[0]['ini'])} --> {h(g[-1]['fim'])}\n{' '.join(w['p'] for w in g)}\n\n" for n, g in enumerate(grupos, 1)), encoding="utf-8")


def produzir(proj, vid, ouvir=None):
    """O vídeo sempre nasce em revisão."""
    p, pasta = proj.pauta(vid), proj.trabalho(vid)
    video = proj.arquivo(p)
    for velho in (video, video.with_suffix(".json"), video.with_suffix(".srt"), *(video.with_name(video.stem + s) for s in ("_capa.jpg", "_quadros.jpg"))):
        velho.unlink(missing_ok=True)
    _reprovar(_antes(proj, p))
    criador = proj.criadores[p["criador"]]
    arq = proj.legenda(p)
    lidas = legenda.ler(arq) if arq.exists() and not p["sem_fala"] else []
    if lidas and len({t["fonte"] for t in p["trechos"] if not t["narracao"]}) > 1:
        raise ErroModulo("uma legenda só vale para uma fonte; separe em pautas ou use sem_fala")
    palavras = {t["fonte"]: lidas for t in p["trechos"] if not t["narracao"]}
    if not p["sem_fala"] and lidas and not p["legenda_revisada"]:
        _reprovar(["legenda não revisada: confira nomes e gírias e marque legenda_revisada: true"])
    cv = narrador.do_idioma(proj.cfg["voz"], p["idioma"])
    if p["molde_novo"]:
        cv = {**cv, "pausas_s": proj.cfg["molde_novo"]["pausas_s"], "ritmo": proj.cfg["molde_novo"]["ritmo_voz"]}
    vozes = {n: narrador.narrar(cv, t["narracao"], pasta, f"narracao{n}.wav") for n, t in enumerate(p["trechos"]) if t["narracao"]}
    trocas, ouvidas = _ouvir_voz(proj, p, vozes, pasta, cv, ouvir)
    _reprovar(trocas)
    v = proj.cfg["video"]
    p["fps"] = v["fps_max"] if ff.fps(p["_arquivos"][p["trechos"][0]["fonte"]]) > 45 else v["fps_min"]
    ps = montagem.pedacos(proj.cfg, p, p["_arquivos"], palavras, vozes, p["fps"])
    falas, dur = montagem.falas(ps, palavras, vozes), ps[-1]["t1"]
    narrado = sum(x["t1"] - x["t0"] for x in ps if x["voz"])
    _reprovar(gates.legenda(p, ps, falas) + gates.assunto_ingles(p, falas) + gates.ingles_junto(p, ps, falas) + gates.legenda_en(proj.cfg, p) + gates.proporcao(proj.cfg, ps, [t["comentario"] for t in p["trechos"]] if p["conducao"] == "texto" else None) + gates.fonte_repetida(proj.cfg, p, ps, proj.usados(vid)) + (gates.gestos(proj.cfg, p, editor.roteiro_de_cenas(p, ps, falas)) if p["molde_novo"] else []) + gates.ritmo_imagem(proj.cfg, p, ps, falas) + gates.oficial(proj.cfg, p, ps) + gates.realidade(proj.cfg, p, ps) + gates.abertura(proj.cfg, p, ps))
    editor.montar({**proj.cfg, "identidade": {**p["_identidade"], **({"destaque": proj.cfg["molde_novo"]["formatos_casa"][p["embalagem"]["formato_casa"]]} if p["molde_novo"] else {})}}, p, criador, p["_arquivos"], ps, falas, vozes, pasta, video)
    _srt(falas, proj.cfg, video.with_suffix(".srt"))
    texto, som = descricao(p, criador), ff.medir_som(video)
    pedido = next((round(next(x["t0"] for x in ps if x["trecho"] == n) + f["ini"], 2) for n, v in vozes.items() for f in v["frases"] if f["texto"] == p["fecho"]), None)
    erros = gates.tecnico(proj.cfg, ff.sondar(video), ff.fps(video), som, dur, texto, _creditos(p, criador), _marcacoes(p, criador) + _links(p, criador), com_som=som["input_i"] > -70)
    erros += gates.centralizado(proj.cfg, (pasta / "textos.ass").read_text(encoding="utf-8"))
    if p["molde_novo"]:
        erros += gates.movimento(proj.cfg, p, ff.parados(video, proj.cfg["molde_novo"]["parado_max_s"]), ff.comeco_mexe(video))
    ficha = {"id": vid, "conta": p["conta"], "entrada_mestre": p["entrada"], "resumo": p["resumo"], "tese": p["tese"], "embalagem": p["embalagem"], "molde_novo": p["molde_novo"], "conducao": p["conducao"], "roteiro": [t["narracao"] or t["comentario"] for t in p["trechos"] if t["narracao"] or t["comentario"]],
             "assinatura": gates.assinatura(p), "cenas": gates.sequencia(p), "fato_fonte": p["fato_fonte"], "consentimento": p["consentimento"], "criador": criador["nome"], "formato": p["formato"], "monetizacao": p["monetizacao"], "sem_receita": p["monetizacao"] == "nenhuma", "idioma": p["idioma"], "regravada": p["regravada"],
             "voz": {"motor": cv.get("motor") or "supertonic", "voz": Path(str(cv.get("piper_modelo") or "")).stem if cv.get("motor") == "piper" else f"{cv['local_modelo']} {cv['local_voz']}", "licenca": cv.get("licenca") or "",
                     "frases_ouvidas": ouvidas, "conferida_a_mao": p["voz_conferida"]} if vozes else {},
             "cta": {"tipo": gates.tipo_cta(p), "texto": p["fecho"], "falado_em_s": pedido}, "legenda_en": [t["en"] for t in p["trechos"] if t["en"]], "tela": gates.tela(p, ps),
             "origem": [{"url": f["url"], "canal": f["canal"], "trechos": [f"{legenda.tempo_txt(t['ini'])}" + (f" a {legenda.tempo_txt(t['fim'])}" if t["fim"] else " (narração)")
                         for t in p["trechos"] if t["fonte"] == n]} for n, f in enumerate(p["fontes"])],
             "gancho": p["gancho"].replace("*", ""), "credito": _creditos(p, criador), "politica": {k: str(criador.get(k) or "") for k in ("politica", "politica_fonte", "verificada_em", "condicoes")},
             "duracao_s": round(dur, 2), "narracao_s": round(narrado, 2), "cortes": len(ps), "fps": p["fps"], "lufs": som["input_i"], "pico_db": som["input_tp"],
             "descricao": texto, "ao_postar": ao_postar(p, vozes), "gate_direitos": "reprovado" if erros else "passou", "motivos": erros, "status": "em revisão", "impressao": impressao(video, texto), "pauta": _marca(proj, p)}
    video.with_suffix(".json").write_text(json.dumps(ficha, ensure_ascii=False, indent=2), encoding="utf-8")
    _reprovar(erros)
    return video, ficha


def _marca(proj, p):
    """Identifica a pauta e a legenda de que o vídeo saiu: mudou uma vírgula depois de montar, o vídeo é da versão antiga."""
    leg = proj.legenda(p)
    return hashlib.sha256((proj.raiz / "pautas" / f"{p['id']}.yaml").read_bytes() + (leg.read_bytes() if leg.exists() else b"")).hexdigest()


def impressao(video, texto):
    """Identifica exatamente este vídeo e este texto: mudou um deles, a aprovação cai."""
    return hashlib.sha256(video.read_bytes() + texto.encode("utf-8")).hexdigest()


def aprovar(proj, vid, quem, hoje=None):
    """Só quem viu o vídeo aprova. As travas de direito rodam outra vez, porque a política pode ter mudado."""
    p = proj.pauta(vid)
    video, criador = proj.arquivo(p), proj.criadores.get(p["criador"])
    ficha_arq = video.with_suffix(".json")
    if not video.exists() or not ficha_arq.exists():
        raise ErroModulo("sem vídeo com ficha em saida/revisao; rode produzir")
    if not quem.strip():
        raise ErroModulo("diga quem viu e aprovou o vídeo")
    ficha = json.loads(ficha_arq.read_text(encoding="utf-8"))
    erros = list(ficha["motivos"]) + _antes(proj, p) + gates.legenda_en(proj.cfg, p) + gates.pagamento(proj.cfg, p, criador, hoje) + gates.regras(p, criador, hoje, publicar=True) + (gates.leitura(proj.raiz, p["conta"]) if p["molde_novo"] else [])
    desenho = (ficha.get("tela") or {}).get("desenho_s", 0) > 0
    if desenho and not proj.cfg["molde_novo"]["desenho_liberado"]:
        erros.append("o desenho em tela cheia espera o ok do Matheus: ele contraria a ordem de imagem real o tempo todo; com o ok, ligue molde_novo.desenho_liberado")
    if ficha.get("pauta") != _marca(proj, p):
        erros.append("a pauta ou a legenda mudou depois de o vídeo ser montado; rode produzir de novo")
    if ficha["impressao"] != impressao(video, ficha["descricao"]):
        erros.append("o vídeo ou o texto mudou depois de produzido; rode produzir de novo")
    _reprovar(erros)
    ficha |= {"status": "aprovado", "aprovado_por": quem.strip(), "aprovado_em": datetime.now().isoformat(timespec="seconds"), "confirmou": [("Imagem real na fala original; na nossa narração, desenho em tela cheia liberado pelo Matheus" if desenho and c.startswith("Imagem real") else c) for c in proj.cfg["direitos"]["confirmar"]]}
    destino = proj.arquivo(p, "aprovados")
    shutil.copy(video, destino)
    capa = video.with_name(video.stem + "_capa.jpg")
    shutil.copy(capa, destino.with_name(capa.name))
    if video.with_suffix(".srt").exists():
        shutil.copy(video.with_suffix(".srt"), destino.with_suffix(".srt"))
    destino.with_suffix(".json").write_text(json.dumps(ficha, ensure_ascii=False, indent=2), encoding="utf-8")
    return destino, ficha


def situacao(proj):
    linhas = []
    for arq in sorted((proj.raiz / "pautas").glob("*.yaml")):
        achados = [(e, f) for e in ("aprovados", "revisao") for f in (proj.raiz / "saida" / e).glob(f"{arq.stem[:10]}_*_{arq.stem[11:]}.json")]
        linhas.append((arq.stem, json.loads(achados[0][1].read_text(encoding="utf-8"))["status"] if achados else "pauta"))
    return linhas
