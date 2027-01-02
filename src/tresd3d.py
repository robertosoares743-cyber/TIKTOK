"""3D da casa: cena escrita em GLSL, desenhada pela placa de vídeo num navegador já instalado, sem baixar programa.

    python -m src.tresd3d <cena> <saida.mp4|saida.png> [--t 0,2.4,3.9] [--dur 6 | --quadro 1.2] [--tam 1080x1920] [--passadas 20] [--marcas 1.2,2.05]

A cena fica em src/tresd/<cena>.glsl (ou é um caminho .glsl). --t são os segundos em que cada plano começa; --marcas, os segundos das palavras que a
cena espera, contados do começo do plano. No cabeçalho: "// texturas: rocha.jpg copa.jpg" (até 4) e "// ambiente: tarde.jpg", de src/tresd/tex/.
O navegador abre sem janela, com perfil próprio e temporário: não toca no do Matheus. Nada sai do computador."""
import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .core.erros import ErroModulo
from .core.ff import ferramenta

AQUI = Path(__file__).with_name("tresd")
NAVEGADORES = [Path(os.environ.get(v, "C:/")) / x for x in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe") for v in ("ProgramFiles(x86)", "ProgramFiles")]

AJUSTE = {"lago": "#define VEU (pl()==2?1.:0.)"}  # cena já publicada que dependia do véu de luz antigo: sem ele, a parede do poço some no plano escuro
BT709 = ["-vf", "vflip,scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


def arquivo(cena): return Path(cena) if str(cena).endswith(".glsl") else AQUI / f"{cena}.glsl"


def planos(cena):
    """Os nomes dos planos, na ordem, lidos da primeira linha da cena: "// planos: furo tampa corte"."""
    return arquivo(cena).read_text(encoding="utf-8").split("\n", 1)[0].partition("planos:")[2].split()


def fotos(cena):
    """As texturas e o ambiente que a cena pede nos comentários do topo: ([caminhos], caminho ou None)."""
    tex, amb = [], []
    for l in arquivo(cena).read_text(encoding="utf-8").splitlines():
        if not l.startswith("//"): break
        if l.startswith("// texturas:"): tex = l.partition(":")[2].split()
        elif l.startswith("// ambiente:"): amb = l.partition(":")[2].split()
    if len(tex) > 4 or len(amb) > 1: raise ErroModulo(f"a cena 3D {cena} pede fotos demais: até 4 texturas e 1 ambiente")
    for n in tex + amb:
        if Path(n).name != n or not (AQUI / "tex" / n).is_file(): raise ErroModulo(f"a cena 3D {cena} pede a foto {n}, que não está em src/tresd/tex")
    return [AQUI / "tex" / n for n in tex], AQUI / "tex" / amb[0] if amb else None


def assinatura(cena):
    """Resumo de tudo de que o desenho depende: muda uma cor, a base, o motor, a gravação ou uma foto, muda a assinatura e o clipe guardado não serve mais."""
    tex, amb = fotos(cena); h = hashlib.sha256()
    for a in [arquivo(cena), AQUI / "base.glsl", AQUI / "motor.html", Path(__file__), *tex, *([amb] if amb else [])]: b = a.read_bytes(); h.update(f"{a.name}:{len(b)}:".encode() + b)
    return h.digest()


def desenhar(cena, saida, t=(0,), dur=4.0, quadro=None, tam=(1080, 1920), passadas=20, fps=30, limite=900, marcas=()):
    saida = Path(saida).resolve(); glsl = arquivo(cena)
    if not glsl.is_file(): raise ErroModulo(f"a cena 3D {cena} não existe")
    nav = next((n for n in NAVEGADORES if n.is_file()), None)
    if not nav: raise ErroModulo("nenhum navegador instalado para desenhar o 3D")
    qs = [round(quadro * fps)] if quadro is not None else list(range(round(dur * fps)))
    if len(marcas) > 8: raise ErroModulo("a cena 3D aceita até 8 marcas")
    tex, amb = fotos(cena)
    cfg = {"tam": tam, "passadas": passadas, "fps": fps, "quadros": qs, "T": (list(t) + [1e6] * 12)[:12], "D": dur, "P": [1e6 if m is None else m for m in marcas] + [1e6] * (8 - len(marcas)), "texturas": len(tex), "ambiente": bool(amb), "ajuste": f"#define SO {len(t) - 1}\n" * (not any(t)) + AJUSTE.get(str(cena), "")}  # um plano só: compila bem mais depressa nas cenas que leem SO
    fim, erros, recebidos, hora = threading.Event(), [], [0], []
    base = [ferramenta("ffmpeg"), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{tam[0]}x{tam[1]}", "-r", str(fps), "-i", "-"]
    ff = subprocess.Popen(base + (["-vf", "vflip", "-frames:v", "1", str(saida)] if quadro is not None else BT709 + ["-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", str(saida)]), stdin=subprocess.PIPE)

    class S(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def _ok(self, b=b"", tipo="text/plain"):
            self.send_response(200); self.send_header("Content-Type", tipo + "; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

        def do_GET(self):
            arq = {"/": AQUI / "motor.html", "/base.glsl": AQUI / "base.glsl", "/cena.glsl": glsl, "/ambiente": amb, **{f"/tex/{i}": x for i, x in enumerate(tex)}}.get(self.path)
            if self.path == "/cfg": self._ok(json.dumps(cfg).encode(), "application/json")
            elif arq: self._ok(arq.read_bytes(), {".html": "text/html", ".jpg": "image/jpeg", ".png": "image/png"}.get(arq.suffix, "text/plain"))
            else: self.send_error(404)

        def do_POST(self):
            b = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            if self.path == "/quadro":
                try: ff.stdin.write(b); recebidos[0] += 1; hora.append(time.time())
                except OSError: self.send_error(500); return
            elif self.path == "/log":
                m = b.decode("utf-8", "replace"); print("  3D:", m[:1500], flush=True)
                if m.startswith("ERRO"): erros.append(m)
            self._ok()
            if self.path == "/fim": fim.set()

    srv = ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=srv.serve_forever, daemon=True).start(); ini = time.time()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        br = subprocess.Popen([str(nav), "--headless=new", f"--user-data-dir={perfil}", "--no-first-run", "--disable-extensions", "--disable-sync", "--disable-background-networking", "--ignore-gpu-blocklist", "--use-angle=d3d11", f"http://127.0.0.1:{srv.server_port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        ok = False
        try: ok = fim.wait(limite)
        finally:
            subprocess.run(["taskkill", "/PID", str(br.pid), "/T", "/F"], capture_output=True)  # só o navegador que esta função abriu
            srv.shutdown(); srv.server_close()
            try: ff.stdin.close()
            except OSError: pass
            cod = ff.wait()
    if erros or not ok or cod or recebidos[0] != len(qs): raise ErroModulo(f"3D parou: {recebidos[0]} de {len(qs)} quadros, ffmpeg saiu com {cod}. {' '.join(erros)[:600]}")
    print(f"  3D: {len(qs)} quadro(s) em {time.time() - ini:.0f} s" + (f", {(hora[-1] - hora[0]) / (len(hora) - 1):.2f} s por quadro" if len(hora) > 1 else ""), flush=True)
    return saida


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("cena"); a.add_argument("saida"); a.add_argument("--t", default="0"); a.add_argument("--dur", type=float, default=4); a.add_argument("--quadro", type=float); a.add_argument("--tam", default="1080x1920"); a.add_argument("--passadas", type=int, default=20); a.add_argument("--marcas", default="")
    x = a.parse_args(); desenhar(x.cena, x.saida, [float(v) for v in x.t.split(",")], x.dur, x.quadro, tuple(map(int, x.tam.split("x"))), x.passadas, marcas=[float(v) for v in x.marcas.split(",") if v])
