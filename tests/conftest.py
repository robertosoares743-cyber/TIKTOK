import shutil
import sys
import wave
from pathlib import Path

import numpy as np
import pytest
import yaml

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from src.pipeline import Projeto

VID = "2026-12-26-prova-teste"
CRIADOR = {"nome": "Criador de Teste", "arroba": "@teste", "canais": ["https://kick.com/teste"], "politica": "permitida",
           "politica_fonte": "https://kick.com/teste/sobre", "verificada_em": "2026-12-26"}


def pauta_boa(**muda):
    p = {"id": VID, "resumo": "Ele perde a aposta e ri", "tese": "Ele já sabia que ia perder", "criador": "teste", "formato": "momento", "monetizacao": "recompensas",
         "fontes": [{"arquivo": "fontes/live.mp4", "url": "https://kick.com/teste/videos/1", "canal": "https://kick.com/teste", "plataforma": "Kick"}],
         "trechos": [{"inicio": 0, "narracao": "Ele apostou tudo na frente do chat.", "cartela": "A *APOSTA*"}, {"inicio": 2, "fim": 6},
                     {"inicio": 6, "narracao": "Repare na cara dele antes da resposta."}, {"inicio": 7, "fim": 10},
                     {"inicio": 10, "narracao": "Para mim ele já sabia de tudo.", "cartela": "ELE JÁ SABIA"}],
         "quadro": {"layout": "cheia"}, "gancho": "ELE PERDEU *A APOSTA*", "pergunta": "Você pagaria essa aposta?", "capa": {"em": 3, "texto": "E AGORA?"},
         "zooms": [{"em": 4, "dura": 1, "escala": 1.2}], "legenda_revisada": True, "descricao": "Ele não esperava por essa.", "hashtags": ["teste", "live", "aposta"]}
    return {**p, **muda}


def voz_falsa(cfg, itens):
    """Um tom por frase, para testar a montagem sem baixar o modelo."""
    for arq, texto in itens:
        t = np.arange(int(44100 * max(1.5, len(texto) * .06))) / 44100
        with wave.open(str(arq), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
            w.writeframes((np.sin(2 * np.pi * 220 * t) * (.55 + .45 * np.sin(2 * np.pi * 3 * t)) * 12000).astype(np.int16).tobytes())


@pytest.fixture
def proj(tmp_path):
    for d in ("pautas", "fontes"):
        (tmp_path / d).mkdir()
    shutil.copytree(RAIZ / "templates", tmp_path / "templates")
    shutil.copy(RAIZ / "config.yaml", tmp_path)
    (tmp_path / "criadores.yaml").write_text(yaml.safe_dump({"criadores": {"teste": CRIADOR}}), encoding="utf-8")
    p = Projeto(tmp_path)
    p.cfg["voz"]["conferir"] = False  # a voz de teste é um tom: não há o que ouvir de volta
    return p


@pytest.fixture
def gravar(proj):
    def f(**muda):
        p = pauta_boa(**muda)
        (proj.raiz / "pautas" / f"{p['id']}.yaml").write_text(yaml.safe_dump(p, allow_unicode=True), encoding="utf-8")
        return proj.pauta(p["id"])
    return f
