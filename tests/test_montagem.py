import json
import subprocess

import pytest

from conftest import VID, voz_falsa
from src import editor, gates, momentos, montagem, pipeline, voz
from src.core import ff, legenda
from src.core.erros import ErroModulo, GateReprovado


def test_legendas(tmp_path):
    srt = tmp_path / "a.srt"
    srt.write_text("1\n00:00:01,000 --> 00:00:03,000\noi gente boa\n\n2\n00:00:04,000 --> 00:00:05,000\ntchau\n", encoding="utf-8")
    ps = legenda.ler(srt)
    assert [w["p"] for w in ps] == ["oi", "gente", "boa", "tchau"] and ps[0]["ini"] == 1 and abs(ps[2]["fim"] - 3) < .01
    tsv = tmp_path / "a.tsv"
    tsv.write_text("# nota\n1.00\t1.50\toi\n1.50\t2.00\tgente\n", encoding="utf-8")
    assert legenda.ler(tsv)[1] == {"p": "gente", "ini": 1.5, "fim": 2.0}
    vtt = tmp_path / "a.vtt"
    vtt.write_text("WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nolha<00:00:01.500><c> isso</c>\n", encoding="utf-8")
    assert [(w["p"], w["ini"]) for w in legenda.ler(vtt)] == [("olha", 1.0), ("isso", 1.5)]


def test_enxugar_nunca_corta_palavra():
    fala = [{"p": "oi", "ini": 2.0, "fim": 3.0}]
    ps = montagem.enxugar(0, 10, [(1.0, 5.0), (7.0, 7.3)], fala, .1)
    assert any(a <= 2.0 and z >= 3.0 for a, z in ps)
    assert sum(z - a for a, z in ps) < 8


def test_levar():
    ps = [{"fonte": 0, "ini": 10, "fim": 12, "t0": 0, "t1": 2}, {"fonte": 0, "ini": 20, "fim": 25, "t0": 2, "t1": 7}]
    assert montagem.levar(ps, 11) == 1 and montagem.levar(ps, 15) == 2 and montagem.levar(ps, 21) == 3 and montagem.levar(ps, 99) is None


def test_agrupar():
    ps = legenda.repartir("isso aqui é uma frase bem comprida.", 0, 4)
    assert all(len(g) <= 4 for g in legenda.agrupar(ps, 4, 24))


def test_legenda_nao_mistura_quem_fala():
    dele = [{**w, "nossa": False} for w in legenda.repartir("aposta comigo", 0, 1)]
    nossa = [{**w, "nossa": True} for w in legenda.repartir("então uma pessoa", 1, 2)]
    assert [len(g) for g in legenda.agrupar(dele + nossa, 4, 40)] == [2, 3]


def test_aviso_espera_a_cartela_sair(proj, gravar, tmp_path):
    from src import editor
    p = gravar(contexto=[{"em": 6.5, "texto": "O chat não perdoa"}], trechos=[{"inicio": 0, "narracao": "Abre."}, {"inicio": 2, "fim": 6}, {"inicio": 6, "narracao": "Meio.", "cartela": "TELA"}])
    ps = [{"trecho": 0, "fonte": 0, "ini": 0, "fim": 4, "t0": 0, "t1": 4, "voz": True}, {"trecho": 1, "fonte": 0, "ini": 2, "fim": 6, "t0": 4, "t1": 8, "voz": False},
          {"trecho": 2, "fonte": 0, "ini": 6, "fim": 16, "t0": 8, "t1": 18, "voz": True}]
    editor.escrever_textos(proj.cfg, p, {"arroba": "@teste"}, ps, [], tmp_path / "t.ass")
    aviso = next(x for x in (tmp_path / "t.ass").read_text(encoding="utf-8").splitlines() if "não perdoa" in x)
    assert aviso.split(",")[1] == "0:00:12.00"  # a cartela ocupa de 8 a 12 s


def test_momentos():
    import numpy as np
    vs = np.full(600, -30.0)
    vs[300:303] = -10
    achados = momentos.escolher(vs, {"antes_s": 20, "depois_s": 12, "vizinhanca_s": 120, "quantos": 5})
    assert len(achados) == 1 and achados[0]["ini"] <= 300 <= achados[0]["fim"]


def _live(arq, dur=12):
    subprocess.run([ff.ferramenta("ffmpeg"), "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=1280x720:r=30:d={dur}", "-f", "lavfi", "-i",
                    f"aevalsrc='0.3*sin(2*PI*300*t)*(0.6+0.4*sin(2*PI*4*t))*not(between(t,3.5,4.6))':s=48000:d={dur}", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", str(arq)], check=True)


@pytest.fixture
def curto(proj, monkeypatch):
    """Vídeo de teste curto e com voz falsa: confere a montagem, não o modelo de voz."""
    proj.cfg["monetizacao"]["duracao"] = [5, 40]
    monkeypatch.setattr(voz, "_falar", voz_falsa)
    _live(proj.raiz / "fontes" / "live.mp4")
    return proj


def test_video_inteiro(curto, gravar):
    gravar()
    pipeline.transcrever(curto, VID, ouvir=lambda cfg, itens, pasta: [{"p": "olha", "ini": 2.2, "fim": 2.6}, {"p": "isso", "ini": 2.6, "fim": 3.0}, {"p": "gente", "ini": 8, "fim": 8.5}])
    video, ficha = pipeline.produzir(curto, VID)
    assert video.name == "2026-12-26_teste_momento_prova-teste.mp4" and ficha["gate_direitos"] == "passou" and ficha["cortes"] > 5  # o silêncio saiu
    m = ff.sondar(video)
    assert (m["largura"], m["altura"]) == (1080, 1920) and abs(ficha["lufs"] + 14) <= 1
    assert len(ficha["roteiro"]) == 3 and "@teste • Kick" in ficha["descricao"] and any("IA" in x for x in ficha["ao_postar"])
    assert video.with_name(video.stem + "_capa.jpg").exists()
    textos = (curto.trabalho(VID) / "textos.ass").read_text(encoding="utf-8")
    assert "OLHA" in textos and "@cortesecreto.br" in textos and ficha["conta"] == "@cortesecreto.br"
    with pytest.raises(ErroModulo):
        pipeline.aprovar(curto, VID, " ")
    destino, f = pipeline.aprovar(curto, VID, "Revisor de Teste")
    assert destino.exists() and f["status"] == "aprovado"
    video.write_bytes(video.read_bytes() + b"0")
    with pytest.raises(GateReprovado, match="mudou"):
        pipeline.aprovar(curto, VID, "Revisor de Teste")


def test_podcast_no_painel(curto, gravar):
    curto.criadores["teste"]["tipo"] = "podcast"
    curto.cfg["monetizacao"]["so_texto_vale"] = True  # aqui se confere o desenho do painel; a trava tem teste próprio
    fala = lambda n, c: {"inicio": n, "fim": n + 2, "rotulo": "O contexto", "comentario": c}
    gravar(formato="noticia", fato_fonte="https://exemplo.com/fato", quadro={}, sem_fala=True, trechos=[fala(0, "Ele *esperou*."), fala(4.7, "O contexto."), fala(7, "A leitura."), fala(9, "O desfecho.")])
    video, ficha = pipeline.produzir(curto, VID)
    assert ficha["gate_direitos"] == "passou" and ficha["conducao"] == "texto" and ficha["narracao_s"] == 0 and len(ficha["roteiro"]) == 4
    assert ficha["ao_postar"] == []  # sem voz de IA para rotular e sem música
    textos = (curto.trabalho(VID) / "textos.ass").read_text(encoding="utf-8")
    assert "O CONTEXTO" in textos and "O desfecho." in textos and "Você pagaria essa aposta?" in textos


def test_podcast_com_voz_sobre_imagem_real(proj, gravar, tmp_path):
    from src import editor
    proj.criadores["teste"]["tipo"] = "podcast"
    nossa, dele = (lambda n: {"inicio": n, "narracao": "Ele esperou.", "cartela": "SEM *CENA*", "imagens": [{"em": 5}, {"em": 1}]}), {"inicio": 4, "fim": 8}
    p = gravar(trechos=[nossa(0), dele, nossa(9)])
    ps = [{"trecho": 0, "fonte": 0, "ini": 0, "fim": 4, "t0": 0, "t1": 4, "voz": True}, {"trecho": 1, "fonte": 0, "ini": 4, "fim": 8, "t0": 4, "t1": 8, "voz": False},
          {"trecho": 2, "fonte": 0, "ini": 9, "fim": 13, "t0": 8, "t1": 12, "voz": True}]
    editor.escrever_textos(proj.cfg, p, proj.criadores["teste"], ps, [], tmp_path / "t.ass")
    linhas = (tmp_path / "t.ass").read_text(encoding="utf-8").splitlines()
    assert not any("l 1080 0 1080 1920" in x for x in linhas)  # nenhuma tela criada cobre a imagem
    assert [x.split(",")[1:3] for x in linhas if ",Credito," in x] == [["0:00:00.00", "0:00:01.99"], ["0:00:01.99", "0:00:04.00"], ["0:00:04.00", "0:00:08.00"],
                                                                       ["0:00:08.00", "0:00:09.99"], ["0:00:09.99", "0:00:12.00"]]  # um centésimo antes, para o crédito cair no mesmo quadro da troca


def test_narracao_corre_sobre_foto_e_cena(proj, gravar, tmp_path):
    from src import editor
    _live(proj.raiz / "fontes/live.mp4")
    ff.ffmpeg(["-f", "lavfi", "-i", "testsrc=s=1600x1200:d=1", "-frames:v", "1", "-update", "1", proj.raiz / "fontes/foto.jpg"])
    foto = {"foto": "fontes/foto.jpg", "url": "https://commons.wikimedia.org/wiki/File:X.jpg", "autor": "Fulana", "licenca": "CC BY 2.0"}
    p = gravar(trechos=[{"inicio": 0, "narracao": "Ele esperou.", "cartela": "OI", "imagens": [{"em": 5}, foto]}, {"inicio": 4, "fim": 8}])
    ps = [{"trecho": 0, "fonte": 0, "ini": 11.5, "fim": 14.5, "t0": 0, "t1": 3, "voz": True}, {"trecho": 1, "fonte": 0, "ini": 4, "fim": 8, "t0": 3, "t1": 7, "voz": False}]  # a fonte acaba em 12 s, antes do fim da narração
    [(nome, pedaco)] = editor.narracoes(p, ps, p["_arquivos"], proj.cfg, 30, tmp_path)
    m = ff.sondar(tmp_path / nome)
    assert (m["largura"], m["altura"]) == (1080, 1920) and abs(m["duracao"] - 3) < .05 and pedaco is ps[0]
    cor = [subprocess.run([ff.ferramenta("ffprobe"), "-v", "error", "-show_entries", "stream=pix_fmt,color_range,color_space,color_transfer,color_primaries,chroma_location", "-of", "csv", str(tmp_path / f"real0_{k}.mp4")],
                          capture_output=True, text=True, check=True).stdout for k in (0, 1)]
    assert cor[0] == cor[1] and "left" in cor[0]
    vozes = {0: {"arquivo": "voz.wav", "frases": [{"texto": "Ele esperou.", "ini": 0, "fim": 2}], "duracao": 3}}
    ff.ffmpeg(["-f", "lavfi", "-i", "sine=d=3", tmp_path / "voz.wav"])
    editor.montar(proj.cfg, {**p, "fps": 30}, proj.criadores["teste"], p["_arquivos"], ps, [], vozes, tmp_path, tmp_path / "v.mp4")
    assert abs(ff.sondar(tmp_path / "v.mp4")["imagem"] - 7) < .1  # foto e vídeo com dados de cor diferentes congelavam a imagem no meio
    assert "\nFotos (Wikimedia Commons, recortadas): Fulana (CC BY 2.0)\n" in pipeline.descricao(p, proj.criadores["teste"])


def test_volume_compensa_o_limitador(proj, tmp_path):
    """Fala baixa com picos altos: o limitador corta os picos e o som saía abaixo do volume certo."""
    subprocess.run([ff.ferramenta("ffmpeg"), "-v", "error", "-y", "-f", "lavfi", "-i", "aevalsrc='(0.1+0.6*lt(mod(t,0.5),0.04))*sin(2*PI*330*t)':d=8:s=48000", str(tmp_path / "som.wav")], check=True)
    a = proj.cfg["audio"]
    ff.ffmpeg(["-i", "som.wav", "-af", editor.nivelar(a, tmp_path), "-c:a", "pcm_s16le", "fim.wav"], cwd=tmp_path)
    m = ff.medir_som(tmp_path / "fim.wav")
    assert abs(m["input_i"] - a["lufs"]) <= a["lufs_tolerancia"] / 2 and m["input_tp"] <= a["pico_max_db"]


def test_politica_que_cai_derruba_a_aprovacao(curto, gravar):
    p = gravar(sem_fala=True)
    pipeline.produzir(curto, VID)
    curto.criadores["teste"]["politica"] = "proibida"
    with pytest.raises(GateReprovado, match="proíbe"):
        pipeline.aprovar(curto, VID, "Revisor de Teste")
    assert not curto.arquivo(p, "aprovados").exists()


def test_legenda_sem_revisao_nao_vira_video(curto, gravar):
    p = gravar(legenda_revisada=False)
    curto.legenda(p).write_text("2.2\t2.6\tolha\n", encoding="utf-8")
    with pytest.raises(GateReprovado, match="não revisada"):
        pipeline.produzir(curto, VID)
    assert not curto.arquivo(p).exists()


def test_textos_na_area_livre(proj):
    from src import editor
    z = proj.cfg["zona"]
    for y in (*editor.Y.values(), *editor.alturas({"quadro": {}, "molde": {"layout": "dividida"}}), *editor.alturas({"quadro": {}, "molde": {"layout": "cheia"}})):
        assert z["y0"] < y < z["y1"]


def test_ficha_abre(curto, gravar):
    gravar(sem_fala=True)
    video, _ = pipeline.produzir(curto, VID)
    f = json.loads(video.with_suffix(".json").read_text(encoding="utf-8"))
    assert f["origem"][0]["url"].startswith("https://kick.com") and f["status"] == "em revisão" and f["assinatura"] == gates.assinatura(curto.pauta(VID))
