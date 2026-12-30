"""Travas das correções da auditoria de 28/12/2026 (AUDITORIA_CORRECOES.md) e das ordens de voz, pedido final e inglês."""
import pytest

from conftest import pauta_boa
from src import gates, registro, voz
from src.core.erros import ErroModulo

NOVA = "2026-12-29-prova-nova"
FIM = [{"inicio": 0, "narracao": "Ele apostou tudo na frente do chat.", "cartela": "A *APOSTA*"}, {"inicio": 2, "fim": 6},
       {"inicio": 6, "narracao": "Repare na cara dele antes da resposta."}, {"inicio": 7, "fim": 10}]
tem = lambda erros, parte: any(parte in e for e in erros)


def nova(gravar, fim="Para mim ele já sabia de tudo. Você pagaria essa aposta?", **muda):
    return gravar(id=NOVA, trechos=[*FIM, {"inicio": 10, "narracao": fim, "cartela": "ELE JÁ SABIA"}], **muda)


def test_pauta_antiga_fica_fora_das_travas_novas(proj, gravar):
    p = gravar()
    assert not p["nova"] and gates.cta(proj.cfg, p) == [] and gates.fato(p) == []


def test_pauta_regravada_passa_pelas_travas_novas(proj, gravar):
    p = gravar(regravada="2026-12-29", trechos=[*FIM, {"inicio": 10, "narracao": "Para mim ele já sabia de tudo.", "cartela": "ELE JÁ SABIA"}])
    assert p["nova"] and tem(gates.cta(proj.cfg, p), "precisa ser falado")


def test_pedido_final_falado_e_unico(proj, gravar):
    assert gates.cta(proj.cfg, nova(gravar)) == []
    assert tem(gates.cta(proj.cfg, nova(gravar, fim="Para mim ele já sabia de tudo.")), "precisa ser falado")
    segue = "Segue: amanhã sai a segunda aposta."
    assert gates.cta(proj.cfg, nova(gravar, fim=f"Ele já sabia. {segue}", cta=segue, pergunta="")) == []
    assert gates.tipo_cta(nova(gravar, fim=f"Ele já sabia. {segue}", cta=segue, pergunta="")) == "seguir"
    assert tem(gates.cta(proj.cfg, nova(gravar, fim=f"Ele já sabia. {segue}", cta=segue)), "um pedido por vídeo")
    vazio = "Segue para mais conteúdo todo dia."
    assert tem(gates.cta(proj.cfg, nova(gravar, fim=f"Ele já sabia. {vazio}", cta=vazio, pergunta="")), "genérico")
    insc = "Se inscreve que amanhã tem mais."
    assert tem(gates.cta(proj.cfg, nova(gravar, fim=f"Ele já sabia. {insc}", cta=insc, pergunta="")), "segue")
    assert tem(gates.cta(proj.cfg, nova(gravar, fim="Compartilha com quem deve aposta. Você pagaria essa aposta?")), "mais de um pedido")


def test_pedido_nunca_na_abertura(proj, gravar):
    p = gravar(id=NOVA, trechos=[{"inicio": 0, "narracao": "Você pagaria essa aposta?", "cartela": "A *APOSTA*"}, *FIM[1:], {"inicio": 10, "narracao": "Ele já sabia de tudo."}])
    assert tem(gates.cta(proj.cfg, p), "nunca vem na abertura")


def test_numero_pede_fonte(gravar):
    assert tem(gates.fato(nova(gravar, descricao="Ele perdeu 25 mil na frente do chat.")), "fato_fonte")
    assert gates.fato(nova(gravar, descricao="Ele perdeu 25 mil na frente do chat.", fato_fonte="https://example.com/fato")) == []
    assert gates.fato(nova(gravar)) == []


def test_ingles_e_peca_propria(proj, gravar):
    assert gates.idioma(proj.cfg, nova(gravar)) == []
    erros = gates.idioma(proj.cfg, nova(gravar, idioma="en"))
    assert tem(erros, "viaja") and tem(erros, "adaptada_de") and tem(erros, "texto em português") and tem(erros, "legenda traduzida")
    en = dict(idioma="en", viaja="A global game everyone knows", adaptada_de="inédita", sem_fala=True, resumo="He loses the bet and laughs", tese="He knew it all along",
              gancho="HE LOST *THE BET*", pergunta="Would you pay this bet?", capa={"em": 3, "texto": "NOW WHAT?"}, descricao="He did not see it coming.", hashtags=["test", "live", "bet"],
              trechos=[{"inicio": 0, "narracao": "He bet it all in front of chat.", "cartela": "THE *BET*"}, {"inicio": 2, "fim": 6}, {"inicio": 6, "narracao": "Watch his face. Would you pay this bet?"}])
    assert gates.idioma(proj.cfg, gravar(id=NOVA, **en)) == []
    assert tem(gates.idioma(proj.cfg, gravar(id=NOVA, **{**en, "idioma": "fr"})), "sem voz licenciada")


def test_voz_por_idioma():
    cfg = {"motor": "piper", "piper_modelo": "vozes/pt.onnx", "pausa_s": .3, "idiomas": {"en": {"piper_modelo": "vozes/en.onnx"}}}
    assert voz.do_idioma(cfg, "pt-BR") is cfg and voz.do_idioma(cfg, "en")["piper_modelo"] == "vozes/en.onnx"
    assert voz.dizer(cfg, "custa 25 reais") == "custa vinte e cinco reais" and voz.dizer(voz.do_idioma(cfg, "en"), "costs 25 dollars") == "costs 25 dollars"
    with pytest.raises(ErroModulo, match="não há voz"):
        voz.do_idioma(cfg, "es")
    with pytest.raises(ErroModulo, match="falta o arquivo da voz"):
        voz._falar({"motor": "piper", "piper_modelo": "vozes/nao-existe.onnx"}, [("x.wav", "oi")])


def test_mesma_peca_em_duas_contas(proj, gravar):
    p = gravar()
    outra = {"id": "2026-12-27-outro-assunto", "conta": "@eduu343", "gancho": "ELE PERDEU A APOSTA", "capa": "E AGORA?", "roteiro": [t["narracao"] for t in p["trechos"] if t["narracao"]]}
    erros = gates.outra_conta(proj.cfg, p, [outra])
    assert tem(erros, "gancho igual") and tem(erros, "capa igual") and tem(erros, "roteiro parecido")
    assert tem(gates.outra_conta(proj.cfg, p, [{"id": "2026-12-27-prova-teste", "conta": "@eduu343"}]), "mesmo assunto")
    assert gates.outra_conta(proj.cfg, p, [{**outra, "conta": p["conta"]}]) == []
    assert gates.outra_conta(proj.cfg, p, [{"id": "2026-12-27-x-y-z", "conta": "@eduu343", "gancho": "OUTRA COISA", "capa": "NADA A VER", "roteiro": ["Um roteiro totalmente diferente deste aqui."]}]) == []


def test_molde_nao_volta_na_janela(proj, gravar):
    p = nova(gravar)
    ficha = lambda n, conta="@cortesecreto.br", gancho="OUTRO GANCHO": {"id": f"2026-12-2{n}-x-{n}", "conta": conta, "assinatura": gates.assinatura(p), "gancho": gancho, "roteiro": ["nada a ver com isto"]}
    assert tem(gates.repetido(proj.cfg, p, [ficha(0, gancho="X"), {**ficha(1), "assinatura": "outra"}, ficha(2)]), "molde repetido")
    assert not tem(gates.repetido(proj.cfg, p, [{**ficha(1), "assinatura": "outra"}, ficha(2), ficha(3, conta="@eduu343")]), "molde repetido")
    assert tem(gates.repetido(proj.cfg, p, [{**ficha(1, gancho="ELE PERDEU O JOGO"), "assinatura": "outra"}]), "gancho começa igual")


def test_foto_e_video_contados_em_separado(proj, gravar):
    foto = {"foto": "fontes/f.jpg", "autor": "A", "licenca": "CC0", "url": "https://example.com/f"}
    p = gravar(id=NOVA, trechos=[{"inicio": 0, "narracao": "Abre.", "cartela": "A", "imagens": [foto, {"em": 3}]}, {"inicio": 2, "fim": 6}, {"inicio": 6, "narracao": "Fecha.", "imagens": [foto, foto]}])
    ps = [{"trecho": 0, "t0": 0, "t1": 4, "voz": True}, {"trecho": 1, "t0": 4, "t1": 8, "voz": False}, {"trecho": 2, "t0": 8, "t1": 18, "voz": True}]
    assert gates.tela(p, ps) == {"original_s": 4.0, "cena_s": 2.0, "foto_s": 12.0, "desenho_s": 0.0}
    erros = gates.realidade(proj.cfg, p, ps)
    assert tem(erros, "foto em 67%") and tem(erros, "abre com foto")
    p["trechos"][0]["imagens"] = [{"em": 3}]
    p["trechos"][2]["imagens"] = [{"em": 4}, foto]
    assert gates.realidade(proj.cfg, p, ps) == []


def test_voz_que_troca_palavra_reprova():
    assert gates.pronuncia([("Dez parcelas de 45 reais no cartão.", "dez parcelas de quarenta e cinco reais no cartão")], .7) == []
    assert gates.pronuncia([("Repare bem na ordem.", "Reparem bem na ordem.")], .7) == []  # diferença de quem transcreve não reprova
    assert tem(gates.pronuncia([("Teve fã que desconfiou do preço.", "tem fá que disco fio do prédio")], .7), "não disse o que está escrito")
    assert tem(gates.pronuncia([("Ele ficou, e ficar já era a resposta.", "")], .7), "não disse o que está escrito")  # frase engolida
    assert gates.pronuncia([("Olha só.", "")], .7) == []  # molde antigo: frase muito curta não decide nada
    assert tem(gates.pronuncia([("Verdade.", "")], .7, curtas=True), "não disse") and gates.pronuncia([("Verdade.", "verdade")], .7, curtas=True) == []


def test_registro_liga_video_e_pauta(tmp_path):
    (tmp_path / "A.md").write_text("| 1 | momento | minha-pauta | https://www.tiktok.com/@cortesecreto.br/video/7700000000000000001 |\n", encoding="utf-8")
    (tmp_path / "registro").mkdir()
    (tmp_path / "registro" / "metricas_2026-12-28.csv").write_text("video;publicado;visualizacoes;curtidas;comentarios;compartilhamentos;salvos;tempo_total;tempo_medio;completo;seguidores;parou_em\n"
                                                               "7700000000000000001;28/12/2026;200;3;0;0;0;0h;6.5s;2%;1;0:02\n", encoding="utf-8")
    ap = tmp_path / "saida" / "aprovados"
    ap.mkdir(parents=True)
    (ap / "x.json").write_text('{"id": "2026-12-28-minha-pauta", "conta": "@cortesecreto.br", "formato": "momento", "criador": "Teste", "monetizacao": "recompensas", "duracao_s": 66.0}', encoding="utf-8")
    (l,) = registro.montar(tmp_path)
    assert (l["id"], l["formato"], l["visualizacoes"], l["tempo_medio_s"], l["verificacao"]) == ("2026-12-28-minha-pauta", "momento", "200", 6.5, registro.PADRAO)
    assert "| momento | 1 | 0 | 200 |" in (tmp_path / "METRICAS.md").read_text(encoding="utf-8") and "0.50" in (tmp_path / "METRICAS.md").read_text(encoding="utf-8")


def test_legenda_pequena_em_ingles_em_todo_video(proj, gravar):
    """Ordem do Matheus em 29/12/2026: todo vídeo leva legenda pequena em inglês (campo en em cada trecho)."""
    from src import editor
    assert gates.legenda_en(proj.cfg, gravar()) == []  # pauta antiga fica de fora
    p = nova(gravar)
    assert p["en_exigida"] and len(gates.legenda_en(proj.cfg, p)) == len(p["trechos"])
    com = lambda texto: gravar(id=NOVA, trechos=[{**t, "en": texto} for t in [*FIM, {"inicio": 10, "narracao": "Para mim ele já sabia de tudo. Você pagaria essa aposta?"}]])
    assert gates.legenda_en(proj.cfg, com("He bet everything in front of the chat.")) == []
    assert tem(gates.legenda_en(proj.cfg, com("Ele não sabia de nada.")), "em português")
    partes = editor.fatias("He bet everything live. Look at his face right before the answer comes in, it says it all.", 46)
    assert all(len(x) <= 46 for x in partes) and " ".join(partes).startswith("He bet everything live. Look")


EMB = {"promessa": "Ele sabia?", "demanda": "2,3 milhões de visualizações, 8 vezes a média do canal: https://example.com/v", "formato_casa": "verdade ou exagero"}
ABRE = [{"inicio": 2, "fim": 6}, *FIM[:1], {"inicio": 7, "fim": 10}, *FIM[2:3], {"inicio": 10, "narracao": "Para mim ele já sabia de tudo. Você pagaria essa aposta?", "cartela": "ELE JÁ SABIA"}]


def test_molde_novo_abre_na_fala_real(proj, gravar):
    p = gravar(id=NOVA, molde_novo=True, embalagem=EMB, trechos=ABRE)
    assert not tem(gates.conducao(proj.cfg, p), "abrir") and gates.embalagem(proj.cfg, p) == []
    assert tem(gates.conducao(proj.cfg, nova(gravar, molde_novo=True)), "abrir na fala original")
    ps = lambda *d: [{"trecho": n, "voz": v, "t0": a, "t1": b} for n, (v, a, b) in enumerate(d)]
    assert gates.abertura(proj.cfg, p, ps((False, 0, 5), (True, 5, 30), (False, 30, 50), (True, 50, 62))) == []
    erros = gates.abertura(proj.cfg, p, ps((False, 0, 1), (True, 1, 60), (False, 60, 62)))
    assert tem(erros, "abre por") and tem(erros, "fala original em")


def test_embalagem_e_enquadre_no_molde_novo(proj, gravar):
    p = gravar(id=NOVA, molde_novo=True, trechos=ABRE)
    assert len(gates.embalagem(proj.cfg, p)) == 3
    assert gates.embalagem(proj.cfg, nova(gravar)) == []  # pauta anterior ao molde segue como estava
    p["trechos"][1]["imagens"] = [{"em": 3.0, "zoom": 1.7}]
    p["quadro"]["cheio"] = [0, 0, 1, .5]
    assert len(gates.enquadre(proj.cfg, p)) == 2


def test_pausa_varia_no_molde_novo():
    assert "pausas_s" in voz.FORA_DA_CHAVE


def test_animacao_explica_e_e_conferida(proj, gravar):
    from src import animacao
    assert tem(gates.animacoes(proj.cfg, gravar(id=NOVA, molde_novo=True, trechos=ABRE)), "falta uma animação")
    com = [*ABRE[:1], {**ABRE[1], "animacao": {"tipo": "versus", "esquerda": "A|1", "direita": "B|2", "na": ABRE[1]["narracao"].split()[:2]}}, *ABRE[2:]]
    assert gates.animacoes(proj.cfg, gravar(id=NOVA, molde_novo=True, trechos=com)) == []
    assert gates.animacoes(proj.cfg, nova(gravar)) == []
    assert animacao.faltas({"tipo": "pizza"}) and animacao.faltas({"tipo": "contador", "de": 0}) == ["animação contador: falta ate"]
    assert animacao.faltas({"tipo": "contador", "de": 0, "ate": 10}) == []


def test_animacao_entra_na_palavra_dita(proj, gravar):
    from src import animacao
    a = {"tipo": "versus", "esquerda": "A|1", "direita": "B|2", "vence": "direita", "na": ["idioma", "cena", "inteira"]}
    falas = [{"p": w, "ini": k * .5} for k, w in enumerate("O idioma ficou de fora. A cena entrou inteira.".split())]
    assert animacao.tempos(a, falas) == [.5, 3.0, 4.0]
    assert animacao.tempos({**a, "na": ["cena", "idioma"]}, falas) == []  # fora de ordem
    sem = [*ABRE[:1], {**ABRE[1], "animacao": {k: v for k, v in a.items() if k != "na"}}, *ABRE[2:]]
    assert tem(gates.animacoes(proj.cfg, gravar(id=NOVA, molde_novo=True, trechos=sem)), "animacao.na")


def test_roteiro_curto_que_volta_ao_comeco(proj, gravar):
    p = gravar(id=NOVA, molde_novo=True, trechos=ABRE)
    p["gancho"] = "ELE APOSTOU TUDO"
    assert gates.roteiro(proj.cfg, p) == []  # aposta, no fim, retoma o gancho
    p["gancho"] = "NINGUÉM ESPERAVA ISSO"
    p["trechos"][1]["narracao"] = "palavra " * 19 + "fim."
    erros = gates.roteiro(proj.cfg, p)
    assert tem(erros, "não retoma o começo") and tem(erros, "frase de 20 palavras")
    assert gates.roteiro(proj.cfg, nova(gravar)) == []


def test_tela_parada_reprova(proj, tmp_path):
    from src.core import ff
    parado, vivo = tmp_path / "p.mp4", tmp_path / "v.mp4"
    ff.ffmpeg(["-f", "lavfi", "-i", "color=c=gray:s=270x480:d=2", "-pix_fmt", "yuv420p", parado], cwd=tmp_path)
    ff.ffmpeg(["-f", "lavfi", "-i", "testsrc=s=270x480:r=30:d=2", "-pix_fmt", "yuv420p", "-vf", "rotate=t", vivo], cwd=tmp_path)
    assert tem(gates.movimento(proj.cfg, {"molde_novo": True}, ff.parados(parado, 1)), "tela parada") and ff.parados(vivo, 1) == []


def test_foto_solta_reprova_e_cena_por_frase(proj, gravar):
    """Correção do Matheus, 29/12/2026: console de fundo enquanto a voz fala de outra coisa."""
    foto = {"foto": "fontes/f.jpg", "autor": "A", "licenca": "CC0", "url": "https://example.com/f"}
    narra = lambda **k: gravar(id=NOVA, molde_novo=True, trechos=[ABRE[0], {"inicio": 7, "narracao": "Ele chorou no fim. Parece exagero.", "cartela": "A", **k}, *ABRE[2:3]])
    ver = lambda **k: gates.cena_por_frase(proj.cfg, narra(**k))
    assert tem(ver(imagens=[foto]), "está solta")
    assert tem(ver(imagens=[{**foto, "na": "chorou", "mostra": "um console de videogame"}]), "não mostra o que a frase diz")
    assert ver(imagens=[{**foto, "na": "chorou", "mostra": "homem que chorou na plateia"}]) == []
    chora, mede = {"cena": "assistir", "quando": ["chorou"]}, {"cena": "medidor", "quando": ["exagero"]}
    assert ver(cenas=[chora, mede]) == []
    assert tem(ver(cenas=[chora]), "frase sem nada na tela")
    assert tem(ver(cenas=[mede, chora]), "nesta ordem") and tem(ver(cenas=[{"cena": "pizza"}]), "não existe")


def test_palavra_no_tempo_ouvido():
    from src.core import legenda
    ws = legenda.casar("Ele chorou no fim.", 0, 4, [{"p": "chorou", "ini": 1.5, "fim": 2.0}, {"p": "fim", "ini": 3, "fim": 3.4}])
    assert [w["p"] for w in ws] == ["Ele", "chorou", "no", "fim."] and (ws[1]["ini"], ws[3]["ini"]) == (1.5, 3)
    assert ws[0]["fim"] <= 1.5 and 2.0 <= ws[2]["ini"] < 3


def test_toda_cena_se_desenha():
    from src import cenas
    for nome, f in cenas.CENAS.items():
        ev = [.4 + .4 * k for k in range(cenas.MARCAS[nome][1])]
        a, b = (cenas.quadro(nome, t, ev, {}, 4, "4DE3FF").itens for t in (1.0, 1.5))
        assert len(a) > 20 and a != b, nome  # desenha e se move


def test_tudo_no_meio_da_tela(proj):
    """Ordem do Matheus, 29/12/2026: frase, escrita e imagem sempre centralizadas."""
    linha = lambda x, an=5, estilo="Legenda": f"Dialogue: 2,0:00:00.00,0:00:01.00,{estilo},,0,0,0,,{{\\an{an}\\pos({x},1420)}}{{\\c&HFF&}}OI, TUDO"
    assert gates.centralizado(proj.cfg, linha(540)) == []
    assert tem(gates.centralizado(proj.cfg, linha(470)), "fora do meio") and tem(gates.centralizado(proj.cfg, linha(540, 4, "Credito")), "Credito")
    assert tem(gates.centralizado({**proj.cfg, "zona": {"x0": 60, "x1": 880}}, ""), "margens")


def test_personagem_no_meio_em_toda_cena(monkeypatch):
    from src import cenas
    onde, de_verdade = [], cenas.segredo
    monkeypatch.setattr(cenas, "segredo", lambda q, t, x, *a, **k: (onde.append(x), de_verdade(q, t, x, *a, **k)))
    for nome in cenas.CENAS:
        cenas.quadro(nome, 1.0, [.2 + .1 * k for k in range(cenas.MARCAS[nome][1])], {}, 3, "4DE3FF")
    assert onde == [540] * len(cenas.CENAS)


def test_ingles_na_hora_da_fala():
    from src import editor
    w = lambda p, a: {"p": p, "ini": a, "fim": a + .4, "nossa": False}
    falas = [w("Eu", 0), w("chorei.", 1), w("Foi", 4), w("lindo.", 5)]
    assert editor.em_ingles("I cried. It was beautiful.", 0, 6, falas) == [(0, pytest.approx(1.55), "I cried."), (4, pytest.approx(5.55), "It was beautiful.")]
    p = {"molde_novo": True, "trechos": [{"en": "I cried a lot, it was beautiful."}]}
    ps = [{"trecho": 0, "t0": 0, "t1": 6}]
    assert tem(gates.ingles_junto(p, ps, falas), "2 frases e o inglês tem 1")
    assert gates.ingles_junto({**p, "trechos": [{"en": "I cried. It was beautiful."}]}, ps, falas) == []
    assert gates.ingles_junto({**p, "trechos": [{"en": "I cried. It was beautiful."}]}, ps, [*falas, w("Depois.", 5.9999999)]) == []  # a primeira palavra do trecho seguinte, na emenda


def test_video_nao_fala_de_ingles(gravar):
    p = {**gravar(), "molde_novo": True}
    fala = lambda t: [{"p": w} for w in t.split()]
    assert gates.assunto_ingles(p, fala("eu não entendi 100% da história")) == []
    assert tem(gates.assunto_ingles(p, fala("eu não falava inglês direito")), "fala original")
    t = p["trechos"][0]
    assert tem(gates.assunto_ingles({**p, "trechos": [{**t, "narracao": "Pense no que sobra sem o idioma."}]}), "trecho 1")
    assert tem(gates.assunto_ingles({**p, "trechos": [{**t, "cenas": [{"cena": "prova", "titulo": "INGLÊS"}]}]}), "trecho 1, cena")
    assert gates.assunto_ingles(p, fala("ele joga no Campeonato Inglês")) == []


def test_demanda_pede_numero(proj, gravar):
    ver = lambda d: gates.embalagem(proj.cfg, gravar(id=NOVA, molde_novo=True, trechos=ABRE, embalagem={**EMB, "demanda": d}))
    assert tem(ver("está em toda lista: https://example.com/v"), "pede o número")
    assert ver("tema de lista editorial; não prova demanda, vale pela fala: https://example.com/v") == []


def test_fala_original_muda_de_plano(proj):
    """Furo da auditoria de 29/12/2026: 16 s do convidado no mesmo enquadramento passavam, porque a trava só media tela congelada."""
    from src import editor
    m = proj.cfg["molde_novo"]
    falas = [{"p": "x", "ini": k * .5, "fim": k * .5 + .4, "nossa": False} for k in range(32)]
    ps = [{"t0": 0, "t1": 16, "voz": False}, {"t0": 16, "t1": 20, "voz": True}]
    for ws in (falas, []):
        q = editor.planos(m, ps, ws)
        assert q[0][0] == 0 and q[-1][1] == 16 and all(z - a <= m["plano_max_s"] + .01 for a, z, _ in q)
        assert all(x[2] != y[2] and x[1] == y[0] for x, y in zip(q, q[1:]))
    assert 1920 / 1080 * (m["plano_perto"] + .04) <= m["ampliacao_max"]


def test_cena_repetida_e_molde_de_cenas(proj, gravar):
    c = lambda n, w: {"cena": n, "quando": [w]}
    p = gravar(id=NOVA, molde_novo=True, trechos=[ABRE[0], {"inicio": 7, "narracao": "Ele chorou, chorou e chorou.", "cartela": "A", "cenas": [c("assistir", "chorou")] * 3}, *ABRE[2:3]])
    assert tem(gates.cena_por_frase(proj.cfg, p), "aparece 3 vezes")
    ficha = {"id": "outro", "assinatura": "x", "roteiro": [], "cenas": gates.sequencia(p)}
    assert tem(gates.repetido(proj.cfg, p, [ficha]), "mesmas cenas") and not tem(gates.repetido(proj.cfg, p, [{**ficha, "cenas": ["porta", "medidor"]}]), "mesmas cenas")


def test_metrica_antes_de_aprovar(tmp_path):
    reg = tmp_path / "registro"
    reg.mkdir()
    linhas = "video;conta;id;medido_em\n1;@a;um;2026-12-29\n2;@a;dois;\n3;@b;tres;\n"
    (reg / "videos.csv").write_text(linhas, encoding="utf-8")
    assert tem(gates.leitura(tmp_path, "@a"), "dois") and gates.leitura(tmp_path, "@c") == []
    (reg / "videos.csv").write_text(linhas.replace("dois;", "dois;2026-12-30"), encoding="utf-8")
    assert gates.leitura(tmp_path, "@a") == []


def test_fala_ja_publicada_tem_limite(proj, gravar):
    """Segunda leitura, 29/12/2026: dois terços da fala da prova já tinham saído em outro vídeo e nenhuma trava via."""
    p = gravar(id=NOVA, molde_novo=True, trechos=ABRE)
    a, z = p["trechos"][0]["ini"], p["trechos"][0]["fim"]
    arq = p["fontes"][0]["arquivo"]
    ver = lambda ini, fim, total=20: gates.fonte_repetida(proj.cfg, p, [{"t1": total}], [{"id": "velho", "arquivo": arq, "trechos": [(ini, fim), (ini, fim)]}])
    assert tem(ver(a, z, (z - a) * 2), "já publicada em velho: 50%") and ver(z, z + 9) == [] and ver(a, z, (z - a) * 5) == []


def test_brechas_da_segunda_leitura(proj, gravar):
    c = lambda n, *w, **k: {"cena": n, "quando": list(w), **k}
    fala = lambda **k: gravar(id=NOVA, molde_novo=True, trechos=[ABRE[0], {"inicio": 7, "narracao": "Ele parou. Ele chorou.", **k}, *ABRE[2:3]])
    ver = lambda p: gates.cena_por_frase(proj.cfg, p)
    assert tem(ver(fala()), "corre sem cena nem imagem")
    assert tem(ver(fala(cenas=[c("assistir", "chorou")])), "Ele parou")  # a primeira frase também precisa do seu desenho
    p = fala(cenas=[c("caixa3d", "parou", linhas=["R$ 9 BI"]), c("assistir", "chorou")])
    assert tem(gates.fato(p), "cena") and ver(p) == []
    p["conta"] = "@eduu343"
    assert tem(ver(p), "não tem personagem próprio")
    assert tem(gates.gestos(proj.cfg, p, [("porta", 0, 9, [1, 2], {})]), "7.0 s sem nada novo") and gates.gestos(proj.cfg, p, [("porta", 0, 6, [3], {})]) == []
    p["zooms"] = [{"em": 1, "dura": 1, "escala": 1.3}]
    assert tem(gates.enquadre(proj.cfg, p), "contando os zooms")


def test_pauta_solta_nao_escapa_pela_data(proj, gravar):
    velha = "2026-12-20-pauta-solta"
    assert not gravar(id=velha)["molde_novo"]
    (proj.raiz / "registro").mkdir(exist_ok=True)
    (proj.raiz / "registro" / "videos.csv").write_text("video;id\n1;outra\n", encoding="utf-8")
    p = gravar(id=velha)
    assert p["molde_novo"] and p["nova"] and p["en_exigida"]
    (proj.raiz / "registro" / "videos.csv").write_text(f"video;id\n1;{velha}\n", encoding="utf-8")
    assert not gravar(id=velha)["molde_novo"]
