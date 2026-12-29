"""Transcreve só os trechos da pauta, com tempo por palavra (Whisper, nesta máquina)."""
import functools
import wave

import numpy as np

from .core import ff
from .core.erros import ErroModulo


@functools.lru_cache(1)
def _modelo(nome):
    from faster_whisper import WhisperModel
    return WhisperModel(nome, device="cpu", compute_type="int8")


def ouvir(cfg, itens, pasta, lingua="pt"):
    """itens: [(arquivo, ini, fim)]. Devolve palavras no tempo do arquivo original."""
    try:
        modelo = _modelo(cfg["transcricao"]["modelo"])
    except Exception as e:
        raise ErroModulo(f"o Whisper não carregou: {type(e).__name__}: {str(e)[:200]}") from e
    saida = []
    for arq, ini, fim in itens:
        ff.ffmpeg(["-ss", ini, "-t", fim - ini, "-i", arq, "-vn", "-ac", "1", "-ar", "16000", pasta / "ouvir.wav"])
        with wave.open(str(pasta / "ouvir.wav")) as w:
            som = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        partes, _ = modelo.transcribe(som, language=lingua, word_timestamps=True, vad_filter=True, condition_on_previous_text=False)
        saida += [{"p": w.word.strip(), "ini": ini + w.start, "fim": ini + w.end} for s in partes for w in s.words if w.word.strip()]
    return saida
