"""Um registro por vídeo publicado: conta, duração, formato, verificação da plataforma e métrica posterior.

Auditoria de 28/12/2026: auditar não pode exigir abrir arquivo por arquivo. python main.py registro
Lê as fichas de saida/aprovados, os links anotados nos .md da raiz, registro/verificacoes.csv e a leitura mais nova
de registro/metricas_AAAA-MM-DD.csv; escreve registro/videos.csv, METRICAS.md e DIREITOS.md."""
import csv
import json
import re
import statistics
from collections import defaultdict

CAMPOS = ["video", "conta", "publicado", "id", "formato", "ancora", "monetizacao", "idioma", "duracao_s", "voz", "pedido", "verificacao",
          "visualizacoes", "curtidas", "comentarios", "compartilhamentos", "salvos", "tempo_medio_s", "completo_pct", "seguidores", "parou_em", "medido_em", "link",
          "formato_casa", "molde", "pedido_em_s", "retencao_3s"]
PADRAO = "não anotada"  # quem publica anota em registro/verificacoes.csv; o registro não afirma o que ninguém escreveu


def _ler(arq):
    with open(arq, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def _num(t):
    t = str(t or "0").replace("s", "").replace("%", "").replace(",", "")
    try:
        return float(t)
    except ValueError:
        return 0.0


def links(raiz):
    """{número do vídeo: (conta, link, células da linha)} a partir das tabelas dos .md."""
    achados = {}
    for arq in raiz.glob("*.md"):
        for linha in arq.read_text(encoding="utf-8").splitlines():
            m = re.search(r"https://www\.tiktok\.com/(@[\w.]+)/video/(\d+)", linha)
            if m and linha.lstrip().startswith("|"):
                achados.setdefault(m[2], (m[1], m[0], [c for c in (c.strip(" `") for c in linha.split("|")) if re.fullmatch(r"[a-z0-9][a-z0-9-]{2,50}", c)]))
    return achados


def montar(raiz):
    reg = raiz / "registro"
    reg.mkdir(exist_ok=True)
    antigas = {l["video"]: l for l in _ler(reg / "videos.csv")} if (reg / "videos.csv").exists() else {}
    verif = {l["video"]: l["verificacao"] for l in _ler(reg / "verificacoes.csv")} if (reg / "verificacoes.csv").exists() else {}
    ret = {l["video"]: l["retencao_3s"] for l in _ler(reg / "retencao_3s.csv")} if (reg / "retencao_3s.csv").exists() else {}  # INTRO_3D.md: lida no gráfico do TikTok Studio
    leituras = sorted(reg.glob("metricas_*.csv"))
    metr, medido = ({l["video"]: l for l in _ler(leituras[-1])}, leituras[-1].stem[9:]) if leituras else ({}, "")
    fichas = defaultdict(list)
    for arq in (raiz / "saida" / "aprovados").glob("*.json"):
        f = json.loads(arq.read_text(encoding="utf-8"))
        fichas[(f.get("conta") or "@cortesecreto.br", f["id"][11:])].append(f)
    linhas = dict(antigas)
    for video, (conta, link, celulas) in links(raiz).items():
        cand = next((fichas[k] for c in celulas for k in ((conta, c), (conta, "gta-6-" + c)) if k in fichas), [])
        slug = max(celulas, key=len, default="")
        l = {**dict.fromkeys(CAMPOS, ""), **(antigas.get(video) or {}), "video": video, "conta": conta, "link": link}
        if cand:
            f = max(cand, key=lambda f: f["id"])
            voz = f.get("voz") or {}
            l.update(id=f["id"], formato=f["formato"], ancora=f["criador"], monetizacao=f["monetizacao"], idioma=f.get("idioma") or "pt-BR", duracao_s=f["duracao_s"],
                     formato_casa=(f.get("embalagem") or {}).get("formato_casa") or "", molde="novo" if f.get("molde_novo") else "antigo", pedido_em_s=(f.get("cta") or {}).get("falado_em_s") or "",
                     voz=(voz.get("voz") or "supertonic-3 F2") if f.get("conducao") != "texto" else "sem voz", pedido=(f.get("cta") or {}).get("tipo") or "comentar")
        elif not l["id"]:
            l["id"] = slug
        l["verificacao"] = verif.get(video) or l.get("verificacao") or PADRAO
        l["retencao_3s"] = ret.get(video) or l.get("retencao_3s") or ""
        if m := metr.get(video):
            l.update(publicado=m["publicado"], visualizacoes=m["visualizacoes"], curtidas=m["curtidas"], comentarios=m["comentarios"], compartilhamentos=m["compartilhamentos"], salvos=m["salvos"],
                     tempo_medio_s=_num(m["tempo_medio"]), completo_pct=_num(m["completo"]), seguidores=m["seguidores"], parou_em=m["parou_em"], medido_em=medido)
        linhas[video] = l
    for video, texto in verif.items():  # vale também para vídeo que saiu das tabelas (apagado no TikTok)
        if video in linhas:
            linhas[video]["verificacao"] = texto
    ordem = sorted(linhas.values(), key=lambda l: l["video"])
    with open(reg / "videos.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CAMPOS, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(ordem)
    (raiz / "METRICAS.md").write_text(resumo(ordem, medido), encoding="utf-8", newline="\n")
    if (raiz / "criadores.yaml").exists():
        direitos(raiz, medido or "data não informada")
    return ordem


def direitos(raiz, hoje):
    """DIREITOS.md: o que cada âncora permite hoje, tirado de criadores.yaml com a mesma trava que o pipeline usa."""
    import yaml
    from . import gates
    cs = yaml.safe_load((raiz / "criadores.yaml").read_text(encoding="utf-8"))["criadores"]
    saida = ["# DIREITOS.md — base de direitos por âncora", "",
             f"Gerado por `python main.py registro` em {hoje} a partir de `criadores.yaml`, com a mesma trava que o pipeline usa (`gates.politica`). Para mudar, edite `criadores.yaml` e gere de novo.",
             "\"Decisão do dono\" não é autorização do criador: é ordem do Matheus, com o risco da conta, e só ele põe um nome nesse estado.", "",
             "| Âncora | Situação | Pode entrar em vídeo hoje | Entra na monetização | Condições | Fonte da regra | Conferida em |", "|---|---|---|---|---|---|---|"]
    for n, c in cs.items():
        erros, camp = gates.politica(n, c), c.get("campeonato")
        if erros:
            pode = "não: " + erros[0]
        elif camp and not camp.get("inscrito"):
            pode = f"não: depende de inscrição do Matheus no campeonato (até {camp.get('ate')})"
        elif c["politica"] == gates.ORDEM:
            pode = f"sim, por ordem de {c['ordem']['por']} em {c['ordem']['em']}"
        else:
            pode = "sim, dentro das condições"
        receita = "não (uso não comercial)" if c.get("tipo") == "oficial" else "não (campeonato pago é conteúdo comercial)" if camp else "sim, se o vídeo passar nas travas" if not erros else "—"
        saida.append(f"| {c['nome']} (`{n}`) | {c['politica']} | {pode} | {receita} | {str(c.get('condicoes') or '').replace('|', '/')} | {c.get('politica_fonte') or 'não achei regra pública'} | {c.get('verificada_em') or '—'} |")
    (raiz / "DIREITOS.md").write_text("\n".join(saida) + "\n", encoding="utf-8", newline="\n")


def _grupo(titulo, linhas, chave):
    grupos = defaultdict(list)
    for l in linhas:
        grupos[chave(l) or "?"].append(l)
    saida = [f"### {titulo}", "", "| Grupo | Vídeos | Sem visualização | Visualizações | Mediana | Tempo médio | Viu até o fim | Seguidores por 100 visualizações |", "|---|---|---|---|---|---|---|---|"]
    for nome, ls in sorted(grupos.items()):
        v = [_num(l["visualizacoes"]) for l in ls]
        vistos = [l for l in ls if _num(l["visualizacoes"]) > 0]
        peso = sum(_num(l["visualizacoes"]) for l in vistos) or 1
        tm = sum(_num(l["tempo_medio_s"]) * _num(l["visualizacoes"]) for l in vistos) / peso
        fim = sum(_num(l["completo_pct"]) * _num(l["visualizacoes"]) for l in vistos) / peso
        seg = sum(_num(l["seguidores"]) for l in ls) * 100 / (sum(v) or 1)
        saida.append(f"| {nome} | {len(ls)} | {sum(x == 0 for x in v)} | {sum(v):.0f} | {statistics.median(v):.0f} | {tm:.1f} s | {fim:.1f}% | {seg:.2f} |")
    return saida + [""]


def resumo(linhas, medido):
    medidas = [l for l in linhas if l.get("medido_em")]
    saida = ["# METRICAS.md — leitura das métricas por vídeo", "",
             f"Gerado por `python main.py registro` com a leitura de {medido or 'nenhuma data'} do TikTok Studio. O registro vídeo a vídeo está em `registro/videos.csv`.",
             "O TikTok não mostra taxa de clique da capa; por isso essa coluna não existe aqui. Tempo médio e \"viu até o fim\" são médias pesadas pelas visualizações.", ""]
    for conta in sorted({l["conta"] for l in linhas}):
        ls = [l for l in medidas if l["conta"] == conta]
        saida += [f"## {conta}", ""]
        if not ls:
            saida += [f"Sem leitura de métricas nesta data ({sum(l['conta'] == conta for l in linhas)} vídeos registrados). A leitura desta conta é da sessão que posta nela.", ""]
            continue
        saida += _grupo("Por dia de publicação", ls, lambda l: l["publicado"]) + _grupo("Por formato", ls, lambda l: l["formato"]) + _grupo("Por âncora", ls, lambda l: l["ancora"])
        saida += _grupo("Tema principal e tema sem receita", ls, lambda l: {"nenhuma": "GTA VI, sem receita", "recompensas": "podcast e streamer, monetizável"}.get(l["monetizacao"], l["monetizacao"]))
        saida += _grupo("Por verificação do TikTok ao publicar", ls, lambda l: l["verificacao"])
        saida += _grupo("Por formato da casa", ls, lambda l: l.get("formato_casa") or "sem formato da casa") + _grupo("Por molde", ls, lambda l: l.get("molde") or "antigo")
        com3 = sorted((l for l in linhas if l["conta"] == conta and l.get("retencao_3s")), key=lambda l: -_num(l["retencao_3s"]))
        if com3:
            saida += ["### Quem ainda estava assistindo aos 3 segundos", "", "A meta do INTRO_3D.md é 70%. Abaixo dela, o problema é a abertura.", "", "| Vídeo | Aos 3 s | Tempo médio | Visualizações |", "|---|---|---|---|"]
            saida += [f"| [{l['id']}]({l['link']}) | {_num(l['retencao_3s']):.0f}% | {l['tempo_medio_s'] or '?'} s | {l['visualizacoes'] or '?'} |" for l in com3] + [""]
        media = statistics.mean(_num(l["visualizacoes"]) for l in ls)
        fora = sorted((l for l in ls if media and _num(l["visualizacoes"]) >= 3 * media), key=lambda l: -_num(l["visualizacoes"]))
        saida += [f"### Fora da curva: 3 vezes a média da conta ({media:.0f}) ou mais", "", "É daqui que sai a próxima pauta (MILHOES.md): repetir a promessa, nunca a peça.", ""]
        saida += [f"- [{l['id']}]({l['link']}): {l['visualizacoes']} visualizações, {_num(l['visualizacoes']) / media:.1f} vezes a média" for l in fora] or ["Nenhum nesta leitura."]
        saida += ["", "### Os dez mais vistos", "", "| Vídeo | Formato | Âncora | Visualizações | Tempo médio | Viu até o fim |", "|---|---|---|---|---|---|"]
        saida += [f"| [{l['id']}]({l['link']}) | {l['formato']} | {l['ancora']} | {l['visualizacoes']} | {l['tempo_medio_s']} s | {l['completo_pct']}% |" for l in sorted(ls, key=lambda l: -_num(l["visualizacoes"]))[:10]]
        saida.append("")
    return "\n".join(saida)
