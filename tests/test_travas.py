"""As travas reprovam o que o CLAUDE.md, o EDICAO.md e o MONETIZACAO.md proíbem."""
from datetime import date

import pytest

from conftest import CRIADOR
from src import gates
from src.core.erros import ErroModulo
from src.pipeline import descricao

CAMP = {"inscrito": True, "de": date(2026, 12, 17), "ate": date(2027, 1, 16), "marcacoes": ["#cutpro"]}
HOJE = date(2026, 12, 26)
tem = lambda erros, texto: any(texto in e for e in erros)


def test_pauta_boa_passa(proj, gravar):
    p = gravar()
    assert gates.politica("teste", CRIADOR) + gates.pagamento(proj.cfg, p, CRIADOR) + gates.origem(proj.cfg, p, CRIADOR) == []
    assert gates.conducao(proj.cfg, p) + gates.linguagem(p) + gates.edicao(proj.cfg, p) == []


@pytest.mark.parametrize("muda,motivo", [({"politica": "nao_verificada"}, "não foi confirmada"), ({"politica": "proibida"}, "proíbe"),
                                         ({"politica_fonte": ""}, "sem link"), ({"arroba": ""}, "crédito"), ({"politica": "com_condicoes"}, "condições")])
def test_politica(muda, motivo):
    assert tem(gates.politica("teste", {**CRIADOR, **muda}), motivo)


def test_criador_desconhecido():
    assert tem(gates.politica("x", None), "criadores.yaml")


def test_campeonato(proj, gravar):
    p = gravar(monetizacao="campeonato")
    assert gates.pagamento(proj.cfg, p, {**CRIADOR, "campeonato": CAMP}, HOJE) == []
    assert tem(gates.pagamento(proj.cfg, p, {**CRIADOR, "campeonato": {**CAMP, "inscrito": False}}, HOJE), "inscrição")
    assert tem(gates.pagamento(proj.cfg, p, {**CRIADOR, "campeonato": CAMP}, date(2027, 1, 17)), "não está aberto")
    assert tem(gates.pagamento(proj.cfg, p, CRIADOR, HOJE), "não tem campeonato")
    assert tem(gates.pagamento(proj.cfg, gravar(), {**CRIADOR, "campeonato": CAMP}, HOJE), "promoção paga")


def test_regras_do_criador(gravar):
    c = {**CRIADOR, "regras": {"espera_h": 48, "link_episodio": True, "links": ["https://exemplo.com/cortes"]}}
    f = gravar()["fontes"][0]
    espera = lambda dia: gates.regras(gravar(fontes=[{**f, "publicado_em": dia}]), c, HOJE)
    assert espera("2026-12-23") == [] and tem(espera("2026-12-24"), "48 h") and tem(espera("ontem"), "publicado_em")
    assert tem(gates.regras(gravar(), c, HOJE), "publicado_em") and gates.regras(gravar(), CRIADOR, HOJE) == []
    c["regras"] |= {"aviso": "canal não oficial", "perfil": {"link": "youtube.com/@x", "feito": False}}
    ok = gravar(fontes=[{**f, "publicado_em": "2026-12-20"}])
    assert gates.regras(ok, c, HOJE) == [] and tem(gates.regras(ok, c, HOJE, publicar=True), "no perfil")
    assert "@teste • Kick • canal não oficial" in descricao(gravar(), c)
    texto = descricao(gravar(), c)
    assert f["url"] in texto and "https://exemplo.com/cortes" in texto and f["url"] not in descricao(gravar(), CRIADOR)


@pytest.mark.parametrize("url", ["https://www.tiktok.com/@cortes/video/1", "https://instagram.com/reel/1", ""])
def test_origem_barrada(proj, gravar, url):
    f = {"arquivo": "fontes/live.mp4", "url": url, "canal": "https://kick.com/teste", "plataforma": "Kick"}
    assert gates.origem(proj.cfg, gravar(fontes=[f]), CRIADOR)
    assert tem(gates.origem(proj.cfg, gravar(fontes=[{**f, "url": "https://kick.com/v/1", "canal": "https://kick.com/outro"}]), CRIADOR), "oficiais")


def test_corte_cru_reprova(proj, gravar):
    e = gates.conducao(proj.cfg, gravar(trechos=[{"inicio": 0, "fim": 30}], tese="", pergunta=""))
    assert all(tem(e, x) for x in ("corte cru", "abrir e fechar", "tese", "pergunta"))


def test_podcast_sem_voz_de_ia(proj, gravar):
    proj.criadores["teste"]["tipo"] = "podcast"
    assert tem(gates.conducao(proj.cfg, gravar()), "voz de IA")
    p = gravar()
    for t in p["trechos"]:
        t["cartela"] = "A APOSTA" if t["narracao"] else ""
    assert p["conducao"] == "tela" and gates.conducao(proj.cfg, p) == [] and not tem(gates.pagamento(proj.cfg, p, CRIADOR, HOJE), "não original")
    fala = lambda n, c: {"inicio": n, "fim": n + 2, "comentario": c}
    boa = gravar(trechos=[fala(0, "Ele esperou."), fala(2, "O contexto."), fala(4, "A leitura."), fala(6, "O desfecho.")])
    assert gates.conducao(proj.cfg, boa) == [] and boa["quadro"]["layout"] == "cheia" and gates.assinatura(boa) == "momento:TTTT"
    assert gravar(quadro={}, trechos=[fala(0, "Um.")])["quadro"]["layout"] == "painel"
    assert tem(gates.pagamento(proj.cfg, boa, CRIADOR, HOJE), "não original")
    assert tem(gates.conducao(proj.cfg, gravar(trechos=[fala(0, ""), fala(2, "Um."), fala(4, "x " * 19)])), "corte cru")
    ps = [{"trecho": n // 2, "voz": 0, "t0": n * 10, "t1": n * 10 + 10} for n in range(8)]
    assert gates.proporcao(proj.cfg, ps, ["a", "b", "c", "d"]) == []
    assert tem(gates.proporcao(proj.cfg, ps, ["a", "a", "c", "d"]), "comentário novo") and tem(gates.proporcao(proj.cfg, ps, ["a", "", "", "d"]), "mínimo")


def test_narracao_pede_imagem_real(proj, gravar):
    proj.criadores["teste"]["tipo"] = "podcast"
    com = lambda *i: gates.imagem_real(gravar(trechos=[{"inicio": 0, "narracao": "Ele esperou.", "cartela": "OI", "imagens": list(i)}]))
    foto = {"foto": "fontes/foto.jpg", "url": "https://commons.wikimedia.org/wiki/File:X.jpg", "autor": "Fulana", "licenca": "CC BY 2.0"}
    (proj.raiz / "fontes/foto.jpg").write_bytes(b"x")
    assert tem(com(), "sem imagem real") and com(foto) == [] and com({"em": 3}) == []
    assert tem(com({}), "precisa de foto") and tem(com({**foto, "foto": "fontes/nada.jpg"}), "não achei")
    assert tem(com({**foto, "autor": ""}), "url, autor") and tem(com({**foto, "licenca": "CC BY-SA 4.0"}), "não libera") and tem(com({**foto, "licenca": "CC BY-NC 2.0"}), "não libera")
    p = gravar(trechos=[{"inicio": 0, "narracao": "Ele esperou.", "cartela": "OI", "imagens": [foto]}])
    ps = lambda s: [{"trecho": 0, "voz": True, "t0": 0, "t1": s}]
    assert gates.ritmo_imagem(proj.cfg, p, ps(4)) == [] and tem(gates.ritmo_imagem(proj.cfg, p, ps(6)), "mais imagens")



def test_material_oficial_de_jogo(proj, gravar):
    """GTA VI: imagem da empresa só em vídeo que não rende dinheiro, com voz nossa e no máximo metade do tempo."""
    proj.criadores["teste"]["tipo"] = "oficial"
    (proj.raiz / "fontes/foto.jpg").write_bytes(b"x")
    livre = {"foto": "fontes/foto.jpg", "url": "https://commons.wikimedia.org/wiki/File:X.jpg", "autor": "Fulana", "licenca": "CC BY 2.0"}
    deles = {**livre, "url": "https://www.rockstargames.com/VI/media", "autor": "Rockstar Games", "licenca": "material oficial"}
    nossa = lambda *i: {"inicio": 0, "narracao": "Ele esperou.", "cartela": "OI", "imagens": list(i)}
    p = gravar(trechos=[nossa(livre, deles), nossa(livre, {"em": 1}), nossa(livre, livre)], monetizacao="nenhuma")
    ps = [{"trecho": n, "voz": True, "t0": n * 8, "t1": n * 8 + 8} for n in range(3)]
    assert gates.conducao(proj.cfg, p) == [] and gates.imagem_real(p) == [] and gates.oficial(proj.cfg, p, ps) == []
    assert gates.pagamento(proj.cfg, p, proj.criadores["teste"]) == []
    assert tem(gates.pagamento(proj.cfg, {**p, "monetizacao": "recompensas"}, proj.criadores["teste"]), "não rende dinheiro")
    assert tem(gates.oficial(proj.cfg, gravar(trechos=[nossa(deles, livre), nossa(deles), nossa(livre, {"em": 1})], monetizacao="nenhuma"), ps), "imagem oficial em 67%")
    proj.criadores["teste"]["tipo"] = "podcast"  # fora do tipo oficial, nada disso vale
    p = gravar(trechos=[nossa(deles)], monetizacao="nenhuma")
    assert tem(gates.imagem_real(p), "não libera") and tem(gates.pagamento(proj.cfg, p, proj.criadores["teste"]), "só para material oficial")


def test_capa_mostra_o_proprio_jogo(proj, gravar):
    """THUMBNAIL.md: vídeo de jogo com capa ou primeiro quadro genérico não passa."""
    proj.criadores["teste"]["tipo"] = "oficial"
    for pasta in ("fotos", "jogo"):
        (proj.raiz / "fontes" / pasta).mkdir(exist_ok=True)
        (proj.raiz / f"fontes/{pasta}/a.jpg").write_bytes(b"x")
    livre = {"foto": "fontes/fotos/a.jpg", "url": "https://commons.wikimedia.org/wiki/File:X.jpg", "autor": "Fulana", "licenca": "CC BY 2.0"}
    jogo = {**livre, "foto": "fontes/jogo/a.jpg", "url": "https://www.rockstargames.com/VI/media", "licenca": "material oficial"}
    def p(capa, *i):
        x = gravar(trechos=[{"inicio": 0, "narracao": "Ele esperou.", "cartela": "OI", "imagens": list(i)}], monetizacao="nenhuma", capa={"foto": capa["foto"], "texto": "OI"})
        return {**x, "_arquivos": [proj.raiz / "fontes/jogo/clipe.mp4"]}
    assert gates.capa_real(p(jogo, jogo, livre)) == []
    assert gates.capa_real(p(jogo, {"em": 1}, livre)) == []
    assert tem(gates.capa_real(p(livre, jogo)), "capa genérica")
    assert tem(gates.capa_real(p(jogo, livre, jogo)), "primeiro quadro")
    proj.criadores["teste"]["tipo"] = "podcast"  # podcast segue a própria capa, tirada da cena
    assert gates.capa_real(p(livre, livre)) == []


def _ps(*partes):
    ps, t = [], 0.0
    for voz, dur in partes:
        ps.append({"voz": voz, "t0": t, "t1": t + dur})
        t += dur
    return ps


def test_proporcao(proj):
    ok = _ps((1, 15), (0, 15), (1, 15), (0, 15), (1, 10))
    assert gates.proporcao(proj.cfg, ok) == []
    assert tem(gates.proporcao(proj.cfg, _ps((1, 30), (0, 15))), "duração")
    assert tem(gates.proporcao(proj.cfg, _ps((1, 10), (0, 20), (1, 5), (0, 20), (1, 10))), "narração nossa")
    assert tem(gates.proporcao(proj.cfg, _ps((1, 30), (0, 14), (0, 14), (1, 10))), "seguidos")


def test_molde_repetido(proj, gravar):
    p = gravar()
    antiga = {"id": "a", "assinatura": gates.assinatura(p), "roteiro": [t["narracao"] for t in p["trechos"] if t["narracao"]]}
    e = gates.repetido(proj.cfg, p, [antiga])
    assert tem(e, "mesma estrutura") and tem(e, "parecido") and tem(e, "abertura")
    assert gates.repetido(proj.cfg, p, [{"id": "b", "assinatura": "top:NoN", "roteiro": ["Outra história começa aqui."]}]) == []


@pytest.mark.parametrize("texto,motivo", [("Você não vai acreditar nisso", "isca"), ("Liga 47 99999-1234", "telefone"), ("Ele fraudou o jogo", "acusação")])
def test_linguagem(gravar, texto, motivo):
    assert tem(gates.linguagem(gravar(descricao=texto)), motivo)


def test_edicao(proj, gravar):
    e = gates.edicao(proj.cfg, gravar(gancho="um dois três quatro cinco seis sete oito", capa={"em": 1, "texto": "a b c d e"}, hashtags=["a"], zooms=[{"em": 1, "escala": 1.6}]))
    assert all(tem(e, x) for x in ("gancho", "capa", "hashtags", "zoom"))
    assert tem(gates.edicao(proj.cfg, gravar(quadro={})), "quadro.cima")


@pytest.mark.parametrize("formato,motivo", [("noticia", "fato_fonte"), ("frase", "frase"), ("top", "3 itens"), ("top", "criterio"), ("comunidade", "consentimento")])
def test_cada_modelo_tem_exigencia(proj, gravar, formato, motivo):
    assert tem(gates.edicao(proj.cfg, gravar(formato=formato)), motivo)


def test_top_sem_comentario(proj, gravar):
    o = lambda n: {"inicio": n, "fim": n + 2, "rotulo": f"Item {n}"}
    e = gates.edicao(proj.cfg, gravar(formato="top", criterio="coragem", trechos=[{"inicio": 0, "narracao": "Abre."}, o(1), o(3), o(5), {"inicio": 8, "narracao": "Fecha."}]))
    assert tem(e, "comentário nosso")


def test_tecnico(proj):
    boa, som = {"largura": 1080, "altura": 1920, "duracao": 70.0, "audio": True}, {"input_i": -14.2, "input_tp": -1.3}
    conferir = lambda m=boa, s=som, t="Créditos: @teste • Kick": gates.tecnico(proj.cfg, m, 30, s, 70, t, ["@teste • Kick"], [])
    assert conferir() == []
    assert tem(conferir({**boa, "largura": 720}), "resolução") and tem(conferir(s={"input_i": -20, "input_tp": -1.3}), "volume")
    assert tem(conferir(s={"input_i": -14, "input_tp": .5}), "pico") and tem(conferir(t="sem nada"), "descrição sem")


def test_id_invalido(proj):
    with pytest.raises(ErroModulo):
        proj.pauta("../fora")


def test_decisao_do_dono_exige_quem_e_quando():
    c = {**CRIADOR, "politica": "decisao_do_dono", "politica_fonte": "", "condicoes": "trecho curto e crédito"}
    assert tem(gates.politica("teste", c), "quem decidiu")
    assert gates.politica("teste", {**c, "ordem": {"por": "Matheus", "em": "2026-12-26"}}) == []
    assert tem(gates.politica("teste", {**c, "ordem": {"por": "Matheus", "em": "2026-12-26"}, "arroba": ""}), "crédito")


def test_conta_da_pauta(gravar):
    """O @ sai gravado no vídeo: cada pauta é de uma conta conhecida."""
    assert gravar()["conta"] == "@cortesecreto.br" and gravar(conta="@eduu343")["conta"] == "@eduu343"
    dela, nossa = gravar(conta="@eduu343"), gravar()
    assert (dela["marca"], dela["_identidade"]["destaque"]) == ("Pausa na Fase", "2EE6C5") and dela["_identidade"]["fonte"] == "Anton"
    assert (nossa["marca"], nossa["_identidade"]["destaque"]) == ("@cortesecreto.br", "D7FF3E")
    with pytest.raises(ErroModulo, match="não existe"):
        gravar(conta="@outra")
