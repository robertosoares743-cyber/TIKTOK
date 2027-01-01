"""A abertura e o 3D (INTRO_3D.md, 30/12/2026): o que reprova antes da voz, depois da voz e no vídeo pronto."""
import subprocess
from types import SimpleNamespace

import pytest

from src import dados, gates, tresd3d
from src.core import ff

tem = lambda erros, parte: any(parte in e for e in erros)


def pauta(primeira="Esse furo pode salvar uma vida.", segunda="E não, não é para a tinta.", **muda):
    p = {"id": "2026-12-31-x", "titulo": "Pra que serve esse furo?", "motivo": "segredo", "virada": "1:não", "fontes": ["BIC"], "fotos": {"a": {"tresd": "caneta", "plano": "furo"}},
         "falas": [{"pt": primeira, "en": "One.", "fotos": [{"f": "a"}]}, {"pt": segunda, "en": "Two.", "fotos": [{"f": "a"}]}, {"pt": "Você já tinha reparado nele?", "en": "Three?", "fotos": [{"f": "a"}]}],
         "cenas": [{"t": "gancho", "de": 0, "l": ["ESSE FURO?"]}]}
    return {**p, **muda}


def test_abertura_boa_passa(): assert dados.conferir(pauta(), liberado=True) == []


@pytest.mark.parametrize("frase, erro", [("Você sabia que essa tampa tem um furo?", "saudação"), ("O critério é o número de prêmios.", "saudação"), ("A tampa da caneta é azul.", "não abre dúvida"),
                                         ("Esse furo pequeno que fica bem na ponta da tampa pode salvar uma vida.", "o máximo é 10"), ("Segundo a BIC, esse furo salva vidas.", "contexto cedo demais")])
def test_abertura_fraca_reprova(frase, erro): assert tem(dados.conferir(pauta(frase), liberado=True), erro)


def test_contexto_na_segunda_frase_reprova(): assert tem(dados.conferir(pauta(segunda="A conta é de um projeto de fãs."), liberado=True), "contexto cedo demais")


def test_falta_texto_virada_ou_motivo(): assert all(tem(dados.conferir(pauta(cenas=[], virada=None, motivo=None), liberado=True), x) for x in ("texto na tela", "virada", "motivo"))


def test_utilidade_publica_no_titulo_reprova(): assert tem(dados.conferir(pauta(titulo="O que muda no salário mínimo"), liberado=True), "utilidade pública")


def test_pauta_antiga_fica_fora(): assert dados.conferir(pauta("A tampa da caneta é azul.", id="2026-12-30-x", cenas=[], virada=None, motivo=None), liberado=True) == []


def test_3d_liberado_pelo_matheus(proj): assert proj.cfg["molde_novo"]["tresd_liberado"] and tem(dados.conferir(pauta()), "está desligado")


def test_3d_so_na_abertura_ou_em_explicacao():
    p = pauta(); meio = {"pt": "O ar passa por ele.", "en": "Air goes through.", "fotos": [{"f": "a"}]}; fala = p["falas"]
    p["falas"] = fala[:2] + [{**meio}, {**meio}, {**fala[2], "explica": True}]
    assert tem(dados.conferir(p, liberado=True), "fala 3: 3D só na abertura")
    p["falas"][3]["explica"] = True
    assert dados.conferir(p, liberado=True) == []


def test_3d_nao_passa_da_metade():
    p = pauta(fotos={"a": {"tresd": "caneta"}, "b": {"arq": "x.jpg"}})
    assert dados.parte_3d(p, [("a", 0, 4), ("b", 4, 10)], .5) == [] and tem(dados.parte_3d(p, [("a", 0, 7), ("b", 7, 10)], .5), "70% do vídeo")


def test_plano_que_nao_existe(): assert tresd3d.planos("caneta") == ["furo", "tampa", "corte", "fechada"] and tem(dados.conferir(pauta(fotos={"a": {"tresd": "caneta", "plano": "lua"}}), liberado=True), "planos de caneta")


def test_tempos_da_abertura():
    T = lambda ini, fim, vira: SimpleNamespace(falas=[{"fr": [{"ini": ini, "fim": fim}]}], quando=lambda em, p: vira)
    c = lambda *t: [("a", x, x + 1) for x in t]
    assert dados.abertura_tempo(pauta(), T(.1, 2, 3), c(0, 2)) == []
    ruim = dados.abertura_tempo(pauta(), T(.8, 4, 9), c(0, 5))
    assert len(ruim) == 4 and tem(ruim, "a voz só entra") and tem(ruim, "a imagem não troca")


def test_comeco_parado_e_comeco_em_movimento(tmp_path):
    def video(nome, fonte):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", fonte, "-t", "1", "-pix_fmt", "yuv420p", str(tmp_path / nome)], check=True)
        return ff.comeco_mexe(tmp_path / nome)
    assert video("a.mp4", "color=gray:s=108x192:r=30") < .1 and video("b.mp4", "testsrc2=s=108x192:r=30") > .5


def test_corte_com_comeco_parado_reprova(proj):
    p = {"molde_novo": True, "id": "2026-12-31-x"}
    assert tem(gates.movimento(proj.cfg, p, [], .1), "quase não se mexe") and gates.movimento(proj.cfg, p, [], 2) == [] and gates.movimento(proj.cfg, {**p, "id": "2026-12-30-x"}, [], .1) == []


def test_ficha_de_dados_nao_derruba_o_conferir(tmp_path):
    """A ficha de src/dados.py não tem aprovado_em: em 01/01/2027 isso quebrou conferir, produzir e aprovar."""
    import json
    from src.pipeline import _aprovados
    d = tmp_path / "saida" / "aprovados"; d.mkdir(parents=True)
    for f in ({"id": "2026-12-31-x"}, {"id": "2026-12-28-y", "aprovado_em": "2026-12-28"}): (d / f"{f['id']}.json").write_text(json.dumps(f), encoding="utf-8")
    assert [f["id"] for f in _aprovados(SimpleNamespace(raiz=tmp_path), "z")] == ["2026-12-31-x", "2026-12-28-y"]
