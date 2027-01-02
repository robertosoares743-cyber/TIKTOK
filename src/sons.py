"""Efeitos curtos gerados por conta: nenhum som de terceiro (VISUAL.md, som como imagem)."""
import wave

import numpy as np

from .core.erros import ErroModulo

TAXA = 48000
SUBIDA = .8  # segundos de tensão antes da revelação
# dB a mais ou a menos que o volume pedido, pelo pico: o golpe carrega a ênfase; fundo e tique não disputam com a voz
NIVEL = {"golpe": 3, "abre": 2, "tique": -3, "agua": -2, "vento": -2, "motor": -3}


def _tempo(s):
    return np.arange(int(s * TAXA)) / TAXA


def _tom(t, hz, cai, desliza=0):
    """Nota que morre: hz no fim, hz + desliza no começo; cai: quanto mais alto, mais curta."""
    return np.sin(2 * np.pi * (hz * t + desliza * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * cai)


def _ar(semente, n, baixo, alto):
    """Ruído só entre duas frequências, com borda macia para não apitar."""
    f = np.fft.rfftfreq(n, 1 / TAXA)
    forma = 1 / (1 + (baixo / np.maximum(f, 1)) ** 4) / (1 + (f / alto) ** 4)
    som = np.fft.irfft(np.fft.rfft(np.random.default_rng(semente).standard_normal(n)) * forma, n)
    return som / np.abs(som).max()


def _monte(n, pico):
    """Cresce até o pico (parte do tempo) e desce, começando e acabando em zero."""
    return np.interp(np.arange(n) / n, [0, pico, 1], [0, 1, 0]) ** 2


def _passagem(v):  # ar que passa: três gravações diferentes, todas com o auge 0,14 s depois do instante
    dur, baixo, alto = [(.30, 500, 3200), (.24, 900, 5200), (.38, 350, 2300)][v % 3]
    n = int(dur * TAXA)
    return _ar(11 + v % 3, n, baixo, alto) * _monte(n, .14 / dur)


def _golpe(v):  # corpo grave para o fone e toque médio para o alto-falante do celular
    t, k = _tempo(.26), [1, .94, 1.06][v % 3]
    return _tom(t, 110 * k, 14, 120) + .55 * _tom(t, 620 * k, 30) + .5 * _tom(t, 930 * k, 42) + .25 * _ar(23 + v % 3, len(t), 1200, 4000) * np.exp(-t * 90)


def _clique(v):  # seco, com uma ponta aguda e um corpo de madeira
    t = _tempo(.06)
    return _tom(t, 1750, 110) + .6 * _tom(t, 2900, 190) + .4 * _tom(t, 820, 90)


def _abre(v):  # segundo zero: golpe aberto com brilho, curto para sair da frente da primeira palavra
    t = _tempo(.42)
    return _tom(t, 95, 11, 160) + .5 * _tom(t, 540, 16) + .4 * _tom(t, 810, 20) + .28 * _tom(t, 1620, 26) + .3 * _ar(31, len(t), 900, 6000) * np.exp(-t * 22)


def _sobe(v):  # tensão: tom e ar que sobem e param de vez no instante dado
    t = _tempo(SUBIDA); x = t / SUBIDA
    tom = sum(a * np.sin(2 * np.pi * h * SUBIDA * (180 * x + 260 * x ** 3)) for h, a in ((1, 1), (2, .5), (3, .3)))
    return (.5 * tom + .8 * _ar(41, len(t), 700, 5000) * x) * x ** 2 * (.75 + .25 * np.sin(2 * np.pi * (6 * t + 5 * t ** 2)))


def _tique(v):  # contador: tique e taque
    t = _tempo(.035)
    return _tom(t, 2400 if v % 2 else 2000, 170) + .5 * _tom(t, 1000, 200)


def _agua(v):  # bolhas que estouram subindo de tom, sobre um fio de água
    n = int(1.1 * TAXA); rng = np.random.default_rng(51 + v % 2); som = .22 * _ar(53 + v % 2, n, 500, 2600) * _monte(n, .35)
    for a in np.sort(rng.uniform(0, .85, 13)):
        t, i = _tempo(rng.uniform(.05, .11)), int(a * TAXA); hz = rng.uniform(420, 1150)
        som[i:i + len(t)] += rng.uniform(.4, 1) * np.sin(2 * np.pi * (hz * t + hz * 4 * t ** 2)) * np.sin(np.pi * np.arange(len(t)) / len(t)) ** .5 * np.exp(-t * 28)
    return som


def _metal(v):  # batida em metal: parciais que não combinam, cada uma morre no seu tempo
    t = _tempo(1.1)
    return sum(a * _tom(t, hz, c) for hz, a, c in ((410, .7, 5), (1130, 1, 6), (1131.8, .6, 6), (2210, .6, 9), (3650, .4, 14), (5400, .2, 22)))


def _vento(v):  # rajada: o ar abre e fecha devagar
    n = int(1.6 * TAXA); t = _tempo(1.6)
    return (_ar(61, n, 250, 900) * (1 - .6 * np.sin(np.pi * t / 1.6)) + _ar(62, n, 700, 2600) * np.sin(np.pi * t / 1.6)) * _monte(n, .45) ** .6


def _motor(v):  # turbina: zumbido que ganha rotação, pás batendo e ar
    t = _tempo(1.6); rot = 1 - .35 * np.exp(-t * 2.2); fase = 2 * np.pi * np.cumsum(rot) / TAXA
    zumbe = sum(a * np.sin(h * 120 * fase) for h, a in ((1, .6), (2, .5), (4, .7), (6, .5), (9, .3)))
    return (zumbe * (.8 + .2 * np.sin(15 * fase)) + .5 * np.sin(1480 * fase) + .9 * _ar(71, len(t), 500, 2800)) * _monte(len(t), .5) ** .4


EFEITOS = {f.__name__[1:]: f for f in (_passagem, _golpe, _clique, _abre, _sobe, _tique, _agua, _metal, _vento, _motor)}


def _efeito(nome, v=0):
    """O som com pico 1, entrada e saída em zero. v: quantas vezes ele já tocou, para variar."""
    if nome not in EFEITOS:
        raise ErroModulo(f"efeito de som desconhecido: {nome}; existem: {', '.join(EFEITOS)}")
    som = EFEITOS[nome](v)
    som = som - som.mean() * _monte(len(som), .5) * 3  # tira o desvio do zero sem criar degrau nas pontas (a média do monte é um terço)
    a, b = int(.002 * TAXA), int((.012 if nome != "tique" else .006) * TAXA)
    som[:a] *= np.linspace(0, 1, a); som[-b:] *= np.linspace(1, 0, b)
    return som / np.abs(som).max()


def trilha(momentos, dur, db, saida):
    """momentos: [(segundo, nome)] ou [(segundo, nome, dB a mais)]; db: o pico dos efeitos. 'sobe' acaba no segundo dado; os outros começam nele."""
    som, vezes, maior = np.zeros(int((dur + 1) * TAXA)), {}, 10 ** (db / 20)
    for t, nome, *mais in sorted(momentos, key=lambda m: m[0]):
        e = _efeito(nome, vezes.get(nome, 0)); vezes[nome] = vezes.get(nome, 0) + 1
        vol = 10 ** ((db + NIVEL.get(nome, 0) + sum(mais)) / 20); maior = max(maior, vol)
        a = int(t * TAXA) - (len(e) if nome == "sobe" else 0)
        if a < 0:  # o começo não cabe: entra macio de onde der
            e = e[-a:]; a = 0; n = min(len(e), TAXA // 50); e[:n] *= np.linspace(0, 1, n)
        if 0 < len(som) - a < len(e):
            e = e[:len(som) - a]; n = min(len(e), TAXA // 50); e[-n:] *= np.linspace(1, 0, n)
        e = e[:max(len(som) - a, 0)]
        som[a:a + len(e)] += e * vol
    # efeitos no mesmo instante não se somam sem fim: acima do mais alto pedido, a curva dobra e para 3 dB depois
    teto = min(maior * 1.41, .89); joelho = teto / 1.41; x = np.abs(som); passa = x > joelho
    som[passa] = np.sign(som[passa]) * (joelho + (teto - joelho) * np.tanh((x[passa] - joelho) / (teto - joelho)))
    pcm = np.round(som * 32767).astype("<i2")
    with wave.open(str(saida), "wb") as w:  # os dois lados iguais: nada some no celular de um alto-falante só
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(TAXA)
        w.writeframes(np.repeat(pcm, 2).tobytes())
