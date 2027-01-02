"""Base do 3D sem ligar a placa: cabeçalho, fotos, assinatura, cor do arquivo e nomes que não podem bater com os das cenas."""
import io
import re
import subprocess
import urllib.request

import pytest

from src import tresd3d
from src.core.erros import ErroModulo
from src.core.ff import ferramenta

TEX = tresd3d.AQUI / "tex"
CENAS = sorted(p.stem for p in tresd3d.AQUI.glob("*.glsl") if p.stem != "base")


def cena(tmp_path, topo): p = tmp_path / "x.glsl"; p.write_text(f"// planos: a b\n{topo}\nint pl(){{return 0;}}\n", encoding="utf-8"); return str(p)


def test_cabecalho(tmp_path):
    c = cena(tmp_path, "// texturas: rocha.jpg copa.jpg\n// ambiente: tarde.jpg"); tex, amb = tresd3d.fotos(c)
    assert tresd3d.planos(c) == ["a", "b"] and [t.name for t in tex] == ["rocha.jpg", "copa.jpg"] and amb.name == "tarde.jpg"
    assert tresd3d.fotos(cena(tmp_path, "// só um comentário")) == ([], None)


@pytest.mark.parametrize("topo", ["// texturas: nao-existe.jpg", "// texturas: ../base.glsl", "// ambiente: a.jpg b.jpg", "// texturas: rocha.jpg rocha.jpg rocha.jpg rocha.jpg rocha.jpg"])
def test_cabecalho_errado(tmp_path, topo):
    with pytest.raises(ErroModulo): tresd3d.fotos(cena(tmp_path, topo))


def test_toda_foto_tem_licenca():
    l = (TEX / "LEIA.md").read_text(encoding="utf-8"); fs = {p.name for p in TEX.iterdir()} - {"LEIA.md"}
    linhas = {m[1]: m[0] for m in re.finditer(r"^\| (\S+\.jpg) \|.*$", l, re.M)}
    assert set(linhas) == fs and all("https://" in x and ("CC0" in x or "Domínio público" in x) for x in linhas.values())
    assert sum(p.stat().st_size for p in TEX.iterdir()) < 6e6


def test_assinatura_muda_com_tudo(tmp_path, monkeypatch):
    for a in ("base.glsl", "motor.html"): (tmp_path / a).write_bytes((tresd3d.AQUI / a).read_bytes())
    (tmp_path / "tex").mkdir()
    for f in ("rocha.jpg", "tarde.jpg", "metal.jpg"): (tmp_path / "tex" / f).write_bytes(f.encode())
    monkeypatch.setattr(tresd3d, "AQUI", tmp_path); c = cena(tmp_path, "// texturas: rocha.jpg\n// ambiente: tarde.jpg"); vistas = {tresd3d.assinatura(c)}
    assert isinstance(tresd3d.assinatura(c), bytes) and tresd3d.assinatura(c) in vistas
    (tmp_path / "tex" / "metal.jpg").write_bytes(b"outra"); assert tresd3d.assinatura(c) in vistas  # foto que a cena não usa não refaz o clipe
    for n, a in enumerate(("base.glsl", "motor.html", "x.glsl", "tex/rocha.jpg", "tex/tarde.jpg"), 2):
        with open(tmp_path / a, "ab") as f: f.write(b"\n")
        vistas.add(tresd3d.assinatura(c)); assert len(vistas) == n, a


@pytest.mark.parametrize("c", CENAS)
def test_cena_nao_repete_nome_da_base(c):
    """Função ou constante com o mesmo nome nos dois lados não compila."""
    base = (tresd3d.AQUI / "base.glsl").read_text(encoding="utf-8"); glsl = (tresd3d.AQUI / f"{c}.glsl").read_text(encoding="utf-8")
    tipos = r"^(?:const )?(?:float|int|vec[234]|mat[234]|bool|Mat|Cam)\s+(\w+)\s*"
    da_base = set(re.findall(tipos + r"\([^;]*\)\s*\{", base, re.M)) | {"D", "P", "H", "J", "R", "T", "t", "X0", "X1", "X2", "X3", "AMB", "PX", "NO"}
    assert not (set(re.findall(tipos + r"(?:\([^;]*\)\s*\{|=)", glsl, re.M)) & da_base) and tresd3d.fotos(c)


def test_cor_gravada_em_bt709(tmp_path):
    """Cor forte vai e volta pela tabela de vídeo HD: antes desviava uns 10 pontos."""
    v = tmp_path / "c.mp4"; cor = bytes([200, 90, 100, 255]) * (64 * 64)
    subprocess.run([ferramenta("ffmpeg"), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "64x64", "-r", "30", "-i", "-", *tresd3d.BT709, "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(v)], input=cor * 3, check=True)
    r = subprocess.run([ferramenta("ffprobe"), "-v", "error", "-show_entries", "stream=color_space,color_primaries,color_transfer,color_range", "-of", "csv=p=0", str(v)], capture_output=True, text=True, check=True).stdout
    assert r.count("bt709") == 3 and "tv" in r
    b = subprocess.run([ferramenta("ffmpeg"), "-v", "error", "-i", str(v), "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    assert max(abs(x - y) for x, y in zip(b[:3], (200, 90, 100))) <= 3


def test_gravacao_que_falha_reprova(tmp_path, monkeypatch):
    """O ffmpeg cair não pode passar por vídeo pronto: aqui o navegador é falso, entrega o quadro e termina."""
    class Falso:
        pid, stdin = 0, io.BytesIO()
        def __init__(self, a, **k):
            if a[-1].startswith("http"): urllib.request.urlopen(a[-1] + "quadro", b"x").read(); urllib.request.urlopen(a[-1] + "fim", b"").read()
        def wait(self): return 1
    monkeypatch.setattr(tresd3d, "NAVEGADORES", [tresd3d.Path(__file__)]); monkeypatch.setattr(tresd3d, "ferramenta", lambda n: n)
    monkeypatch.setattr(tresd3d.subprocess, "Popen", Falso); monkeypatch.setattr(tresd3d.subprocess, "run", lambda *a, **k: None)
    with pytest.raises(ErroModulo, match="1 de 1 quadros, ffmpeg saiu com 1"): tresd3d.desenhar("caneta", tmp_path / "a.png", quadro=0)


def test_marcas_demais(tmp_path):
    with pytest.raises(ErroModulo, match="8 marcas"): tresd3d.desenhar("caneta", tmp_path / "a.mp4", marcas=range(9))
