# Auditoria da forma de criar: o que o Muse pediu em 29/12/2026 × o que o vídeo mostrava

Ordem do Matheus em 29/12/2026: "Vejo uma falha grave de utilizar fotos de fundo quando a IA começa a falar de algo sem sentido, não incluiu as melhorias novas" e "fazer um estudo e auditoria profunda no que o muse enviou [...] e incluir de verdade na forma que cria".

## 1. O erro

A primeira prova do molde novo foi aprovada nas travas e estava errada. As travas conferiam licença, tempo e movimento da foto; nenhuma conferia se ela mostrava o que a frase dizia. As fotos entravam em partes iguais do tempo. Duas animações pequenas por cima não mudavam isso: era o molde antigo com enfeite.

| Frase da narração | O que aparecia | O que precisava aparecer |
|---|---|---|
| Dá para chorar com uma história que você não entendeu? | convidado sorrindo | alguém chorando diante de uma legenda que não entende |
| Parece exagero. | convidado e console | a dúvida: verdade ou exagero |
| Por que foi justo esse jogo | cabo de um PlayStation 2 | o jogo |
| Nota em inglês | convidada ouvindo | a prova de inglês, descartada |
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

## 5. O que ainda falta

- **Decisão do Matheus:** em 26/12/2026 ele mandou ter imagem real o tempo todo, sem tela só de arte criada. O `NUNCA_ESTATICO.md` pede desenho quando não há imagem real. A prova segue o segundo na nossa narração; se ele não gostar, o desenho passa para cima da imagem do episódio.
- Música com direito registrado, teste de dois estilos e troca de capas publicadas: esperam o Matheus.
- Recorte da pessoa real em camadas e detecção de rosto: pedem programa novo.
- A `@eduu343` precisa do personagem dela; o Segredo é só da `@cortesecreto.br`.
- Nenhum número prova ainda que isto segura mais público. Só publicando.
