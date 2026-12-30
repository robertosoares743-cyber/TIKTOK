# Auditoria da abertura e do 3D na conta `@cortesecreto.br`

30/12/2026, pedido do Matheus: "a intro é a parte mais importante pois é ali que prende o usuario". Cruza o `INTRO_3D.md` do Muse com os números da conta e
com o motor 3D da sessão YouTube. As amostras são pequenas (a maioria com 60 a 280 visualizações): servem de direção, não de prova.

## 1. Quem ainda assistia aos 3 segundos

Lido no gráfico de retenção do TikTok Studio em 30/12/2026. A meta do Muse é 70%.

| Vídeo | Aos 3 s | Como abre |
|---|---|---|
| Neymar: 501 ou 466 | 65% | "O Neymar tem 501 gols. Ou tem 466.", Neymar na tela |
| Bangalô, brasileiros | 60% | convidado rindo, situação já em andamento |
| O R34 do Coringa | 56% | pergunta sobre o carro, carro e Coringa na tela |
| A IA que você não usa | 46% | contradição, mas com uma torre na tela |
| Dois artilheiros, 21 gols | 40% | pergunta, mas com torcida em vez dos jogadores |
| O melhor ano dos jogos (14 mil visualizações) | 26% | "não entra neste pódio. O critério é..." |
| Nota de 100 (tela dividida com o produto) | 25% | nota de dinheiro, resposta dada na primeira frase |
| Selic e cartão (tela dividida com o produto) | 20% | dois números de juros |
| Mistérios que duram anos | 17% | "A Rockstar tem um costume" |
| A fila do computador | 12% | contexto sobre lançamento de jogo |

O que separa os bons dos ruins:

1. **Dúvida na primeira frase.** Contradição, pergunta ou situação segura; critério, costume e contexto derrubam.
2. **O assunto na tela.** Neymar, Coringa e o convidado seguram; torre, torcida e prédio seguram menos.
3. **A tela dividida perde de 75% a 80% em 3 segundos.** São só dois vídeos, e o tema também pesa. O formato é ordem do Matheus e não muda sem ele.
4. **Só mexer a imagem não resolve.** Em 25 vídeos, o movimento nos 2 primeiros segundos quase não acompanhou o tempo assistido (correlação 0,23).
   O Neymar segurou 65% com uma foto em zoom lento. O movimento continua obrigatório, mas a frase e o assunto pesam mais.

## 2. A trava nova (vale a partir de 31/12/2026)

| Regra | Onde |
|---|---|
| Primeira frase com até 10 palavras, que abre dúvida, sem saudação, critério nem "você sabia" | `dados.abertura` |
| Fonte, data e lei só depois das duas primeiras frases | `dados.abertura` |
| Texto grande desde o primeiro quadro | `dados.abertura` |
| Voz até 0,5 s, promessa até 3,1 s, imagem troca até 3,1 s, virada até 6,5 s | `dados.abertura_tempo` |
| Primeiro segundo em movimento, medido só na metade de cima | `ff.comeco_mexe`, também nos cortes (`gates.movimento`) |
| Motivo declarado (mistério, segredo, história, número, perigo, dilema, e se) e título que não é utilidade pública | `dados.desejo` |
| Retenção aos 3 s registrada por vídeo | `registro/retencao_3s.csv`, resumo no `METRICAS.md` |

Nos cortes de criador continua valendo a regra de abrir na fala real entre 2 e 8 s. As regras de texto da primeira frase ainda não valem para eles.

## 3. O 3D

**Como estava:** uma caixa que gira e barras em perspectiva, em cor chapada, sem luz, sombra nem foco.

**Como ficou:** `src/tresd3d.py` com cenas em `src/tresd/`. Usa a placa de vídeo pelo navegador já instalado, sem baixar programa. Tem luz de três pontos,
sombra macia, reflexo, foco, borrão de movimento e corte ao meio para mostrar o interior. Os 7,6 s da prova levaram cerca de um minuto e meio.

**Limite:** serve para objeto, corte e mecanismo. Personagem com rosto e gesto ainda não. O Muse indica o Blender, que é programa novo e precisa do ok do Matheus.

### O que veio da sessão YouTube

Ela trabalha com three.js e fez uma janela de avião em seis planos. Li só o código e os quadros, sem mexer em nada.

| Eles fazem melhor | O que fiz aqui |
|---|---|
| Nome na peça e seta no mecanismo: entende-se sem som | cena `rotulo`, com nome e seta na palavra dita |
| Círculo vermelho pulsando no detalhe, desde o primeiro quadro | cena `alvo` |
| Mistura cena real, 3D e documento com a frase grifada no mesmo vídeo | é a receita que recomendo aqui: 3D na abertura e no mecanismo, imagem real no resto |
| Planos com nome, conferidos antes de desenhar | `// planos:` na primeira linha de cada cena |
| Trava de contexto na segunda frase, onde mais perdiam gente | copiada para `dados.abertura` |
| Movimento medido só na metade de cima, pelo pior trecho | copiado para `ff.comeco_mexe` |
| Filtro de tema com motivo declarado | copiado, em versão menor, para `dados.desejo` |
| Vidro transparente, peças que se separam e quebram, plano que volta ao começo | ainda não temos; entra quando um tema pedir |

Eles, por sua vez, adotaram do nosso motor a sombra macia, o foco e o borrão de movimento. A janela do avião fica com eles: aqui não repito a peça.

## 4. Prova

`saida/prova/2026-12-31-abertura-furo-da-tampa.mp4` (fora do Git), pauta em `pautas/provas/`. São 7,6 s, só a abertura: "Esse furo pode salvar uma vida. E não,
não é para a tinta." Não foi publicada.

**Liberado pelo Matheus em 30/12/2026 ("Libero o 3D"):** 3D em tela cheia na abertura e nas explicações, com imagem real no resto (pelo menos metade do vídeo).
O desenho chapado em tela cheia continua bloqueado.
