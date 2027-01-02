"""Número falado certo, conferência que não repete o erro de quem gera, voz por frase e efeitos (auditoria de 01/01/2027: COD-02, COD-03, AUD-01 a AUD-04)."""
import re
import wave

import numpy as np
import pytest
import yaml

from conftest import voz_falsa
from src import sons, voz
from src.core.erros import ErroModulo
from src.core.fala import estranho, por_extenso


@pytest.mark.parametrize("escrito, falado", [linha.split(" = ") for linha in """
São cerca de 2 mil cobras = São cerca de duas mil cobras
E já foi registrada 41 vezes. = E já foi registrada quarenta e uma vezes.
2 milhões de cobras = dois milhões de cobras
2 milhões e 200 mil pessoas = dois milhões e duzentas mil pessoas
21 mulheres = vinte e uma mulheres
200 aves = duzentas aves
31 mortes = trinta e uma mortes
Tem 1 cobra = Tem uma cobra
1 hora = uma hora
41 longas vezes = quarenta e uma longas vezes
2 mil e poucas pessoas = duas mil e poucas pessoas
2 grandes ilhas = duas grandes ilhas
2 ou 3 toneladas = duas ou três toneladas
1 em cada 3 mulheres = uma em cada três mulheres
1.001 noites = mil e uma noites
2,5 toneladas = duas vírgula cinco toneladas
as outras 2 morreram = as outras duas morreram
2 das cobras = duas das cobras
2 capas = duas capas
2 fotos = duas fotos
2 mãos = duas mãos
2 raízes = duas raízes
400 gramas = quatrocentos gramas
200 atletas = duzentos atletas
2 atletas feridas = duas atletas feridas
21 dias = vinte e um dias
2 mapas = dois mapas
21 problemas = vinte e um problemas
200 corações = duzentos corações
2 cães = dois cães
2 porta-aviões = dois porta-aviões
1 mil pessoas = mil pessoas
Fase 1 mata = Fase um mata
dia 2 = dia dois
Em 2022 as mulheres = Em dois mil e vinte e dois as mulheres
século XIX = século dezenove
Século V = Século cinco
séculos XV e XVI = séculos quinze e dezesseis
Pedro II = Pedro segundo
Elizabeth II = Elizabeth segunda
Bento XVI = Bento dezesseis
II Guerra Mundial = Segunda Guerra Mundial
GTA VI = gê tê á seis
O XV = O quinze
3º lugar = terceiro lugar
21ª vez = vigésima primeira vez
1º de maio = primeiro de maio
120 km/h = cento e vinte quilômetros por hora
802 km² = oitocentos e dois quilômetros quadrados
5 cm = cinco centímetros
21 t = vinte e uma toneladas
3 milhões de km = três milhões de quilômetros
-5 °C = menos cinco graus Célsius
30ºC = trinta graus Célsius
às 10h30 = às dez e trinta
1h05 = uma hora e cinco minutos
US$ 5 milhões = cinco milhões de dólares
US$ 2,50 = dois dólares e cinquenta centavos
R$ 1.743,21 = mil setecentos e quarenta e três reais e vinte e um centavos
R$ 2 mil = dois mil reais
13,75% = treze vírgula setenta e cinco por cento
10x mais = dez vezes mais
1080x1920 = 1080x1920
A380 = A380
""".strip().splitlines()])
def test_numero_falado(escrito, falado):
    assert por_extenso(escrito) == falado and por_extenso(falado) == falado and estranho(falado) == []


def test_a_conferencia_acusa_o_que_a_voz_diria_errado():
    """A conferência antiga passava o texto e o ouvido pela mesma função e dava igual."""
    for t in ("dois mil cobras", "quarenta e um vezes", "vinte e um mulheres", "duzentos aves", "trinta e um mortes", "dois mil e poucas pessoas", "duas dias", "quatrocentas gramas", "duas mil anos",
              "um cobra", "dois mãos", "duzentos espécies", "dois das cobras e dois delas", "duas mil e quinhentos pessoas", "às dois"):
        assert estranho(f"Foram {t}.".replace("Foram às", "Chegou às")), t
    for t in ("cada um cobra o seu preço", "os dois nas ruas", "um dia", "um para todos", "dois vírgula cinco mil curtidas", "as duas", "dois caras", "duas etiquetas", "um em cada três homens", "dois milhões de pessoas"):
        assert estranho(t) == [], t


def test_a_conferencia_nao_usa_a_lista_de_quem_gera(monkeypatch):
    from src.core import fala
    monkeypatch.setattr(fala, "_FEMININAS", set()); monkeypatch.setattr(fala, "_FIM_F", re.compile("$^"))
    assert fala.estranho(fala.por_extenso("41 vezes")) == ["quarenta e um vezes"]


def test_todas_as_pautas_sem_numero_estranho():
    from src.pipeline import RAIZ
    ruins = []
    for a in (RAIZ / "pautas").rglob("*.yaml"):
        p = yaml.safe_load(a.read_text(encoding="utf-8"))
        if p.get("idioma", "pt-BR") == "pt-BR":
            ruins += [(a.name, x) for t in [f["pt"] for f in p.get("falas") or []] + [t.get("narracao") or "" for t in p.get("trechos") or []] for x in estranho(por_extenso(t))]
    assert ruins == []


CFG = {"motor": "teste", "pausa_s": .3, "pausas_s": {".": .2}}


def _som(arq):
    with wave.open(str(arq)) as w:
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)


def test_pausa_e_ganho_por_frase(tmp_path):
    t = "Ele parou. Ela sumiu. Ninguém viu."
    a = voz.narrar(CFG, t, tmp_path, "a.wav", falar=voz_falsa); b = voz.narrar(CFG, t, tmp_path, "b.wav", falar=voz_falsa, pausas={1: .6}, ganhos={2: -6})
    vao = lambda v, n: round(v["frases"][n + 1]["ini"] - v["frases"][n]["fim"], 2)
    assert [vao(a, 0), vao(a, 1)] == [.2, .2] and [vao(b, 0), vao(b, 1)] == [.2, .6]
    nivel = lambda arq, f: np.sqrt((_som(tmp_path / arq)[1][int(f["ini"] * _som(tmp_path / arq)[0]):int(f["fim"] * _som(tmp_path / arq)[0])] ** 2).mean())
    db = [20 * np.log10(nivel("b.wav", y) / nivel("a.wav", x)) for x, y in zip(a["frases"], b["frases"])]
    assert abs(db[0]) < .1 and abs(db[1]) < .1 and abs(db[2] + 6) < .2
    for ruim in ({"pausas": {3: .5}}, {"ganhos": {-1: 1}}, {"pausas": {0: -.1}}):
        with pytest.raises(ErroModulo):
            voz.narrar(CFG, t, tmp_path, "c.wav", falar=voz_falsa, **ruim)


def test_ganho_nunca_estoura():
    som = (np.sin(np.arange(22050) / 30) * np.linspace(0, 32767, 22050)).astype(np.int16)
    forte = voz._limitar(som * 10 ** (12 / 20), 22050)
    assert np.abs(forte.astype(int)).max() <= voz.TETO and np.abs(np.diff(forte.astype(int))).max() < 6000  # sem dar a volta para o outro sinal
    assert (voz._limitar(som * .5, 22050) == np.round(som * .5)).all()


def test_piper_sem_ajuste_por_frase_entra_na_chave(tmp_path, monkeypatch):
    """Áudio guardado do jeito antigo não pode ser reaproveitado."""
    import hashlib
    cfg = {"motor": "piper", "piper_modelo": "x.onnx", "pausa_s": .3}
    (tmp_path / "voz").mkdir(); velho = hashlib.sha1("motor=piper|piper_modelo=x.onnx|Ele parou.".encode()).hexdigest()[:20] + ".wav"
    voz_falsa(cfg, [(tmp_path / "voz" / velho, "Ele parou.")]); pedidas = []
    voz.narrar(cfg, "Ele parou.", tmp_path, falar=lambda c, itens: (pedidas.extend(itens), voz_falsa(c, itens)))
    assert len(pedidas) == 1 and len(list((tmp_path / "voz").glob("*.wav"))) == 2


def _trilha(tmp_path, momentos, dur=3, db=-17):
    sons.trilha(momentos, dur, db, tmp_path / "e.wav")
    with wave.open(str(tmp_path / "e.wav")) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2)
    assert (x[:, 0] == x[:, 1]).all()
    return x[:, 0] / 32768


def _celular(x):
    f = np.fft.rfftfreq(len(x), 1 / sons.TAXA)
    return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (400 / np.maximum(f, .1)) ** 8), len(x))


@pytest.mark.parametrize("nome", sorted(sons.EFEITOS))
def test_efeito_limpo_e_audivel_no_celular(tmp_path, nome):
    for v in range(3):
        e = sons._efeito(nome, v)
        assert abs(e[0]) < .01 and abs(e[-1]) < .01 and abs(np.abs(e).max() - 1) < 1e-9 and abs(e.mean()) < .01
    x = _trilha(tmp_path, [(1.5, nome)]); pico = 20 * np.log10(np.abs(x).max())
    assert abs(pico - (-17 + sons.NIVEL.get(nome, 0))) < .3
    assert 20 * np.log10(np.abs(_celular(x)).max()) > pico - 7  # o golpe antigo perdia 17 dB no pico e 35 no nível médio


def test_onde_cada_efeito_cai(tmp_path):
    onde = lambda x: (np.flatnonzero(np.abs(x) > 1e-4)[[0, -1]] / sons.TAXA).round(2)
    a, b = onde(_trilha(tmp_path, [(2, "sobe")]))
    assert 1.2 <= a < 1.6 and abs(b - 2) < .02  # a tensão acaba no instante dado
    assert onde(_trilha(tmp_path, [(2, "abre")]))[0] == 2 and onde(_trilha(tmp_path, [(.3, "sobe")]))[1] == .3
    for v in range(3):
        assert abs(np.average(np.arange(len(e := sons._efeito("passagem", v))), weights=e ** 2) / sons.TAXA - .15) < .03


def test_passagem_nao_repete_e_dB_a_mais(tmp_path):
    x = _trilha(tmp_path, [(0, "passagem"), (1, "passagem"), (2, "passagem")]); p = [x[int(a * sons.TAXA):int((a + .5) * sons.TAXA)] for a in range(3)]
    assert all(abs(np.corrcoef(p[i], p[j])[0, 1]) < .3 for i, j in ((0, 1), (1, 2), (0, 2)))
    assert abs(20 * np.log10(np.abs(_trilha(tmp_path, [(1, "clique", 4)])).max() / np.abs(_trilha(tmp_path, [(1, "clique")])).max()) - 4) < .1
    assert np.abs(_trilha(tmp_path, [(1, "golpe")] * 8)).max() <= 10 ** (-14 / 20) * 1.42 and len(_trilha(tmp_path, [(9, "golpe"), (3.95, "metal")])) == 4 * sons.TAXA
    with pytest.raises(ErroModulo, match="desconhecido"):
        sons.trilha([(0, "estrondo")], 1, -17, tmp_path / "x.wav")
