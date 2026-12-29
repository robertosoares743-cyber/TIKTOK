# Corte Secreto (TikTok @cortesecreto.br)

Pega um momento de uma live ou episódio original e monta um vídeo vertical contado e comentado por nós, com o trecho original como prova. As regras vêm de [MONETIZACAO.md](MONETIZACAO.md), [EDICAO.md](EDICAO.md), [AUDITORIA_VIDEOS.md](AUDITORIA_VIDEOS.md) e [CLAUDE.md](CLAUDE.md); os temas, de [MESTRE.md](MESTRE.md).

## Instalar

Precisa de Python 3.12 e FFmpeg.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

A voz é a Piper `pt_BR-faber-medium`: baixe uma vez com `python -m piper_tts.download_voices pt_BR-faber-medium --data-dir vozes` (63 MB; o arquivo não vai para o Git). Na primeira vez o Whisper baixa o modelo dele, cerca de 1,6 GB. Tudo roda na máquina, sem chave nem custo.

## Fazer um vídeo

1. Coloque o arquivo da live ou do episódio original em `fontes/`.
2. `python main.py momentos fontes/live.mp4` mostra os pontos de grito, risada e reação.
3. `python main.py nova 2026-12-27-assunto` cria a pauta. Preencha `pautas/2026-12-27-assunto.yaml`.
4. `python main.py transcrever ID` escreve a legenda da fala original. Corrija nomes e gírias e marque `legenda_revisada: true`.
5. `python main.py conferir ID` roda as travas sem gerar vídeo.
6. `python main.py produzir ID` gera em `saida/revisao` o vídeo, a capa, uma folha de quadros e a ficha `.json`.
7. `python main.py aprovar ID --por NOME` leva para `saida/aprovados`. Se o vídeo ou o texto mudar depois, a aprovação cai.

Nenhum comando publica. A postagem é feita no TikTok, seguindo a lista `ao_postar` da ficha.

## Modelos

`noticia`, `frase`, `momento`, `top` e `comunidade`, em [templates/formatos.yaml](templates/formatos.yaml).

## O que reprova um vídeo

- Criador sem política de cortes confirmada em [criadores.yaml](criadores.yaml), ou fonte que não é o canal oficial dele.
- Menos de 61 s ou mais de 120 s, menos de 40% de narração nossa, trecho original com mais de 25 s seguidos.
- Falta de tese, de pergunta final ou de narração nossa abrindo e fechando.
- Roteiro, abertura ou estrutura repetidos de um vídeo já aprovado.
- Isca enganosa, dado pessoal, acusação sem link, legenda sem revisão, falta de crédito.
- Resolução, volume ou pico de som fora do padrão.

Os números 40%, 25 s e a medida de repetição são nossos: o TikTok não publica um limite. Ficam em [config.yaml](config.yaml).

## Testes

```powershell
.venv\Scripts\python -m pytest -q
.venv\Scripts\python tests\prova.py
```

O segundo gera um vídeo de prova por modelo em `saida/prova`, com material sintético.
