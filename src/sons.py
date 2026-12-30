"""Efeitos curtos gerados por conta: nenhum som de terceiro (VISUAL.md, som como imagem)."""
import wave

import numpy as np

TAXA = 48000


def _efeito(nome):
    rng = np.random.default_rng(7)
    if nome == "passagem":  # ar que passa
        n = int(.28 * TAXA)
        ruido = np.convolve(rng.standard_normal(n), np.ones(24) / 24, "same")
        return ruido * np.sin(np.linspace(0, np.pi, n)) ** 2
    if nome == "golpe":  # grave curto
        t = np.arange(int(.22 * TAXA)) / TAXA
        return np.sin(2 * np.pi * (70 * t + 60 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 18)
    t = np.arange(int(.05 * TAXA)) / TAXA  # clique
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 120)


def trilha(momentos, dur, db, saida):
    som = np.zeros(int((dur + 1) * TAXA))
    for t, nome in momentos:
        e, a = _efeito(nome), int(t * TAXA)
        e = (e / np.abs(e).max() * 10 ** (db / 20))[:len(som) - a]
        som[a:a + len(e)] += e
    pcm = (np.clip(som, -1, 1) * 32767).astype("<i2")
    with wave.open(str(saida), "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(TAXA)
        w.writeframes(np.repeat(pcm, 2).tobytes())
