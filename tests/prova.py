"""Vídeos de prova, um por modelo: python tests/prova.py [preparar] [modelo ...]

O "original" é sintético (formas e voz do Windows), para provar o padrão sem usar material de ninguém. Saída em saida/prova."""
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from src import pipeline, transcrever
from src.core import ff

BASE = RAIZ / "saida" / "prova"
FALA = ("Chat, eu falei que ia pagar a aposta. Mas eu não falei quando! <s/> Vocês estão rindo de quê? Isso aqui é coisa séria. "
        "<s/> Tá bom, tá bom. Eu perdi. Perdi feio, pode clipar. <s/> Agora ninguém mais aposta comigo, combinado? "
        "<s/> Olha a mensagem dele, ele quer dobrar a aposta. Eu não acredito nisso, gente. <s/> Quer saber? Eu topo. Dobra aí.")
VOZ = r"""
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoice('Microsoft Maria Desktop'); $s.Rate = 1; $s.SetOutputToWaveFile($args[0])
$b = New-Object System.Speech.Synthesis.PromptBuilder
foreach ($p in ([IO.File]::ReadAllText($args[1], [Text.Encoding]::UTF8) -split '<s/>')) { $b.AppendText($p); $b.AppendBreak([TimeSpan]::FromMilliseconds(1400)) }
$s.Speak($b); $s.Dispose()
"""


def original(arq):
    """Uma "live" de mentira: painel do streamer à esquerda e jogo à direita."""
    d = arq.parent
    (d / "fala.txt").write_text(FALA, encoding="utf-8")
    (d / "voz.ps1").write_text(VOZ, encoding="utf-8-sig")
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", d / "voz.ps1", d / "fala.wav", d / "fala.txt"], check=True)
    fonte = (RAIZ / "src" / "letras" / "Anton-Regular.ttf").relative_to(RAIZ).as_posix()
    rosto = ("drawbox=0:0:576:1080:0x3B2A6B:fill,drawbox=128:230:320:380:0xE8B48C:fill,drawbox=196:350:44:44:0x20153F:fill,drawbox=336:350:44:44:0x20153F:fill,"
             f"drawbox=218:490:140:40:0xA03048:fill,drawbox=60:640:456:440:0x5B46A8:fill,drawtext=fontfile={fonte}:text='STREAMER DE PROVA':fontsize=44:fontcolor=white:x=110:y=60")
    ff.ffmpeg(["-f", "lavfi", "-i", "testsrc2=s=1920x1080:r=30", "-i", d / "fala.wav", "-vf", rosto, "-af", "apad=pad_dur=40", "-t", "75", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", arq], cwd=RAIZ)


ROSTO, JOGO, SO_ROSTO = [0.0, 0.05, 0.3, 0.6], [0.3, 0.0, 0.7, 1.0], [0.0, 0.0, 0.3, 1.0]
N = lambda ini, texto, cartela="": {"inicio": ini, "narracao": texto, "cartela": cartela}
O = lambda ini, fim, rotulo="": {"inicio": ini, "fim": fim, "rotulo": rotulo}
PAUTAS = {
    "noticia": dict(gancho="A APOSTA QUE *VIROU ASSUNTO*", quadro={"cheio": SO_ROSTO}, capa="ELE TOPOU DE NOVO", fato_fonte="https://example.com/fato", trechos=[
        N(0, "Uma aposta simples virou o assunto da live. Ele perdeu na frente de todo mundo e, em vez de pagar, tentou ganhar tempo.", "A *APOSTA*"), O(0, 11),
        N(11, "O chat percebeu na hora. A conversa saiu do jogo e virou uma cobrança pública, com cada mensagem pedindo o mesmo: paga logo.", "A *COBRANÇA*"), O(13, 24),
        N(24, "Aqui muda tudo. Ele poderia encerrar o assunto pagando a dívida. Só que apareceu uma proposta nova, bem maior que a primeira."), O(28, 41),
        N(35, "O resultado é uma segunda aposta, agora valendo o dobro. Quem ganhou mesmo foi a live, que terminou com todo mundo esperando a próxima. Fica a lição para quem aposta ao vivo: o público esquece o placar, mas nunca esquece uma dívida. E ele ainda deve a primeira. Você pagaria essa aposta?", "O *DOBRO*")]),
    "frase": dict(pergunta="", cta="Segue: amanhã sai a aposta em dobro.", gancho="A FRASE QUE *ENTREGOU TUDO*", quadro={"foco": [{"em": 0, "x": 0.0}, {"em": 9, "x": 0.08}]}, capa="NÃO FALEI QUANDO", frase="Eu não falei quando", trechos=[
        N(0, "Quatro palavras resumem toda desculpa que você já ouviu na vida. E ele disse exatamente essas quatro, sem perceber o tamanho do problema."), O(0, 11),
        N(11, "Olha o truque. Ele não nega a dívida, porque negar seria mentira. Ele discute a data, e a data nunca foi combinada.", "NÃO NEGA, *ADIA*"), O(13, 24),
        N(24, "A gente faz isso o tempo todo. Vou começar a dieta, vou responder aquela mensagem, vou devolver o livro. Só faltou dizer quando."), O(28, 41),
        N(35, "Por isso a frase pega. Ela não é sobre aposta, é sobre qualquer promessa sem prazo. E promessa sem prazo é só uma vontade. Da próxima vez que alguém te disser que vai fazer, experimente perguntar o dia. A resposta conta mais que a promessa. Segue: amanhã sai a aposta em dobro.", "SEM PRAZO, *SEM PROMESSA*")]),
    "momento": dict(gancho="ELE FUGIU *DA APOSTA*??", quadro={"cima": ROSTO, "baixo": JOGO}, capa="CADÊ A APOSTA?", trechos=[
        N(0, "Todo mundo já prometeu pagar uma aposta e sumiu na hora. A graça aqui não é ele ter perdido. É o tempo que ele leva para admitir.", "A *APOSTA*"), O(0, 12),
        N(12, "Repare na ordem. Primeiro ele discute a data. Depois ele briga com o chat. Só então a verdade começa a escapar."), O(13, 24),
        N(24, "Esse é o ponto da virada. Quando ele diz que perdeu feio, o chat para de cobrar e começa a rir junto com ele.", "A *VIRADA*"),
        N(27, "E justamente quando a história parecia resolvida, chega a mensagem que ninguém esperava."), O(28, 41),
        N(35, "Para mim, ele já sabia que ia aceitar desde a primeira frase. Quem quer sair de uma aposta não fica discutindo prazo. Fecha o assunto e muda de jogo. Ele ficou, e ficar já era a resposta. Você pagaria essa aposta?", "ELE *JÁ SABIA*")]),
    "top": dict(gancho="3 JEITOS DE *PERDER*", quadro={"layout": "fundo"}, capa="QUAL É O PIOR?", criterio="coragem de quem perdeu", trechos=[
        N(0, "Dá para perder de três jeitos na mesma aposta. O critério deste ranking é um só: a coragem de quem perdeu. Do menor para o maior.", "3 JEITOS *DE PERDER*"), O(0, 6, "Negar a data"),
        N(6, "Terceiro lugar para a desculpa do prazo. Todo mundo faz, não custa nada e não convence ninguém. Coragem quase zero."), O(7, 13, "Encarar o chat"),
        N(13, "Em segundo, encarar quem está rindo. Ainda é defesa, mas já é olho no olho. Exige mais do que parece quando a sala inteira está contra você."), O(13.5, 24, "Admitir que perdeu feio"),
        N(24, "E o primeiro lugar é de quem admite. Sem desculpa, sem culpado, com todo mundo gravando. É por isso que esse pedaço é o que fica."),
        N(35, "Se a coragem é o critério, perder bem vale mais que ganhar mal. A próxima aposta já começa com respeito. E repare que ele nem precisou pagar para virar o jogo. Bastou parar de fugir. Da próxima vez que você perder em público, tente começar pelo primeiro lugar da lista. Você pagaria essa aposta?", "PERDER *BEM*")]),
    "comunidade": dict(gancho="O CHAT *NÃO PERDOOU*", quadro={"cima": ROSTO, "baixo": JOGO, "y_gancho": 1010, "y_contexto": 1010}, capa="CHAT CONTRA ELE", consentimento="Personagem sintético: não há pessoa real", trechos=[
        N(0, "O personagem principal desta live não estava na câmera. Estava digitando. O chat decidiu que a aposta ia ser paga, e não largou mais o assunto."),
        O(0, 12), N(12, "Quem assiste costuma ser plateia. Aqui a plateia virou juiz, e o dono da live precisou se explicar para quem estava ali só para se divertir.", "A PLATEIA *VIROU JUIZ*"), O(13, 24),
        N(24, "Então uma pessoa só muda o rumo da noite. Uma mensagem, uma proposta, e o assunto que estava morrendo volta com o dobro da força.", "UMA *MENSAGEM*"), O(28, 41),
        N(35, "É isso que uma live tem e um vídeo pronto não tem. Quem está do outro lado também escreve o final. E quase sempre escreve melhor, porque não tem nada a perder com a piada. Você pagaria essa aposta?")]),
    # INTERNACIONAL.md: peça própria em inglês, com voz licenciada, textos traduzidos e legenda .srt; o original sintético entra sem fala
    "ingles": dict(formato="momento", idioma="en", viaja="A lost bet on a live stream is understood anywhere", adaptada_de="2026-12-29-prova-momento", sem_fala=True,
                   resumo="A streamer loses a bet and takes his time to admit it", tese="Losing well is a choice", descricao="Proof video, made with synthetic footage.", hashtags=["proof", "test", "clip"],
                   pergunta="Would you pay that bet?", gancho="HE RAN FROM *THE BET*??", quadro={"cima": ROSTO, "baixo": JOGO}, capa="WHERE IS THE BET?", contexto=[{"em": 14, "texto": "Chat never forgives"}], trechos=[
        N(0, "Everybody has promised to pay a bet and then vanished. The fun here is not that he lost. It is how long he takes to admit it.", "THE *BET*"), O(0, 12),
        N(12, "Watch the order. First he argues about the date. Then he fights with chat. Only then the truth starts to slip out. Notice how every excuse sounds a little weaker than the one before it."), O(13, 24),
        N(24, "This is the turning point. When he says he lost badly, chat stops charging him and starts laughing with him.", "THE *TURN*"),
        N(27, "And right when the story seemed settled, the message nobody expected shows up."), O(28, 41),
        N(35, "To me, he knew he would accept from the very first line. Someone who wants out of a bet does not argue about deadlines. He closes the subject and changes the game as fast as he can. He stayed, and staying was the answer. Would you pay that bet?", "HE *KNEW IT*")]),
}


def pauta(formato):
    x = PAUTAS[formato]
    base = {"id": f"2026-12-29-prova-{formato}", "entrada": "Vídeo de prova", "resumo": f"Prova do modelo {formato}", "tese": "Perder bem é uma escolha", "criador": "prova",
            "formato": formato, "monetizacao": "recompensas", "legenda_revisada": True,
            "fontes": [{"arquivo": "fontes/original.mp4", "url": "https://example.com/original", "canal": "https://example.com/prova", "plataforma": "Prova"}],
            "contexto": [] if formato in ("top", "frase") else [{"em": 14, "texto": "O chat não perdoa"}], "zooms": [{"em": 9, "dura": 1.5, "escala": 1.2}],
            "legenda": "pautas/original.legenda.tsv",
            "pergunta": "Você pagaria essa aposta?", "descricao": "Vídeo de prova, com material sintético.", "hashtags": ["prova", "teste", "corte"]}
    return {**base, **{k: v for k, v in x.items() if k != "capa"}, "capa": {"em": 9, "texto": x["capa"]}}  # a data nova faz a prova passar pelas travas da auditoria de 28/12/2026


def preparar():
    for d in ("pautas", "fontes"):
        (BASE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(RAIZ / "templates", BASE / "templates", dirs_exist_ok=True)
    shutil.copy(RAIZ / "config.yaml", BASE)
    (BASE / "criadores.yaml").write_text(yaml.safe_dump({"criadores": {"prova": {
        "nome": "Prova", "arroba": "@prova", "canais": ["https://example.com/prova"], "politica": "permitida", "politica_fonte": "https://example.com/material-sintetico", "verificada_em": "2026-12-26"}}}), encoding="utf-8")
    if not (BASE / "fontes" / "original.mp4").exists():
        original(BASE / "fontes" / "original.mp4")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pedidos = sys.argv[1:] or ["preparar", *PAUTAS]
    if "preparar" in pedidos:
        preparar()
        leg = BASE / "pautas" / "original.legenda.tsv"
        if not leg.exists():  # o Whisper ouve o original uma vez só; "Chate" é o tipo de erro que a revisão corrige
            ps = transcrever.ouvir(pipeline.Projeto(BASE).cfg, [(BASE / "fontes" / "original.mp4", 0, 42)], BASE)
            print("ouvido:", " ".join(w["p"] for w in ps))
            leg.write_text("".join(f"{w['ini']:.2f}\t{w['fim']:.2f}\t{w['p'].replace('Chate', 'Chat')}\n" for w in ps), encoding="utf-8")
        pedidos.remove("preparar")
    proj = pipeline.Projeto(BASE)
    for f in pedidos:
        p = pauta(f)
        (BASE / "pautas" / f"{p['id']}.yaml").write_text(yaml.safe_dump(p, allow_unicode=True), encoding="utf-8")
        video, ficha = pipeline.produzir(proj, p["id"])
        print(f, "|", video.name, ficha["duracao_s"], "s | nossa voz", ficha["narracao_s"], "s |", ficha["lufs"], "LUFS |", ficha["pico_db"], "dB |", ficha["gate_direitos"])
