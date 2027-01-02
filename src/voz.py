"""Narração frase a frase, o que dá o tempo da legenda. Voz padrão: Piper pt_BR-faber-medium (VOZES_IA.md, decisão de 28/12/2026)."""
import functools
import hashlib
import re
import wave
from pathlib import Path

import numpy as np

from .core.erros import ErroModulo
from .core.fala import por_extenso

RAIZ = Path(__file__).resolve().parents[1]
TETO = 32000  # pico mais alto de qualquer frase: folga para os 16 bits nunca estourarem
PIPER_DB = 6.5  # o Piper sem ajuste fala baixo; este ganho, igual em toda frase, devolve a distância para a fala do criador e para os efeitos
FORA_DA_CHAVE = ("pausa_s", "pausas_s", "idiomas", "conferir", "entendido_min", "licenca")  # mudar isto não muda o som da frase


def frases(texto):
    partes = re.split(r"(?<=[.!?…])\s+(?=[A-ZÀ-Ú0-9\"“])", re.sub(r"\s+", " ", texto).strip())
    return [p for p in partes if p]


def _gravar(arq, som, taxa):
    with wave.open(str(arq), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(taxa)
        w.writeframes(som.tobytes())


def _limitar(som, taxa):
    """Só o pico que passa do teto baixa, com a descida e a volta em 3 ms: sem corte seco nem chiado."""
    som = np.asarray(som, dtype=np.float64)
    g = np.minimum(1, TETO / np.maximum(np.abs(som), 1))
    if g.min(initial=1) < 1:
        j = max(taxa // 300, 1)
        menor = np.lib.stride_tricks.sliding_window_view(np.pad(g, 2 * j, mode="edge"), 2 * j + 1).min(1)
        som = som * np.convolve(menor, np.ones(2 * j + 1) / (2 * j + 1), "valid")
    return np.clip(np.round(som), -TETO, TETO).astype(np.int16)


def _ler(arq):
    with wave.open(str(arq)) as w:
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)


@functools.lru_cache(1)
def _modelo(nome, voz):
    from supertonic import TTS
    tts = TTS(model=nome, intra_op_num_threads=3)
    return tts, tts.get_voice_style(voz)


def do_idioma(cfg, idioma):
    """A voz do idioma da pauta: voz.idiomas.<idioma> troca só o que muda (INTERNACIONAL.md)."""
    if idioma == "pt-BR":
        return cfg
    if idioma not in (cfg.get("idiomas") or {}):
        raise ErroModulo(f"não há voz configurada para o idioma {idioma}; veja voz.idiomas em config.yaml")
    return {**cfg, "lingua": idioma, **cfg["idiomas"][idioma]}


def dizer(cfg, texto):
    """Número por extenso só em português: é onde a voz local tropeça."""
    return por_extenso(texto) if str(cfg.get("lingua") or "pt").startswith("pt") else texto


@functools.lru_cache(2)
def _piper(modelo):
    from piper_tts import PiperVoice
    arq = Path(modelo) if Path(modelo).is_absolute() else RAIZ / modelo
    if not arq.is_file():
        raise ErroModulo(f"falta o arquivo da voz {modelo}; baixe com: python -m piper_tts.download_voices {arq.name.removesuffix('.onnx')} --data-dir {arq.parent.name}")
    return PiperVoice.load(str(arq))


def _falar_piper(cfg, itens):
    from piper_tts import SynthesisConfig
    voz = _piper(cfg["piper_modelo"])
    base, r = float(cfg.get("piper_velocidade") or 1), cfg.get("ritmo")
    for arq, texto in itens:
        # sem normalize_audio o Piper não estica cada frase até o pico: um estalo de consoante decidia o volume da frase inteira
        jeito = SynthesisConfig(normalize_audio=False, length_scale=1 / (base * (r["curta" if len(texto.split()) <= r["palavras"] else "longa"] if r else 1)))
        taxa, som = voz.config.sample_rate, np.concatenate([c.audio_float_array for c in voz.synthesize(dizer(cfg, texto), jeito)])
        _gravar(arq, _limitar(som * 32767 * 10 ** (PIPER_DB / 20), taxa), taxa)


def _falar(cfg, itens):
    """Roda nesta máquina, sem chave nem custo."""
    if cfg.get("motor") == "piper":
        try:
            return _falar_piper(cfg, itens)
        except ErroModulo:
            raise
        except Exception as e:
            raise ErroModulo(f"a voz Piper não carregou: {type(e).__name__}: {str(e)[:200]}") from e
    try:
        tts, estilo = _modelo(cfg["local_modelo"], cfg["local_voz"])
    except Exception as e:
        raise ErroModulo(f"a voz local não carregou: {type(e).__name__}: {str(e)[:200]}") from e
    for arq, texto in itens:
        som, _ = tts.synthesize(dizer(cfg, texto), voice_style=estilo, lang="pt", total_steps=cfg["local_passos"], speed=cfg["local_velocidade"])
        som = np.asarray(som, dtype=np.float32).ravel()
        _gravar(arq, (np.clip(som, -1, 1) * 32000).astype(np.int16), tts.sample_rate)


def _por_frase(nome, valores, quantas):
    """{índice da frase: valor}. Índice que não existe é erro de quem pediu, e calado viraria pausa no lugar errado."""
    d = {int(k): float(v) for k, v in (valores or {}).items()}
    if fora := [k for k in d if not 0 <= k < quantas]:
        raise ErroModulo(f"{nome}: a fala tem {quantas} frases e não existe a de índice {fora[0]}")
    return d


def narrar(cfg, texto, pasta, nome_arq="narracao.wav", falar=None, pausas=None, ganhos=None):
    """Grava pasta/nome_arq e devolve o tempo de cada frase.

    pausas: {índice da frase: segundos de silêncio depois dela}, no lugar da pausa do sinal. ganhos: {índice: dB a mais ou a menos}."""
    fs, guarda = frases(texto), pasta / "voz"
    guarda.mkdir(exist_ok=True)
    # cada frase fica guardada pelo que ela diz: mudar uma linha só regrava essa linha
    chave = "|".join(f"{k}={cfg[k]}" for k in sorted(cfg) if k not in FORA_DA_CHAVE) + (f"|normalize_audio=False|{PIPER_DB} dB" if cfg.get("motor") == "piper" else "")
    pausas, ganhos = _por_frase("pausas", pausas, len(fs)), _por_frase("ganhos", ganhos, len(fs))
    if any(x < 0 for x in pausas.values()):
        raise ErroModulo("pausas: o silêncio não pode ser negativo")
    nome = lambda t: guarda / (hashlib.sha1(f"{chave}|{dizer(cfg, t)}".encode()).hexdigest()[:20] + ".wav")
    novas = [(nome(t), t) for t in dict.fromkeys(fs) if not nome(t).exists()]
    if novas:
        (falar or _falar)(cfg, novas)
    partes, linhas, t = [], [], 0.0
    for n, f in enumerate(fs):
        taxa, som = _ler(nome(f))
        ativos = np.flatnonzero(np.abs(som) > 200)
        if not len(ativos):
            raise ErroModulo(f"voz: frase sem som ({f[:40]})")
        som = som[max(ativos[0] - taxa // 50, 0):ativos[-1] + taxa // 20]
        pausa, dur = np.zeros(int(pausas.get(n, (cfg.get("pausas_s") or {}).get(f.strip()[-1], cfg["pausa_s"])) * taxa), np.int16), len(som) / taxa
        linhas.append({"texto": f, "ini": round(t, 3), "fim": round(t + dur, 3)})
        if n in ganhos:
            som = _limitar(som * 10 ** (ganhos[n] / 20), taxa)
        partes += [som, pausa]
        t += dur + len(pausa) / taxa
    _gravar(pasta / nome_arq, np.concatenate(partes), taxa)
    return {"arquivo": nome_arq, "duracao": linhas[-1]["fim"], "frases": linhas}
