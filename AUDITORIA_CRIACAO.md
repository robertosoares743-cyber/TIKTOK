# Auditoria da forma de criar: o que o Muse pediu em 29/12/2026 × o que o vídeo mostrava

Ordem do Matheus em 29/12/2026: "Vejo uma falha grave de utilizar fotos de fundo quando a IA começa a falar de algo sem sentido, não incluiu as melhorias novas" e "fazer um estudo e auditoria profunda no que o muse enviou [...] e incluir de verdade na forma que cria".

## 1. O erro

A primeira prova do molde novo foi aprovada nas travas e estava errada. As travas conferiam licença, tempo e movimento da foto; nenhuma conferia se ela mostrava o que a frase dizia. As fotos entravam em partes iguais do tempo. Duas animações pequenas por cima não mudavam isso: era o molde antigo com enfeite.

| Frase da narração | O que aparecia | O que precisava aparecer |
|---|---|---|
| Dá para chorar com uma história que você não entendeu? | convidado sorrindo | alguém chorando diante da cena, com a dúvida ao lado |
| Parece exagero. | convidado e console | a dúvida: verdade ou exagero |
| Por que foi justo esse jogo | cabo de um PlayStation 2 | o jogo |
| Nota em inglês (frase retirada em 30/12/2026: o vídeo não fala de inglês) | convidada ouvindo | a prova, descartada |
| Do diálogo, pedaços. Da música, do silêncio e do rosto, tudo | PlayStation 2 em fundo branco | o diálogo se quebrando e o resto chegando inteiro |
| O idioma ficou de fora. A cena entrou inteira | convidada com quadrinho por cima | uma coisa barrada, outra passando |
| Pesou na hora mais difícil | retrato do criador do jogo | o peso |
| Legenda ajuda, e todo jogo deveria ter | plano aberto do estúdio | a legenda acendendo nas telas |
| Revê um final e chora de novo | retrato do criador do jogo | a cena repetindo e o choro voltando |

## 2. O que os sete arquivos do dia pedem, juntos

| Pedido | Onde está | Como passou a ser feito |
|---|---|---|
| Cada ideia vira cena com movimento; frase com comparação disputa na tela | `VISUAL.md` 1; `ESTUDO` C13 | toda frase nossa tem uma cena desenhada (`src/cenas.py`) |
| O desenho nasce da frase; o elemento entra na palavra que o nomeia | `FALTAS` 3; `ESTUDO` B11 | campo `quando` com as palavras; o tempo é o ouvido na gravação, não calculado |
| Sem imagem real, desenho demonstrativo e 3D | `NUNCA_ESTATICO.md` | motor próprio (`src/desenho.py`), com caixa que gira em 3D |
| Personagem reconhecível em um quadro, igual em todo vídeo, situação nova a cada vez | `FALTAS` 1; `VISUAL.md` 4 | o Segredo: cadeado dourado, arco de aço, moletom roxo, fechadura como boca |
| Passagem com significado | `FALTAS` 5; `VISUAL.md`, camadas | a fechadura se abre e revela a cena seguinte |
| Profundidade e câmera que empurra | `VISUAL.md`, camadas | camadas em velocidades diferentes e câmera andando em toda cena |
| Som no movimento | `ESTUDO` D23 | um som em cada gesto, na palavra dita |
| Final que volta ao começo | `FALTAS` 11; `ESTUDO` B12 | a última pergunta é respondida pela primeira fala do vídeo |
| Prova real continua sendo a prova | `VISUAL.md` 2; `REALIDADE_VISUAL.md` | o vídeo abre e respira na fala original, ao menos 35% do tempo |
| Embalagem, formato da casa, tema amplo, métrica antes de lote, idioma | `MILHOES.md`, `TEMAS_AMPLOS.md`, `MELHORIA_SISTEMA.md`, `INTERNACIONAL.md` | já estavam no processo (`AUDITORIA_ESPECTADOR.md`, partes 5 a 7) |

## 3. A ordem de criação, daqui em diante

1. Trecho real e o que ele prova.
2. Promessa do título e da capa, e o formato da casa.
3. Narração em frases curtas. **Ao lado de cada frase, a cena que a mostra.** Frase que não dá para mostrar é reescrita ou sai.
4. As palavras em que cada coisa acontece (`quando`).
5. Som e passagem saem sozinhos da cena.
6. Conferência: ler cada frase olhando o quadro daquele segundo. A pergunta é uma só: sem o som, dá para saber o que está sendo dito?

## 4. A trava

`gates.cena_por_frase` reprova, no molde novo:

- frase da narração sem nada na tela que a mostre;
- foto ou cena do episódio sem a palavra em que entra (`na`);
- foto que não mostra o que a frase diz (`mostra` precisa trazer uma palavra da própria frase).

Limite honesto: a trava confere o que a pauta declara. Quem confere a imagem de verdade é a leitura do passo 6.

- texto fora do meio da tela (`gates.centralizado`);
- inglês com número de frases diferente da fala (`gates.ingles_junto`): cada frase em inglês entra e sai junto da frase que traduz.

### Centralização, ordem do Matheus em 29/12/2026

Frase, escrita e imagem sempre no meio. Os textos estavam 70 pontos à esquerda, porque a margem da direita era maior que a da esquerda. O que vale agora: margens iguais, texto em x = 540, marca e crédito no alto e no meio, cena no meio da altura e legenda logo abaixo dela. Na imagem real, o rosto de quem fala fica no meio; com duas pessoas, o meio fica entre elas. A trava confere o texto; o enquadramento do rosto eu confiro com a linha do meio desenhada sobre os quadros.

### Auditoria dos furos, ordem do Matheus na noite de 29/12/2026

Duas leituras dos arquivos do Muse, uma minha e uma independente, comparadas com o código e com o vídeo de prova. Cada furo foi conferido na fonte antes de entrar aqui.

**No vídeo de prova, corrigidos na versão nova (61,4 s, 23,4 s de fala original (38%), 38,0 s de desenho, -14,21 LUFS):**

| Furo | Prova | Correção |
|---|---|---|
| A nossa narração mudava o sentido da fala dele | o "porque" respondia "eu sempre paro e penso muito em Metal Gear Solid 3", e não o choro | a frase entra inteira e a narração não diz mais que ele explica o choro |
| Duas pessoas pareciam uma só | "Obrigado pelo spoiler" e "eu joguei o um e o dois só" são de outro convidado | trecho retirado; só fala quem chorou |
| Título e capa exageravam | ele disse que não entendeu 100% | "Chorou sem entender tudo" |
| Fala já publicada em "spoiler-metal-gear" | cerca de 19 s dos 29,6 s da versão anterior; eu tinha registrado 16 s | caiu para cerca de 12,6 s, um quinto do vídeo; não há outra fala dele sobre isso no material |
| Pergunta final que se responde sem ver o vídeo | "Qual jogo marcou você?" | "o que pesou: a cena ou a frase?" |
| Fala original no mesmo plano por até 16 s | medido | o plano muda em até 3,5 s, no começo de uma palavra |
| Mesma sala em toda cena e `assistir` três vezes | visto nos quadros | uma cor por cena, cena nova `ordem`, máximo de 2 |
| Opinião nossa dita como fato sobre ele | "foi ela que o atingiu" | "na nossa leitura" |

**Nas travas, fechados com teste:**

| Brecha | Agora |
|---|---|
| A mesma fala podia sair em dois vídeos | `gates.fonte_repetida`: no máximo 25% do vídeo (o número é escolha minha) |
| Nossa voz sem cena nem imagem passava em streamer; a primeira frase nunca era conferida | `gates.cena_por_frase` cobra as duas |
| Número e acusação dentro do desenho não pediam fonte | `gates.textos` lê cenas e animações |
| O Segredo podia sair na `@eduu343` | só conta com `personagem` no `config.yaml` usa as cenas |
| Pauta com data antiga no nome escapava das travas novas | o que não está em `registro/videos.csv` passa por todas |
| Pauta mudada depois da montagem era aprovada com o vídeo velho | a ficha guarda a marca da pauta; a aprovação refaz todas as travas |
| Aprovar desenho em tela cheia registrava "imagem real do começo ao fim", o que é falso | a aprovação fica travada até o Matheus decidir (`desenho_liberado`) |
| "Métrica antes de lote novo" existia só no papel | `gates.leitura` olha vídeo por vídeo da conta |
| O registro escrevia "sem problema" quando ninguém tinha anotado | escreve "não anotada"; as 89 linhas antigas ficaram como estavam |
| O tempo de imagem era a média; o desenho não era medido | vale o intervalo mais longo, e `gates.gestos` mede as cenas |
| Zoom e tela dividida não contavam no limite de ampliação | contam |
| "Verdade." engolida pela voz passava | frase curta também é conferida |
| Outlier e formato da casa não apareciam no registro | `METRICAS.md` lista o que passou de 3 vezes a média |

**Abertos, do mais grave ao menos grave:**

1. **O leque amplo ainda não dá para produzir.** (Resolvido em 30/12/2026: `src/dados.py` monta pauta de dado ou documento em `pautas/dados/`, com conferência própria. O texto a seguir é de antes.) As travas exigem fala de criador cadastrado. Selic, notas de R$ 100, clima ou gols do Neymar param nelas. Falta um tipo de pauta que abra num documento ou dado real. Eu tinha escrito no `MESTRE.md` que não havia trava de nicho no código; estava errado.
2. **As cenas nasceram para este vídeo.** `assistir`, `porta` e `balanca` desenham o campo de Metal Gear. Faltam placar, gráfico, dinheiro, mapa e linha do tempo como cena.
3. **O vídeo de prova não tem demanda provada:** procurei e não achei vídeo do tema com número acima da média. É aposta, não outlier.
4. Um link em `fato_fonte` libera todos os números da pauta; o certo é uma fonte por fato.
5. Sem música e sem silêncio planejado antes da revelação. Som medido, não ouvido (efeitos cerca de 9 dB abaixo da voz).
6. Peça em inglês sairia com palavras em português dentro das cenas. Não há demanda de fora hoje (98,8% do público é do Brasil).

## 5. O que ainda falta

- **Decisão do Matheus:** em 26/12/2026 ele mandou ter imagem real o tempo todo, sem tela só de arte criada. O `NUNCA_ESTATICO.md` pede desenho quando não há imagem real. A prova segue o segundo na nossa narração; se ele não gostar, o desenho passa para cima da imagem do episódio.
- Música com direito registrado, teste de dois estilos e troca de capas publicadas: esperam o Matheus.
- Recorte da pessoa real em camadas e detecção de rosto: pedem programa novo.
- A `@eduu343` precisa do personagem dela; o Segredo é só da `@cortesecreto.br`.
- Nenhum número prova ainda que isto segura mais público. Só publicando.
