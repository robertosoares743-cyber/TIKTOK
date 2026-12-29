"""Corte Secreto: python main.py nova | momentos | transcrever | conferir | produzir | aprovar | status | registro"""
import argparse
import sys
from pathlib import Path


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Cortes verticais para o TikTok, com trava de direitos e de monetização")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("momentos", help="acha na live os pontos de grito, risada e reação").add_argument("arquivo")
    for nome, ajuda in (("nova", "cria pautas/ID.yaml a partir do modelo"), ("transcrever", "escreve a legenda palavra a palavra para revisão"),
                        ("conferir", "roda as travas sem gerar vídeo"), ("produzir", "gera o vídeo em saida/revisao; nunca publica"),
                        ("aprovar", "leva para saida/aprovados o vídeo que uma pessoa viu")):
        p = sub.add_parser(nome, help=ajuda)
        p.add_argument("id")
        if nome == "aprovar":
            p.add_argument("--por", default="", help="nome de quem viu o vídeo e confirma os itens")
    sub.add_parser("status", help="situação de cada criador e pauta")
    sub.add_parser("registro", help="atualiza registro/videos.csv e METRICAS.md: um registro por vídeo publicado")
    a = ap.parse_args(argv)

    from src import momentos, pipeline
    from src.core.erros import ErroModulo, GateReprovado
    from src.core.legenda import tempo_txt

    try:
        proj = pipeline.Projeto()
        if a.cmd == "nova":
            proj.validar(a.id)
            novo = proj.raiz / "pautas" / f"{a.id}.yaml"
            if novo.exists():
                raise ErroModulo(f"{novo.name} já existe")
            novo.write_text((proj.raiz / "templates" / "pauta.yaml").read_text(encoding="utf-8").replace("id: ID", f"id: {a.id}", 1), encoding="utf-8")
            print(f"Pauta criada: pautas/{novo.name}")
        elif a.cmd == "momentos":
            achados = momentos.achar(proj.cfg, Path(a.arquivo))
            for m in achados:
                print(f"{tempo_txt(m['ini'])} a {tempo_txt(m['fim'])} | pico em {tempo_txt(m['pico'])} | {m['salto_db']} dB acima do normal")
            if not achados:
                print("Nenhum pico de som claro neste arquivo.")
        elif a.cmd == "transcrever":
            arq, texto = pipeline.transcrever(proj, a.id)
            print(f"Revise pautas/{arq.name}:\n{texto}")
        elif a.cmd == "conferir":
            pipeline.conferir(proj, a.id)
            print("Passou nas travas. Pode produzir.")
        elif a.cmd == "produzir":
            video, f = pipeline.produzir(proj, a.id)
            print(f"EM REVISÃO: saida/revisao/{video.name}\n{f['duracao_s']} s, {f['cortes']} pedaços, {f['lufs']} LUFS\n\n{f['descricao']}")
            print("\n".join(f"AO POSTAR: {x}" for x in f["ao_postar"]))
        elif a.cmd == "aprovar":
            if not a.por:
                print("Veja o vídeo e confirme cada item:")
                print("\n".join(f"- {x}" for x in proj.cfg["direitos"]["confirmar"]))
                c = proj.criadores.get(proj.pauta(a.id)["criador"]) or {}
                if c.get("condicoes"):
                    print(f"- Condições de {c['nome']}: {c['condicoes']}")
                print(f"\nSe tudo confere: python main.py aprovar {a.id} --por SEU_NOME")
                return 1
            print(f"Aprovado: saida/aprovados/{pipeline.aprovar(proj, a.id, a.por)[0].name}")
        elif a.cmd == "registro":
            from src import registro
            linhas = registro.montar(proj.raiz)
            print(f"{len(linhas)} vídeos em registro/videos.csv; resumo em METRICAS.md")
        else:
            for n, c in proj.criadores.items():
                camp = c.get("campeonato")
                print(f"criador {n}: {c['politica']}" + (f", campeonato até {camp['ate']}, {'inscrito' if camp['inscrito'] else 'falta inscrição'}" if camp else ""))
            print("\n".join(f"{v} | {s}" for v, s in pipeline.situacao(proj)) or "Nenhuma pauta ainda.")
    except GateReprovado as e:
        print("REPROVADO:\n" + "\n".join(f"- {m}" for m in e.motivos))
        return 1
    except ErroModulo as e:
        print(f"PARADO: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
