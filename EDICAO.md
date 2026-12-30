# EDICAO.md — Manual de edição do zero (TikTok)

> Escrito pelo Mestre em 2026-12-26, a pedido do Matheus. Este é o manual que o
> Claude Code segue para CRIAR cada vídeo, do material bruto ao arquivo final.
> Leia inteiro antes de editar o primeiro vídeo. Em caso de conflito com uma
> entrada do `MESTRE.md`, vale a entrada mais recente; em caso de conflito com
> a trava de direitos do `CLAUDE.md`, vale a trava.
>
> **Correção de monetização (2026-12-26):** o `MONETIZACAO.md` prevalece sobre
> este manual. Onde aqui diz 20-60s e áudio original protagonista sem condução
> nossa, vale o formato monetizável: 61-120s, narração/comentário nosso
> conduzindo, trecho original como evidência. Formatação, legenda, ritmo,
> zonas seguras, identidade e checklist deste manual continuam valendo.

## 0. Princípios (não negociáveis)

1. **Um momento, um vídeo.** Se você não consegue resumir o vídeo em uma frase
   ("ele perde pra própria risada quando..."), o momento está errado.
2. **Os 2 primeiros segundos decidem.** Gancho visual + texto de situação
   antes de qualquer contexto. Nada de abertura, logo animado ou "fala galera".
3. **Personagem > jogo.** Rosto e reação grandes; gameplay é cenário.
4. **Edição própria sempre.** Seleção, ritmo, legenda, contexto e identidade
   são nossos. Material vem da live/episódio ORIGINAL, nunca de outra conta
   de cortes.
5. **Quem assiste sem som entende tudo.** Legenda palavra a palavra + texto de
   contexto. Quem assiste com som não pode ser punido: áudio limpo e no volume certo.

## 1. Formato e formatação do vídeo

| Item | Padrão |
|---|---|
| Resolução | 1080×1920 (9:16 vertical), nunca esticar; preencher com crop inteligente |
| Duração | 20-60s (alvo 25-45s); compilação temática até 90s |
| FPS | Manter o da fonte, mínimo 30; exportar 30 ou 60 conforme a fonte |
| Codec/container | MP4 H.264, áudio AAC 48 kHz estéreo |
| Bitrate | Vídeo 12-16 Mbps (VBR), áudio 192 kbps |
| Capa/thumbnail | Frame do pico da reação + texto curto (máx. 4 palavras) |

### Zonas seguras da interface do TikTok (1080×1920)
Nada importante nestas áreas, porque a interface cobre:
- **Topo:** primeiros ~180px (busca, abas).
- **Direita:** faixa de ~180px na metade inferior (curtir, comentar, compartilhar).
- **Base:** últimos ~320px (descrição, nome, música).
- **Área útil real:** centro, x 180-900 (os botões do TikTok cobrem perto de 180 pontos à direita; margens iguais, meio em 540; ordem do Matheus em 29/12/2026), y 220-1560. Rosto, legenda e
  texto de gancho vivem aqui.

### Layouts por tipo de material
1. **Facecam + gameplay (streamer jogando):** tela dividida — streamer em cima
   ocupando 40-45% da altura (rosto grande, crop fechado), gameplay embaixo
   55-60%. Linha divisória fina na cor da identidade. Nunca gameplay em tela
   cheia com facecam pequena no canto: isso é live, não corte.
2. **IRL / fora do setup:** vídeo em tela cheia com crop vertical seguindo o
   personagem (reframe acompanhando o rosto/corpo). Se a fonte for horizontal
   e o crop perder a ação, fundo desfocado da própria cena + vídeo central.
3. **Podcast:** quem fala em destaque (crop fechado no rosto), reação do outro
   em janela menor quando ela adiciona. Alternar o foco conforme quem fala
   (corte seco na troca de fala). Nunca os dois pequenos em tela dividida vazia.
4. **Reação a outro vídeo:** reagente em cima, vídeo reagido embaixo, com o
   contexto em texto. Só usar se a reação for o produto.
5. **Compilação/top:** contagem regressiva visível, um momento por número,
   transição rápida e igual em todos, texto de tese no início.

### Identidade visual fixa (criar uma vez, usar sempre)
- Uma fonte pesada e legível (ex.: Montserrat ExtraBold ou similar livre),
  uma cor de destaque, um estilo de legenda, uma marca d'água discreta no
  canto dentro da zona segura. Identidade é o que separa de conta genérica.
- Crédito do criador + plataforma em texto pequeno e fixo (ex.: "@criador • Kick")
  dentro da zona segura, visível o vídeo inteiro.

## 2. Texto na tela: gancho, legenda e contexto

- **Gancho (0-2s):** texto grande no terço superior da área útil anunciando a
  SITUAÇÃO, não o desfecho. Máx. 7 palavras. Ex.: "ELE NÃO PAGOU O PIX??",
  "CORTOU O CABELO NA BEIRA DA PISCINA". Fica 2-3s e sai ou encolhe.
- **Legenda palavra a palavra:** sincronizada com a fala, 3-5 palavras por vez,
  palavra atual destacada na cor da identidade, contorno/sombra forte, tamanho
  legível no celular (aprox. 54-64px em 1080 de largura), posicionada no centro
  inferior da área útil (acima da zona da descrição). Transcrever com Whisper
  ou equivalente e REVISAR nomes/gírias manualmente: legenda errada derruba retenção.
- **Legenda pequena em inglês (ordem do Matheus em 29/12/2026):** todo vídeo em
  português leva, logo abaixo da legenda principal, uma linha discreta em inglês
  (branca, 42 px, sem destaque de cor), trocada frase a frase. O texto vem do
  campo `en` de cada trecho da pauta; a trava é `gates.legenda_en`. Ela nunca
  cobre o crédito nem sai da área útil, e a legenda em português segue a maior.
- **Texto de contexto:** quando a cena precisa de explicação que a fala não dá,
  uma linha curta própria nossa. É valor editorial nosso, não copie o texto
  de outra conta.
- Nunca texto sobre o rosto. Nunca parede de texto. Nunca fonte fina ou clara
  sobre fundo claro sem contorno.

## 3. Áudio: quando incluir, quando não, e como

### Regra geral
O áudio original da live/episódio é a base na maioria dos formatos: a voz, a
risada e a reação SÃO o conteúdo. Música é tempero, nunca prato principal.
Narração nossa só entra quando adiciona contexto que a cena não tem.

### Matriz de decisão por formato
| Formato | Áudio original | Música | Narração nossa | Efeitos (SFX) |
|---|---|---|---|---|
| Reação/risada | **Sim, protagonista** | Não (mata a risada) ou baixíssima | Não | Só pontual (zoom, corte) |
| IRL/pessoal | **Sim** | Baixa, só biblioteca do TikTok | Não | Pontual |
| Gameplay/RP | Voz do streamer alta; som do jogo baixo (-12 dB abaixo da voz) | Não | Não | Do jogo já bastam |
| Podcast | **Sim, fala limpa** | Não | Não | Não |
| Compilação/top | Trechos originais | **Sim, trilha da biblioteca** costurando | Opcional curta entre itens | Transições |
| Contexto/notícia do momento | Trecho original curto | Baixa | **Sim, curta e direta** (é nosso valor editorial) | Pontual |
| Momento visual sem fala forte | Ambiente se existir | **Sim, é a trilha que carrega** | Opcional | Sim, ritmo |

### Regras de áudio (valem sempre)
- **Música só da biblioteca do TikTok** (adicionada na publicação) ou livre de
  direitos comprovada. Nunca música licenciada embutida no arquivo: derruba
  monetização e pode silenciar o vídeo. Se a live original tem música tocando
  ao fundo de forma audível e identificável, baixar/cortar esse trecho ou
  descartar o momento.
- **Volume:** normalizar para aprox. -14 LUFS integrado, pico máximo -1 dBTP.
  Voz sempre inteligível acima de tudo; música de fundo entre -25 e -30 LUFS
  quando houver fala.
- **Limpeza:** remover silêncios mortos e respiros longos (corte seco), reduzir
  ruído de fundo sem deixar a voz robótica, nada de eco de sala estourado.
- **Cortes de áudio:** nunca cortar no meio da palavra; usar micro-fades de
  5-10ms nas emendas para não estalar.
- **Narração nossa:** voz natural, frase curta, sem imitar o criador. A voz
  é uma só: Piper `pt_BR-faber-medium` (`VOZES_IA.md`), com o rótulo de IA
  ligado na publicação.
  Nunca dublar por cima da fala do criador.
- **SFX:** poucos e com função (marcar zoom, virada, contagem). Efeito em tudo
  vira ruído e denuncia edição amadora.

## 4. Ritmo e montagem (passo a passo de cada vídeo)

1. **Selecionar o momento** na fonte original: começo (situação), tensão,
   desfecho. Marcar entrada/saída com folga de 0,3s nas pontas.
2. **Começar no pico ou na pergunta**, nunca na preparação. Se a graça demora
   10s para chegar, o vídeo começa 8s depois e o contexto vai em texto.
3. **Cortar toda gordura:** silêncio > 0,4s fora, repetição fora, "ééé" fora.
   Corte seco é o padrão; transição só em compilação.
4. **Zoom/punch-in** de 110-130% no pico da reação ou na fala-chave, rápido
   (0,2-0,3s), para marcar o momento. Zoom lento contínuo só em podcast parado.
5. **Reframe** seguindo o rosto quando ele se move (IRL); rosto nunca cortado
   nem encostado na borda.
6. **Legenda + gancho + crédito** conforme a seção 2.
7. **Áudio** conforme a matriz da seção 3, normalizado.
8. **Final:** desfecho claro + loop (último frame conversa com o primeiro) ou
   pergunta específica que pede comentário ("você pagaria esse pix?"). Sem
   tela final, sem "segue aí" longo: no máximo 1s.
9. **Exportar** no padrão da seção 1 e passar pelo checklist da seção 7.

## 5. Ferramentas e pipeline (como construir)

- **Base programática:** Python + FFmpeg para corte, crop/reframe, tela
  dividida, legenda queimada (ASS/SRT estilizado), normalização de áudio
  (loudnorm) e exportação. Tudo parametrizado por template de formato
  (reação, IRL, podcast, compilação, RP), nunca edição manual repetida.
- **Transcrição:** Whisper (ou equivalente) com timestamps por palavra para a
  legenda palavra a palavra; etapa de revisão de nomes próprios.
- **Templates versionados** no repositório: fonte, cores, posições, tamanhos,
  layouts. Mudou a identidade, muda o template, não vídeo a vídeo.
- **Estrutura de pastas sugerida:** `fontes/` (material bruto, fora do git se
  pesado), `templates/`, `src/` (pipeline), `saida/revisao/` e
  `saida/aprovados/`, `dados/` (métricas por vídeo/formato).
- **Nome do arquivo:** `AAAA-MM-DD_criador_formato_slug.mp4`
  (ex.: `2026-12-27_coringa_reacao_risada-pix.mp4`), com um `.json` ao lado
  registrando fonte original (link + timestamp), criador, formato, gancho,
  crédito e status do gate de direitos.
- **Testes:** teste automatizado que reprova vídeo fora do padrão (resolução,
  duração, sem legenda, sem crédito, volume fora da faixa, arquivo sem o
  `.json` de origem). Gate de direitos roda antes da pasta de aprovados.

## 6. Título, descrição e publicação

- **Descrição:** situação + personagem + tensão, na voz da conta, sem
  clickbait que o vídeo não entrega. Pergunta específica no fim quando couber.
- **Crédito** do criador e da plataforma na descrição, sempre, além do crédito
  na tela.
- **Hashtags:** 3-5, do criador + do tema/formato. Spam de hashtag não ajuda.
- **Música** (quando a matriz manda): escolher na biblioteca do TikTok no ato
  da publicação, volume baixo sob a fala.
- **Horários:** testar janelas de almoço e noite (18h-22h) e registrar o dado;
  horário bom é o que o dado da conta mostrar, não receita de internet.
- **Cadência:** até 6 vídeos por dia (`BANCO_30_DIAS.md`), cada um com as
  duas verificações do TikTok. O tamanho do lote seguinte sai da leitura do
  `METRICAS.md`. A cadência de largada de 2-3 por dia foi substituída em
  26/12/2026.

## 7. Checklist final (nenhum vídeo publica sem passar)

- [ ] Fonte é a live/episódio original, com link e timestamp no `.json`
- [ ] Política de cortes do criador permite (registrada no `MESTRE.md`)
- [ ] Gancho em texto nos 2 primeiros segundos, situação clara
- [ ] Rosto grande e visível; nada importante nas zonas da interface
- [ ] Legenda palavra a palavra revisada, sincronizada, legível sem som
- [ ] Crédito na tela e na descrição
- [ ] Áudio conforme a matriz: voz protagonista, sem música licenciada embutida,
      normalizado (~-14 LUFS), sem corte no meio de palavra
- [ ] Sem gordura: silêncios e repetições cortados, desfecho claro, loop ou
      pergunta no final
- [ ] 1080×1920, 20-60s (compilação até 90s), MP4 H.264 + AAC
- [ ] Sem dado pessoal exposto, sem humilhação de pessoa comum, boato nunca
      apresentado como fato
- [ ] Título/descrição entregam o que o vídeo mostra
