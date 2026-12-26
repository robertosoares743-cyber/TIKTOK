"""Narração frase a frase com a voz do projeto YOUTUBE (Supertonic), o que dá o tempo da legenda."""
import functools
import hashlib
import re
import wave

import numpy as np

from .core.erros import ErroModulo
from .core.fala import por_extenso


def frases(texto):
    partes = re.split(r"(?<=[.!?…])\s+(?=[A-ZÀ-Ú0-9\"“])", re.sub(r"\s+", " ", texto).strip())
    return [p for p in partes if p]


def _gravar(arq, som, taxa):
    with wave.open(str(arq), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(taxa)
        w.writeframes(som.tobytes())


def _ler(arq):
    with wave.open(str(arq)) as w:
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)


@functools.lru_cache(1)
def _modelo(nome, voz):
    from supertonic import TTS
    tts = TTS(model=nome, intra_op_num_threads=3)
    return tts, tts.get_voice_style(voz)


def _falar(cfg, itens):
    """Roda nesta máquina, sem chave nem custo. O modelo é baixado só na primeira vez."""
    try:
        tts, estilo = _modelo(cfg["local_modelo"], cfg["local_voz"])
    except Exception as e:
        raise ErroModulo(f"a voz local não carregou: {type(e).__name__}: {str(e)[:200]}") from e
    for arq, texto in itens:
        som, _ = tts.synthesize(por_extenso(texto), voice_style=estilo, lang="pt", total_steps=cfg["local_passos"], speed=cfg["local_velocidade"])
        som = np.asarray(som, dtype=np.float32).ravel()
        _gravar(arq, (np.clip(som, -1, 1) * 32000).astype(np.int16), tts.sample_rate)


def narrar(cfg, texto, pasta, nome_arq="narracao.wav", falar=None):
    """Grava pasta/nome_arq e devolve o tempo de cada frase."""
    fs, guarda = frases(texto), pasta / "voz"
    guarda.mkdir(exist_ok=True)
    # cada frase fica guardada pelo que ela diz: mudar uma linha só regrava essa linha
    nome = lambda t: guarda / (hashlib.sha1("|".join(map(str, (cfg["local_modelo"], cfg["local_voz"], cfg["local_passos"], cfg["local_velocidade"], por_extenso(t)))).encode()).hexdigest()[:20] + ".wav")
    novas = [(nome(t), t) for t in dict.fromkeys(fs) if not nome(t).exists()]
    if novas:
        (falar or _falar)(cfg, novas)
    partes, linhas, t = [], [], 0.0
    for f in fs:
        taxa, som = _ler(nome(f))
        ativos = np.flatnonzero(np.abs(som) > 200)
        if not len(ativos):
            raise ErroModulo(f"voz: frase sem som ({f[:40]})")
        som = som[max(ativos[0] - taxa // 50, 0):ativos[-1] + taxa // 20]
        pausa, dur = np.zeros(int(cfg["pausa_s"] * taxa), np.int16), len(som) / taxa
        linhas.append({"texto": f, "ini": round(t, 3), "fim": round(t + dur, 3)})
        partes += [som, pausa]
        t += dur + len(pausa) / taxa
    _gravar(pasta / nome_arq, np.concatenate(partes), taxa)
    return {"arquivo": nome_arq, "duracao": linhas[-1]["fim"], "frases": linhas}
