"""3D da casa: cena escrita em GLSL, desenhada pela placa de vídeo num navegador já instalado, sem baixar programa.

    python -m src.tresd3d <cena> <saida.mp4|saida.png> [--t 0,2.4,3.9] [--dur 6 | --quadro 1.2] [--tam 1080x1920] [--passadas 12]

A cena fica em src/tresd/<cena>.glsl. --t são os segundos em que cada plano começa, para casar com a palavra dita.
O navegador abre sem janela, com perfil próprio e temporário: não toca no do Matheus. Nada sai do computador."""
import argparse
import json
import os
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .core.erros import ErroModulo

AQUI = Path(__file__).with_name("tresd")
NAVEGADORES = [Path(os.environ.get(v, "C:/")) / x for x in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe") for v in ("ProgramFiles(x86)", "ProgramFiles")]


def planos(cena):
    """Os nomes dos planos, na ordem, lidos da primeira linha da cena: "// planos: furo tampa corte"."""
    return (AQUI / f"{cena}.glsl").read_text(encoding="utf-8").split("\n", 1)[0].partition("planos:")[2].split()


def desenhar(cena, saida, t=(0,), dur=4.0, quadro=None, tam=(1080, 1920), passadas=12, fps=30, limite=900):
    saida = Path(saida).resolve(); glsl = AQUI / f"{cena}.glsl"
    if not glsl.is_file(): raise ErroModulo(f"a cena 3D {cena} não existe")
    nav = next((n for n in NAVEGADORES if n.is_file()), None)
    if not nav: raise ErroModulo("nenhum navegador instalado para desenhar o 3D")
    qs = [round(quadro * fps)] if quadro is not None else list(range(round(dur * fps)))
    cfg = {"tam": tam, "passadas": passadas, "fps": fps, "quadros": qs, "T": (list(t) + [1e6] * 12)[:12]}
    fim, erros, recebidos = threading.Event(), [], [0]
    base = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{tam[0]}x{tam[1]}", "-r", str(fps), "-i", "-", "-vf", "vflip"]
    ff = subprocess.Popen(base + (["-frames:v", "1", str(saida)] if quadro is not None else ["-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", str(saida)]), stdin=subprocess.PIPE)

    class S(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def _ok(self, b=b"", tipo="text/plain"):
            self.send_response(200); self.send_header("Content-Type", tipo + "; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

        def do_GET(self):
            arq = {"/": AQUI / "motor.html", "/base.glsl": AQUI / "base.glsl", "/cena.glsl": glsl}.get(self.path)
            if self.path == "/cfg": self._ok(json.dumps(cfg).encode(), "application/json")
            elif arq: self._ok(arq.read_bytes(), "text/html" if self.path == "/" else "text/plain")
            else: self.send_error(404)

        def do_POST(self):
            b = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            if self.path == "/quadro": ff.stdin.write(b); recebidos[0] += 1
            elif self.path == "/log":
                m = b.decode("utf-8", "replace"); print("  3D:", m[:1500], flush=True)
                if m.startswith("ERRO"): erros.append(m)
            self._ok()
            if self.path == "/fim": fim.set()

    srv = ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=srv.serve_forever, daemon=True).start(); ini = time.time()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        br = subprocess.Popen([str(nav), "--headless=new", f"--user-data-dir={perfil}", "--no-first-run", "--disable-extensions", "--disable-sync", "--disable-background-networking", "--ignore-gpu-blocklist", "--use-angle=d3d11", f"http://127.0.0.1:{srv.server_port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        ok = fim.wait(limite)
        subprocess.run(["taskkill", "/PID", str(br.pid), "/T", "/F"], capture_output=True)  # só o navegador que esta função abriu
        srv.shutdown(); ff.stdin.close(); ff.wait()
    if erros or not ok or recebidos[0] != len(qs): raise ErroModulo(f"3D parou: {recebidos[0]} de {len(qs)} quadros. {' '.join(erros)[:600]}")
    print(f"  3D: {len(qs)} quadro(s) em {time.time() - ini:.0f} s", flush=True)
    return saida


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("cena"); a.add_argument("saida"); a.add_argument("--t", default="0"); a.add_argument("--dur", type=float, default=4); a.add_argument("--quadro", type=float); a.add_argument("--tam", default="1080x1920"); a.add_argument("--passadas", type=int, default=12)
    x = a.parse_args(); desenhar(x.cena, x.saida, [float(v) for v in x.t.split(",")], x.dur, x.quadro, tuple(map(int, x.tam.split("x"))), x.passadas)
