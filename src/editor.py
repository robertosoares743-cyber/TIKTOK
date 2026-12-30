"""Do material original ao vídeo vertical, conforme o EDICAO.md."""
import re
import shutil
from pathlib import Path

from . import animacao, cenas
from .desenho import largura
from .core import ff, legenda
from .gates import OFICIAL
from .montagem import levar

LETRAS = Path(__file__).parent / "letras"
ROSTO = 820                      # altura da parte de cima na tela dividida (43%)
DIVISOR = 6
PAINEL = 1150                    # onde começa o painel de comentário, no layout de podcast
Y = {"credito": 1530, "marca": 250, "legenda": 1390, "pergunta": 1180}
Y_NOVO = {"credito": 312, "marca": 256, "legenda": 1420, "pergunta": 1312}  # marca e crédito no alto; imagem e legenda no meio da tela


def _cor(rgb, alfa="00"):
    return f"&H{alfa}{rgb[4:6]}{rgb[2:4]}{rgb[0:2]}"


def _hora(s):
    c = max(round(s * 100), 0)
    return f"{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}"


def _limpo(t):
    return re.sub(r"\s+", " ", str(t)).replace("\\", "/").replace("{", "(").replace("}", ")").strip()


def credito(criador, fonte):
    aviso = (criador.get("regras") or {}).get("aviso")  # há criador que exige dizer que o canal não é oficial
    return f"{criador['arroba']} • {fonte['plataforma']}" + (f" • {aviso}" if aviso else "")


ROTULOS = {"pt-BR": {"jogo": "Imagem do jogo", "foto": "Foto", "creditos": "Créditos", "fotos": "Fotos (Wikimedia Commons, recortadas)"},
           "en": {"jogo": "Game footage", "foto": "Photo", "creditos": "Credits", "fotos": "Photos (Wikimedia Commons, cropped)"}}


def rotulo(idioma, nome):
    return ROTULOS.get(idioma, ROTULOS["pt-BR"])[nome]


def credito_foto(i, idioma="pt-BR"):
    return f"{rotulo(idioma, 'jogo' if i['licenca'] == OFICIAL else 'foto')}: {i['autor']} ({i['licenca']})"


def layout(pauta):
    return pauta["quadro"].get("layout") or pauta["molde"]["layout"]


def _escada(valores, seco):
    """Expressão do FFmpeg para um valor que muda no tempo: [(t, x)], em degraus ou deslizando."""
    expr = f"{valores[-1][1]:.4f}"
    for (a, x), (b, y) in reversed(list(zip(valores, valores[1:]))):
        meio = f"{x:.4f}" if seco or b - a < .01 else f"({x:.4f}+({y - x:.4f})*(t-{a:.3f})/{b - a:.3f})"
        expr = f"if(lt(t,{b:.3f}),{meio},{expr})"
    return expr


def _foco(pauta, ps):
    f = pauta["quadro"].get("foco", .5)
    if not isinstance(f, list):
        return f"{float(f):.4f}"
    pontos = sorted((levar(ps, legenda.tempo(k["em"])), float(k["x"])) for k in f if levar(ps, legenda.tempo(k["em"])) is not None)
    return _escada([(0.0, pontos[0][1])] + pontos, pauta["molde"]["foco"] == "seco") if pontos else "0.5"


def _zoom(pauta, ps):
    """Aproximação rápida (0,25 s) nos pontos pedidos."""
    e = "1"
    for z in pauta["zooms"]:
        a = levar(ps, z["em"])
        if a is not None:
            e += f"+{z['escala'] - 1:.3f}*clip((in_time-{a:.3f})/0.25,0,1)*clip(({a + z['dura']:.3f}-in_time)/0.25,0,1)"
    return e


def trocas(p, imgs, fps):
    """Quadro em que cada imagem entra: na palavra que ela mostra, quando a pauta diz (na); senão, em partes iguais."""
    total = round((p["t1"] - p["t0"]) * fps)
    if len(p.get("_em") or []) == len(imgs):
        return [0, *(round((x - p["t0"]) * fps) for x in p["_em"][1:]), total]
    return [round(total * k / len(imgs)) for k in range(len(imgs) + 1)]


def roteiro_de_cenas(pauta, ps, falas):
    """[(cena, entra, sai, segundos de cada palavra, parâmetros)]: a cena entra no começo da frase e age na palavra dita."""
    saida = []
    for p in ps:
        cs = pauta["trechos"][p["trecho"]].get("cenas") if p["voz"] else None
        if not cs:
            continue
        ditas = [f for f in falas if f["nossa"] and p["t0"] - .01 <= f["ini"] < p["t1"]]
        cortes, marcas, k = [], [], 0
        for c in cs:
            i = k
            em = animacao.tempos({"na": c["quando"]}, ditas[k:])
            for w in c["quando"]:
                k = next(j for j in range(k, len(ditas)) if animacao.chave(ditas[j]["p"]) == animacao.chave(w)) + 1
            um = next(j for j in range(i, len(ditas)) if animacao.chave(ditas[j]["p"]) == animacao.chave(c["quando"][0]))
            while um > i and ditas[um - 1]["p"][-1] not in ".?!…":
                um -= 1
            cortes.append(ditas[um]["ini"] - .08)
            marcas.append(em)
        cortes[0] = p["t0"]
        saida += [(c["cena"], a, z, m, c) for c, a, z, m in zip(cs, cortes, cortes[1:] + [p["t1"]], marcas)]
    return saida


def narracoes(pauta, ps, arquivos, cfg, fps, pasta):
    """Imagem real das nossas narrações: fotos do assunto e cenas mudas do original, sempre em movimento. Devolve [(arquivo, pedaço)]."""
    saida = []
    for p in ps:
        imgs = pauta["trechos"][p["trecho"]]["imagens"] if p["voz"] else []
        if not imgs:
            continue
        total, nome, partes = round((p["t1"] - p["t0"]) * fps), f"real{p['trecho']}.mp4", []
        # escurece só a parte de baixo, onde ficam o título e a legenda
        sombra = (f";color=0x{cfg['identidade']['escuro']}:s=1080x1920:r={fps},format=rgba,trim=end_frame=1,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='215*clip((Y-760)/520,0,1)',loop=-1:1[sombra];"
                  "[f][sombra]overlay=shortest=1,scale=out_range=tv:out_color_matrix=bt709,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709:chroma_location=left,format=yuv420p[v]")  # foto e vídeo com os mesmos dados de cor: se mudam no meio, a imagem congela
        if pauta.get("molde_novo"):  # sem mancha: só uma faixa escura e leve atrás da legenda
            sombra = sombra.replace(f"0x{cfg['identidade']['escuro']}", "black").replace("215*clip((Y-760)/520,0,1)", "125*clip((Y-1180)/200,0,1)*clip((1760-Y)/200,0,1)")
        cortes = trocas(p, imgs, fps)
        for k, i in enumerate(imgs):  # uma por vez: juntas, as fotos grandes esgotam a memória
            q = cortes[k + 1] - cortes[k]
            if i.get("foto"):  # aproxima ou afasta devagar, alternando
                anda, entrada = f"{.12 / q:.6f}*on", ["-i", i["_arquivo"]]
                cheia = f"scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840:x='(iw-2160)*{float(i['x'])}':y=(ih-3840)/2,setsar=1"
                if i.get("inteira"):  # objeto largo, como um console: aparece inteiro, com a própria foto desfocada atrás
                    cheia = f"split[a][b];[a]{cheia},gblur=sigma=60,eq=brightness=-0.12[c];[b]scale=2160:-2:flags=lanczos,setsar=1[d];[c][d]overlay=0:1250-h/2"
                filtro = (f"[0:v]trim=end_frame=1,scale=in_range=pc:out_range=tv:out_color_matrix=bt709,setparams=range=tv:colorspace=bt709,format=yuv420p,{cheia},zoompan=z='{i['zoom']}+{anda if k % 2 == 0 else f'.12-{anda}'}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':"
                          f"d={q}:s=1080x1920:fps={fps},setpts=PTS-STARTPTS[f]")
            else:  # cena em câmera lenta, sem o som
                vel, alt = float(i.get("vel", .7)), round(1920 * i["zoom"] / 2) * 2
                entrada = ["-ss", f"{i['em']:.3f}", "-t", f"{q / fps * vel + .3:.3f}", "-i", arquivos[i["fonte"]]]
                filtro = (f"[0:v]setpts=(PTS-STARTPTS)/{vel},fps={fps},scale=-2:{alt}:flags=lanczos,crop=1080:1920:x='(iw-1080)*{float(i['x'])}':y='(ih-1920)*{float(i.get('y', .5))}',setsar=1,"
                          f"tpad=stop_mode=clone:stop_duration=1,trim=end_frame={q},setpts=PTS-STARTPTS[f]")
                if pauta.get("molde_novo"):  # a câmera empurra devagar; a cena nunca fica parada
                    filtro = filtro[:-3] + f",zoompan=z='1+{.08 / q:.6f}*on':x='iw/2-iw/zoom/2':y='ih*.38-ih*.38/zoom':d=1:s=1080x1920:fps={fps},setsar=1[f]"
            partes.append(f"real{p['trecho']}_{k}.mp4")
            ff.ffmpeg([*entrada, "-filter_complex", filtro + sombra, "-map", "[v]", "-frames:v", q, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-r", fps, partes[-1]], cwd=pasta)
        (pasta / "real.txt").write_text("".join(f"file '{x}'\n" for x in partes), encoding="utf-8")
        ff.ffmpeg(["-f", "concat", "-i", "real.txt", "-c", "copy", nome], cwd=pasta)
        saida.append((nome, p))
    return saida


def recorte_cheio(q):
    b = q.get("cheio")
    return f"crop=w=iw*{b[2]}:h=ih*{b[3]}:x=iw*{b[0]}:y=ih*{b[1]}," if b else ""


def planos(m, ps, falas):
    """[(início, fim, perto)]: na fala original, o enquadramento troca no começo de uma palavra, sem passar de plano_max_s."""
    saida, perto = [], False
    for p in (p for p in ps if not p["voz"]):
        a, inicios = p["t0"], [f["ini"] for f in falas if p["t0"] < f["ini"] < p["t1"]]
        while a < p["t1"] - .01:
            z = p["t1"]
            if z - a > m["plano_max_s"]:
                cabem = [x for x in inicios if a + 1.6 <= x <= a + m["plano_max_s"] and z - x >= 1.2]
                z = cabem[-1] if cabem else min(a + m["plano_max_s"], (a + z) / 2 if z - a < m["plano_max_s"] + 1.2 else z)
            saida.append((a, z, perto))
            a, perto = z, not perto
    return saida


def _avanco(pauta, cfg):
    """Zoom dos planos: aberto e perto se alternam em corte seco, e cada um avança devagar."""
    e = "1"
    for a, z, perto in reversed(pauta.get("_planos") or []):
        base = cfg["molde_novo"]["plano_perto"] if perto else 1
        e = f"if(between(in_time,{a - .001:.3f},{z - .001:.3f}),{base:.3f}+.04*(in_time-{a:.3f})/{max(z - a, .1):.3f},{e})"
    return e


def imagem(pauta, ps, cfg, fps):
    """Filtros que levam [src] a [q], em 1080x1920."""
    ps = [p for p in ps if not (p["voz"] and (pauta["trechos"][p["trecho"]]["imagens"] or pauta["trechos"][p["trecho"]].get("cenas")))] or ps  # foco e zoom valem para o trecho, não para a narração com imagem própria
    q, tipo, foco, zoom = pauta["quadro"], layout(pauta), _foco(pauta, ps), _zoom(pauta, ps)
    if pauta.get("_planos") and tipo == "cheia":  # escala o dobro antes de aproximar, para o avanço não tremer; a aproximação mira o rosto
        zoom = f"max({zoom},{_avanco(pauta, cfg)})"
        return (f"[src]{recorte_cheio(q)}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=w=1080:h=1920:x='(iw-1080)*({foco})':y=(ih-1920)/2,setsar=1,"
                f"scale=2160:3840:flags=bilinear,zoompan=z='{zoom}':x='iw/2-iw/zoom/2':y='ih*.38-ih*.38/zoom':d=1:s=1080x1920:fps={fps},setsar=1[q]")
    recorte = lambda b: f"crop=w=iw*{b[2]}:h=ih*{b[3]}:x=iw*{b[0]}:y=ih*{b[1]}," if b else ""
    cobrir = lambda alt, x="0.5": (f"scale=1080:{alt}:force_original_aspect_ratio=increase:flags=lanczos,"
                                   f"crop=w=1080:h={alt}:x='(iw-1080)*({x})':y=(ih-{alt})/2,setsar=1")
    perto = lambda alt: f",zoompan=z='{zoom}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x{alt}:fps={fps}" if zoom != "1" else ""
    if tipo == "dividida":
        return (f"[src]split[s1][s2];[s1]{recorte(q.get('cima'))}{cobrir(ROSTO)}{perto(ROSTO)}[cima];"
                f"[s2]{recorte(q.get('baixo'))}{cobrir(1920 - ROSTO, foco)}[baixo];"
                f"[cima][baixo]vstack,drawbox=x=0:y={ROSTO - DIVISOR // 2}:w=1080:h={DIVISOR}:color=0x{cfg['identidade']['destaque']}:t=fill[q]")
    if tipo == "painel":
        return (f"[src]{recorte(q.get('cheio'))}{cobrir(PAINEL, foco)}{perto(PAINEL)},pad=1080:1920:0:0:color=0x{cfg['identidade']['escuro']},"
                f"drawbox=x=0:y={PAINEL - DIVISOR // 2}:w=1080:h={DIVISOR}:color=0x{cfg['identidade']['destaque']}:t=fill[q]")
    if tipo == "fundo":
        return (f"[src]split[s1][s2];[s1]{cobrir(1920)},gblur=sigma=32,eq=brightness=-0.18[tras];"
                f"[s2]scale=1080:-2:flags=lanczos,setsar=1[frente];[tras][frente]overlay=0:(H-h)/2{perto(1920)}[q]")
    return f"[src]{recorte(q.get('cheio'))}{cobrir(1920, foco)}{perto(1920)}[q]"


def fatias(texto, n):
    """Parte a tradução em linhas curtas, de preferência no fim da frase."""
    partes, atual = [], ""
    for w in _limpo(texto).split():
        if atual and len(atual) + 1 + len(w) > n:
            partes.append(atual)
            atual = w
        else:
            atual = f"{atual} {w}".strip()
        if atual[-1] in ".?!" and len(atual) >= n * .45:
            partes.append(atual)
            atual = ""
    return partes + ([atual] if atual else [])


def em_ingles(texto, a, b, falas):
    """[(início, fim, frase)]: cada frase em inglês fica na tela junto da frase em português que ela traduz, e sai com ela."""
    pt = legenda.por_frase([w for w in falas if a - .01 <= w["ini"] < b - .01])
    en = [x for x in re.split(r"(?<=[.!?…])\s+", _limpo(texto).strip()) if x]
    if len(pt) != len(en):  # sem par certo, reparte pelo tempo; no molde novo a trava reprova antes
        return [(a, b, texto)]
    return [(g[0]["ini"], min(g[-1]["fim"] + .15, pt[k + 1][0]["ini"] if k + 1 < len(pt) else b), x) for k, (g, x) in enumerate(zip(pt, en))]


def alturas(pauta):
    """Onde ficam gancho e contexto. Na tela dividida eles fogem do rosto."""
    dividida = layout(pauta) == "dividida"
    painel = layout(pauta) == "painel"  # ali o rosto ocupa o alto do quadro
    gancho = int(pauta["quadro"].get("y_gancho") or (ROSTO - 95 if dividida else 860 if painel else 400))
    return gancho, int(pauta["quadro"].get("y_contexto") or (ROSTO + 95 if dividida else 900 if painel else 620))


def escrever_textos(cfg, pauta, criador, ps, falas, arq):
    """Todo o texto da tela em um .ass, preso à área que a interface do TikTok não cobre."""
    ident, tx, z, dur = cfg["identidade"], cfg["texto"], cfg["zona"], ps[-1]["t1"]
    branco, escuro, destaque = _cor("FFFFFF"), _cor(ident["escuro"]), _cor(ident["destaque"])
    novo = bool(pauta.get("molde_novo"))
    Y = Y_NOVO if novo else globals()["Y"]
    centro, esq, dir_ = (z["x0"] + z["x1"]) // 2, z["x0"], 1080 - z["x1"]
    estilo = lambda nome, corpo, cor, borda, caixa=1, fundo=escuro: (
        f"Style: {nome},{ident['fonte']},{corpo},{cor},{cor},{fundo},{fundo},0,0,0,0,100,100,1,0,{caixa},{borda},{0 if caixa == 3 else 2},5,{esq},{dir_},0,1")
    cab = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
           "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           estilo("Gancho", 100, branco, 7), estilo("Legenda", cfg["molde_novo"]["legenda_tamanho"] if novo else tx["legenda_tamanho"], branco, 6), estilo("Contexto", 44, escuro, 12, 3, destaque),
           estilo("Credito", 32, branco, 3), estilo("Marca", 28, "&H60FFFFFF", 2), estilo("Numero", 150, destaque, 8), estilo("Painel", 62, branco, 0), estilo("Ingles", tx.get("en_tamanho", 34), "&H20FFFFFF", 3), "",
           "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    linhas = []

    def por(a, b, nome, y, texto, x=centro, an=5, camada=2):
        if b - a > .01:
            linhas.append(f"Dialogue: {camada},{_hora(a)},{_hora(b)},{nome},,0,0,0,,{{\\an{an}\\pos({x},{y})}}{texto}")

    y_gancho, y_contexto = alturas(pauta)
    painel = layout(pauta) == "painel"
    nossa = pauta["conducao"] == "tela"  # podcast: a nossa voz só corre sobre imagem própria, nunca sobre quem está falando
    y_legenda = PAINEL - 80 if painel else Y["legenda"]
    pintar = lambda t: re.sub(r"\*([^*]+)\*", lambda m: f"{{\\c{destaque}&}}{m[1]}{{\\c{branco}&}}", _limpo(t))
    livre = min(tx["gancho_s"], dur)
    y_titulo = 1040 if nossa else 900  # com imagem própria, o título fica abaixo do rosto
    por(0, livre, "Gancho", y_titulo if nossa else y_gancho, f"{{\\fs{100 if len(pauta['gancho']) <= 26 else 82}{'' if not novo else chr(92) + 't(0,160,' + chr(92) + 'fscx108' + chr(92) + 'fscy108)' + chr(92) + 't(160,300,' + chr(92) + 'fscx100' + chr(92) + 'fscy100)'}\\fad(0,150)}}{pintar(pauta['gancho'])}")

    fim_pergunta = max(dur - (4 if painel else 2.5), livre)
    avisos = [(levar(ps, c["em"]), c["texto"]) for c in pauta["contexto"]]
    comeco = {}
    for p in ps:
        comeco.setdefault(p["trecho"], p["t0"])
    numerados = [n for n, t in enumerate(pauta["trechos"]) if t["rotulo"]]
    if painel:  # o comentário fica à vista enquanto o trecho roda; o último cede lugar à pergunta
        blocos = []
        for p in ps:
            t = pauta["trechos"][p["trecho"]]
            if blocos and blocos[-1][2:] == [t["rotulo"], t["comentario"]]:
                blocos[-1][1] = p["t1"]
            else:
                blocos.append([p["t0"], p["t1"], t["rotulo"], t["comentario"]])
        fim_pergunta = max(fim_pergunta, (blocos[-1][0] + dur) / 2)  # num trecho final curto, a pergunta não engole o comentário
        for a, b, rotulo, dito in blocos:
            b = min(b, fim_pergunta)
            por(a, b, "Contexto", PAINEL + 65, _limpo(rotulo).upper() if rotulo else "", camada=3)
            por(a, b, "Painel", PAINEL + 215, f"{{\\fad(150,0)}}{pintar(dito)}")
        por(fim_pergunta, dur, "Painel", PAINEL + 215, f"{{\\fs76\\c{destaque}&\\fad(150,0)}}{_limpo(pauta['fecho'])}")
    elif pauta["formato"] != "top":
        avisos += [(comeco[n], pauta["trechos"][n]["rotulo"]) for n in numerados]
    if novo:
        avisos = [x for x in avisos if x[0] is not None and x[0] >= livre]
    telas = []  # quando cada cartela fica na tela; os segundos do gancho não contam
    for p in ps:
        if (titulo := pauta["trechos"][p["trecho"]]["cartela"]) and not pauta["trechos"][p["trecho"]].get("cenas"):  # a cena já traz as suas palavras
            telas.append((p["t0"], p["t1"] if nossa else min(max(p["t0"], livre) + tx["cartela_s"], p["t1"]), titulo))
    fora = lambda a: a if nossa else next((z for i, z, _ in telas if i <= a < z), a)  # aviso não divide a tela com a cartela, salvo na tela nossa, que tem lugar para os dois
    avisos = sorted((fora(max(a, livre)), _limpo(t)) for a, t in avisos if a is not None and t.strip())
    for k, (a, t) in enumerate(avisos):
        por(a, min(a + max(2.5, .4 * len(t.split())), avisos[k + 1][0] if k + 1 < len(avisos) else dur), "Contexto", y_contexto, f"{{\\fad(100,100)}}{t}")
    if pauta["formato"] == "top":  # contagem regressiva à vista enquanto o item está na tela
        for k, n in enumerate(numerados):
            a, b = comeco[n], comeco[numerados[k + 1]] if k + 1 < len(numerados) else dur
            b = next((p["t0"] for p in ps if p["trecho"] > n and p["voz"] and pauta["trechos"][p["trecho"]]["cartela"]), b)  # a cartela do próximo item não leva o número do anterior
            por(a, min(b, fim_pergunta) if pauta["fecho"] else b, "Numero", 1190, str(len(numerados) - k))
            por(max(a, livre), min(max(a, livre) + 2.5, b), "Contexto", y_contexto, _limpo(pauta["trechos"][n]["rotulo"]))
    if pauta["frase"]:  # fala-âncora fixa no topo, como nos podcasts que o público printa
        por(livre, dur, "Contexto", 400 if novo else 320, f"{{\\fs60}}{_limpo(pauta['frase'])}")
    if pauta["fecho"] and not painel:
        por(fim_pergunta, dur, "Contexto", Y["pergunta"], _limpo(pauta["fecho"]))

    grupos = legenda.agrupar(falas, tx["legenda_palavras"], tx["legenda_letras"])
    for n, g in enumerate(grupos):
        for k, w in enumerate(g):
            fim = g[k + 1]["ini"] if k + 1 < len(g) else min(w["fim"] + .15, grupos[n + 1][0]["ini"] if n + 1 < len(grupos) else dur)
            por(w["ini"], fim, "Legenda", y_legenda, camada=1, texto=" ".join(
                f"{{\\c{destaque}&}}{_limpo(x['p']).upper()}{{\\c{branco}&}}" if j == k else _limpo(x["p"]).upper() for j, x in enumerate(g)))
    y_en = y_legenda - 76 if painel else y_legenda + 78  # pequena e discreta: não disputa com a legenda em português
    for n, t in enumerate(pauta["trechos"]):
        seus = [p for p in ps if p["trecho"] == n]
        if t.get("en") and seus:
            for a, b, frase in em_ingles(t["en"], seus[0]["t0"], seus[-1]["t1"], falas):
                partes = fatias(frase, tx.get("en_letras", 46))
                total, c = sum(len(x) for x in partes), a
                for x in partes:
                    d = (b - a) * len(x) / total
                    por(c, c + d, "Ingles", y_en, _limpo(x), camada=1)
                    c += d
    forma = lambda cor, x, y, larg, alt, extra: f"{{\\an7\\pos({x},{y})\\bord0\\shad0\\1c{cor}&{extra}\\p1}}m 0 0 l {larg} 0 {larg} {alt} 0 {alt}{{\\p0}}"
    for a, b, titulo in telas:  # cartela: a imagem escurece na cor da marca e uma linha avança com a narração
        linha = f"\\fscx0\\t(0,{round((b - a) * 1000)},\\fscx100)"
        fundo = [] if nossa else [forma(escuro, 0, 0, 1080, 1920, "\\1a&H78&\\fad(0,200)")]  # a imagem real continua à vista
        if novo:  # o título de cada parte entra, é lido e sai: a tela fica com a imagem e a legenda
            por(max(a, livre), min(a + cfg["molde_novo"]["cartela_s"], b), "Gancho", y_titulo, f"{{\\fs104\\fscx135\\fscy135\\t(0,180,\\fscx100\\fscy100)\\fad(80,150)}}{pintar(titulo)}")
            continue
        for desenho in (*fundo, forma(destaque, esq, y_titulo + 85 if nossa else 1080, z["x1"] - esq, 10, linha)):
            linhas.append(f"Dialogue: 0,{_hora(a)},{_hora(b)},Legenda,,0,0,0,,{desenho}")
        por(max(a, livre), b, "Gancho", y_titulo, f"{{\\fs120\\fad(120,0)}}{pintar(titulo)}")
    for p in ps:
        if p["voz"] and pauta["trechos"][p["trecho"]].get("cenas"):  # desenho nunca passa por registro real
            por(p["t0"], p["t1"], "Credito", Y["credito"], f"Cena desenhada • {_limpo(pauta['marca'])}", camada=3)
            continue
        if p["voz"] and (imgs := pauta["trechos"][p["trecho"]]["imagens"]):  # cada imagem leva o seu crédito
            fps = pauta.get("fps") or 30  # a troca cai no mesmo quadro em que narracoes() troca a imagem; senão o selo erra por um instante
            cortes = trocas(p, imgs, fps)
            troca = lambda k: p["t0"] if not k else p["t1"] if k == len(imgs) else p["t0"] + cortes[k] / fps - .01
            for k, i in enumerate(imgs):
                dito = credito_foto(i, pauta.get('idioma', 'pt-BR')) if i.get("foto") else credito(criador, pauta["fontes"][i["fonte"]])
                por(troca(k), troca(k + 1), "Credito", Y["credito"], _limpo(dito), camada=3)
                if i.get("selo"):  # comparação: diz o que é jogo e o que é vida real
                    por(troca(k), troca(k + 1), "Contexto", 400 if novo else 320, f"{{\\fs60}}{_limpo(i['selo'])}")
            continue
        por(p["t0"], p["t1"], "Credito", Y["credito"], _limpo(credito(criador, pauta["fontes"][p["fonte"]])), camada=3)
    solto = lambda a, b, texto, camada=3: linhas.append(f"Dialogue: {camada},{_hora(a)},{_hora(b)},Legenda,,0,0,0,,{texto}") if b - a > .01 else None
    for p in ps:
        if a := pauta["trechos"][p["trecho"]].get("animacao"):
            animacao.desenhar(a, *janela(a, p, livre), forma, por, solto, (branco, escuro, destaque), _limpo)
    com_simbolo = novo and pauta["conta"] == "@cortesecreto.br"
    larg = largura(pauta["marca"], 13.7) + len(pauta["marca"])  # símbolo e nome formam um grupo só, no meio da tela
    lado = round(centro - (84 + larg) / 2)
    if com_simbolo:  # o elemento da casa é só desta conta; a outra terá o dela
        viradas = [p["t0"] for k, p in enumerate(ps) if not k or ps[k - 1]["trecho"] != p["trecho"]] + [dur]
        for a, b in zip(viradas, viradas[1:]):
            for d in animacao.fechadura(destaque, escuro, lado + 34, Y["marca"], "\\frz-90\\t(0,350,\\frz0)"):
                solto(a, b, d, 4)
    por(0, dur, "Marca", Y["marca"], pauta["marca"], *((lado + 84, 4) if com_simbolo else (centro, 5)), 3)
    arq.write_text("\n".join(cab + linhas) + "\n", encoding="utf-8")


def _entradas(ps, arquivos):
    return [x for p in ps for x in ("-ss", f"{p['ini']:.4f}", "-t", f"{p['fim'] - p['ini']:.4f}", "-i", arquivos[p["fonte"]])]


def nivelar(a, pasta):
    """Filtro que leva pasta/som.wav ao volume do canal, já contando o que o limitador tira."""
    m = ff.medir_som(pasta / "som.wav")
    ganho = a["lufs"] - m["input_i"]
    if m["input_i"] <= -70:
        return "anull"
    # ganho fixo preserva a dinâmica da risada; o limitador segura só os picos
    filtro = lambda g: f"volume={g:.2f}dB,aresample=192000,alimiter=limit={10 ** (a['pico_db'] / 20):.4f}:attack=2:release=60:level=disabled,aresample=48000"
    for _ in range(5):  # o limitador também baixa o volume: mede de novo e compensa
        ff.ffmpeg(["-i", "som.wav", "-af", filtro(ganho), "-c:a", "pcm_s16le", "nivel.wav"], cwd=pasta)
        falta = a["lufs"] - ff.medir_som(pasta / "nivel.wav")["input_i"]
        if abs(falta) < .3:
            break
        ganho += falta
    return filtro(ganho)


def janela(a, p, livre):
    """Quando a animação do trecho entra e sai."""
    ini = max(a["_em"][0] - .1 if a.get("_em") else p["t0"] + float(a.get("em", 2.7)), livre)
    return ini, min(ini + float(a.get("dura", 6)), p["t1"])


def momentos_de_som(cfg, pauta, ps):
    """[(segundo, som)]: passagem na entrada da nossa parte, golpe na animação e clique quando o resultado fecha."""
    sons, livre = [], cfg["texto"]["gancho_s"]
    for p in ps:
        t = pauta["trechos"][p["trecho"]]
        if p["voz"]:
            sons.append((max(p["t0"] - .12, 0), "passagem"))
        if a := t.get("animacao"):
            ini, fim = janela(a, p, livre)
            if len(em := a.get("_em") or []) > 1:  # um som por elemento, na palavra que o nomeia
                sons += [(max(x, ini), "golpe") for x in em[:-1]] + [(max(em[-1], ini), "clique")]
                continue
            sons += [(ini, "golpe"), (ini + {"versus": (fim - ini) * .55, "contador": min(1.4, (fim - ini) * .6)}.get(a["tipo"], .7), "clique")]
    for k, (_, a, _, em, _) in enumerate(pauta.get("_cenas") or []):  # cada gesto da cena tem o seu som, na palavra dita
        sons += [(max(a - .06, 0), "passagem")] * bool(k) + [(x, "golpe") for x in em[:-1]] + [(em[-1], "clique" if len(em) > 1 else "golpe")]
    return sons


def _som(cfg, pauta, ps, arquivos, vozes, pasta):
    """Som inteiro primeiro, para medir e só então levar ao volume certo."""
    filtros, emenda = [], cfg["montagem"]["emenda_ms"] / 1000
    tem = {n: ff.sondar(a)["audio"] for n, a in enumerate(arquivos)}
    args, narradas = _entradas(ps, arquivos), [p for p in ps if p["voz"]]
    for p in narradas:
        args += ["-i", pasta / vozes[p["trecho"]]["arquivo"]]
    for k, p in enumerate(ps):
        dur = p["fim"] - p["ini"]
        if p["voz"]:  # a imagem corre muda: nunca falamos por cima do criador
            origem = f"[{len(ps) + narradas.index(p)}:a]"
        else:
            origem = f"[{k}:a]" if tem[p["fonte"]] else "anullsrc=r=48000:cl=stereo,"
        limpeza = "" if p["voz"] or not tem[p["fonte"]] else "highpass=f=70,afftdn=nr=8:nf=-40,"
        filtros.append(f"{origem}{limpeza}aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:{dur:.4f},"
                       f"afade=t=in:d={emenda},afade=t=out:st={dur - emenda:.4f}:d={emenda}[a{k}]")
    filtros.append("".join(f"[a{k}]" for k in range(len(ps))) + f"concat=n={len(ps)}:v=0:a=1[a]")
    if pauta.get("molde_novo"):  # desenho de som: o movimento na tela tem o seu som, feito por nós
        from .sons import trilha
        trilha(momentos_de_som(cfg, pauta, ps), ps[-1]["t1"], cfg["molde_novo"]["sons_db"], pasta / "efeitos.wav")
        filtros[-1] = filtros[-1][:-3] + "[fala]"
        filtros.append(f"[fala][{len(ps) + len(narradas)}:a]amix=inputs=2:duration=first:normalize=0[a]")
        args += ["-i", pasta / "efeitos.wav"]
    ff.ffmpeg([*args, "-filter_complex", ";".join(filtros), "-map", "[a]", "-c:a", "pcm_s16le", "som.wav"], cwd=pasta)
    return nivelar(cfg["audio"], pasta)


def montar(cfg, pauta, criador, arquivos, ps, falas, vozes, pasta, saida):
    dur, base = ps[-1]["t1"], ff.sondar(arquivos[ps[0]["fonte"]])
    fps = pauta["fps"]
    (pasta / "letras").mkdir(exist_ok=True)
    shutil.copy(LETRAS / "Anton-Regular.ttf", pasta / "letras")
    for p in ps:
        if a := pauta["trechos"][p["trecho"]].get("animacao"):
            a["_em"] = animacao.tempos(a, [f for f in falas if f["nossa"] and p["t0"] - .01 <= f["ini"] < p["t1"]])
        imgs = pauta["trechos"][p["trecho"]]["imagens"] if p["voz"] else []
        if imgs and all(i.get("na") for i in imgs):
            p["_em"] = animacao.tempos({"na": [i["na"] for i in imgs]}, [f for f in falas if f["nossa"] and p["t0"] - .01 <= f["ini"] < p["t1"]])
    pauta["_cenas"] = roteiro_de_cenas(pauta, ps, falas)
    pauta["_planos"] = planos(cfg["molde_novo"], ps, falas) if pauta.get("molde_novo") else []
    escrever_textos(cfg, pauta, criador, ps, falas, pasta / "textos.ass")
    if pauta["_cenas"]:
        cab = (pasta / "textos.ass").read_text(encoding="utf-8").split("[V4+ Styles]")[0]
        (pasta / "cenas.ass").write_text(cab + cenas.ESTILO + "\n".join(cenas.eventos(pauta["_cenas"], cfg["identidade"]["destaque"], [f for f in falas if f["nossa"]])) + "\n", encoding="utf-8")
    volume = _som(cfg, pauta, ps, arquivos, vozes, pasta)
    larg, alt = base["largura"] // 2 * 2, base["altura"] // 2 * 2
    filtros = []
    for k, p in enumerate(ps):
        # no top, a passagem de um número para outro é sempre o mesmo clarão curto
        virada = ",fade=t=in:st=0:d=0.12:color=white" if pauta["formato"] == "top" and k and ps[k - 1]["trecho"] != p["trecho"] else ""
        filtros.append(f"[{k}:v]fps={fps},scale={larg}:{alt}:force_original_aspect_ratio=decrease,pad={larg}:{alt}:-1:-1,setsar=1,setpts=PTS-STARTPTS,"
                       f"tpad=stop_mode=clone:stop_duration={p['fim'] - p['ini'] + 1:.2f},trim=end_frame={round((p['fim'] - p['ini']) * fps)},format=yuv420p{virada}[v{k}]")
    filtros.append("".join(f"[v{k}]" for k in range(len(ps))) + f"concat=n={len(ps)}:v=1:a=0[src]")
    filtros.append(imagem(pauta, ps, cfg, fps))
    reais, base_q = narracoes(pauta, ps, arquivos, cfg, fps, pasta), "[q]"
    for k, (_, p) in enumerate(reais):
        filtros.append(f"[{len(ps) + 1 + k}:v]setpts=PTS-STARTPTS+{p['t0']:.4f}/TB[r{k}];{base_q}[r{k}]overlay=eof_action=pass:enable='between(t,{p['t0'] - .5 / fps:.4f},{p['t1'] - .5 / fps:.4f})'[q{k}]")
        base_q = f"[q{k}]"
    if pauta["_cenas"]:
        filtros.append(base_q + "ass=cenas.ass[desenho]")
        base_q = "[desenho]"
    filtros.append(base_q + "ass=textos.ass:fontsdir=letras,format=yuv420p[v]")
    v = cfg["video"]
    ff.ffmpeg([*_entradas(ps, arquivos), "-i", "som.wav", *(x for r, _ in reais for x in ("-i", r)), "-filter_complex", ";".join(filtros) + f";[{len(ps)}:a]{volume}[a]", "-map", "[v]", "-map", "[a]",
               "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-b:v", f"{v['bitrate_mbps']}M", "-maxrate", f"{v['bitrate_max_mbps']}M",
               "-bufsize", f"{v['bitrate_max_mbps'] * 2}M", "-r", fps, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{dur:.4f}", saida], cwd=pasta)
    capa(cfg, pauta, ps, saida, pasta)
    ff.ffmpeg(["-i", saida, "-vf", f"fps=10/{dur:.3f},scale=300:-2,tile=5x2:padding=6", "-frames:v", "1", "-update", "1", saida.with_name(saida.stem + "_quadros.jpg")], cwd=pasta)
    return dur


def letreiro(texto):
    """Texto da capa em linhas curtas e no maior corpo que cabe: precisa ser lido na miniatura (THUMBNAIL.md)."""
    w = texto.split()
    linhas = min((c for n in range(1, len(w) + 1) for c in _quebras(w, n) if n <= 2), key=lambda c: (max(map(len, c)), len(c)))
    return r"\N".join(linhas), max(150, min(300, int(2900 / max(map(len, linhas)))))


def _quebras(w, n):
    if n == 1:
        return [[" ".join(w)]]
    return [[" ".join(w[:i])] + r for i in range(1, len(w) - n + 2) for r in _quebras(w[i:], n - 1)]


def capa(cfg, pauta, ps, video, pasta):
    """Quadro do pico com até 4 palavras."""
    ident, t = cfg["identidade"], levar(ps, pauta["capa"]["em"]) or 0
    texto, corpo = letreiro(_limpo(pauta["capa"]["texto"]).upper())
    (pasta / "capa.ass").write_text("\n".join([
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Capa,{ident['fonte']},{corpo},{_cor(ident['destaque'])},{_cor(ident['escuro'])},{_cor(ident['escuro'])},1,12,3,5,80,80,0,1", "",
        "[Events]", "Format: Layer, Start, End, Style, Text", f"Dialogue: 0,0:00:00.00,0:00:10.00,Capa,{{\\pos(540,{int(pauta['quadro'].get('y_capa') or (PAINEL + 215 if layout(pauta) == 'painel' else 1000))})}}{texto}"]) + "\n", encoding="utf-8")
    if foto := pauta["capa"].get("_arquivo"):
        ff.ffmpeg(["-i", foto, "-vf", f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:x='(iw-1080)*{pauta['capa']['x']}':y=(ih-1920)/2,setsar=1,ass=capa.ass:fontsdir=letras",
                   "-frames:v", "1", "-update", "1", "-q:v", "2", video.with_name(video.stem + "_capa.jpg")], cwd=pasta)
        return
    # refaz o quadro sem os outros textos: a capa sai limpa
    p = next(x for x in ps if x["t0"] <= t < x["t1"])
    foco = pauta["quadro"].get("foco", .5)
    if isinstance(foco, list):  # vale o enquadramento do instante da capa, não o primeiro da lista
        foco = float(([f for f in foco if legenda.tempo(f["em"]) <= pauta["capa"]["em"]] or foco[:1])[-1]["x"])
    limpa = {**pauta, "zooms": [], "_planos": [], "quadro": {**pauta["quadro"], "foco": foco}}
    ff.ffmpeg(["-ss", f"{p['ini'] + t - p['t0']:.3f}", "-i", pauta["_arquivos"][p["fonte"]], "-filter_complex",
               "[0:v]trim=end_frame=1,setpts=0[src];" + imagem(limpa, ps, cfg, 30) + ";[q]ass=capa.ass:fontsdir=letras[v]",
               "-map", "[v]", "-frames:v", "1", "-update", "1", "-q:v", "2", video.with_name(video.stem + "_capa.jpg")], cwd=pasta)
