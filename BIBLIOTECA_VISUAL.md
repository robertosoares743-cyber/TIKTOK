# Biblioteca visual própria

Pedida no `VISUAL.md` (seção 6) e no `ESTUDO_MELHORIAS.md` (C18). Tudo aqui é desenho ou som gerado pelo nosso código: nenhum material de terceiro, uso comercial livre.

| Peça | O que explica | Como pedir na pauta | Código |
|---|---|---|---|
| `versus` | dois lados disputam e um vence | `animacao: {tipo: versus, esquerda: "Nome\|valor", direita: "Nome\|valor", vence: direita}` | `src/animacao.py` |
| `barras` | comparação de até 3 valores | `animacao: {tipo: barras, itens: [{nome: A, valor: 10, texto: "10 mil"}], vence: 0}` | `src/animacao.py` |
| `contador` | o número corre até o valor dito | `animacao: {tipo: contador, de: 0, ate: 8000, texto: "capturas"}` (`ano: true` tira o ponto de milhar) | `src/animacao.py` |
| `linha` | linha do tempo de até 4 marcos | `animacao: {tipo: linha, marcos: [{quando: 2004, texto: "lançamento"}]}` | `src/animacao.py` |
| `desenho` | passo a passo traçado à mão, até 3 quadros ligados por seta | `animacao: {tipo: desenho, passos: [Cena, Choro, Frase], na: [cena, choro, frase]}` | `src/animacao.py` |
| fechadura | elemento fixo da `@cortesecreto.br`, ao lado do @; gira a cada virada | automático no molde novo | `src/animacao.py` |
| passagem, golpe, clique | som da troca de bloco, da animação e do resultado | automático no molde novo | `src/sons.py` |

## Cenas desenhadas (em teste, espera a aprovação do Matheus)

Na prova de 29/12/2026 cada frase da narração tem a sua cena, em tela cheia. O campo é `cenas`, no trecho narrado, no lugar de `imagens`. A cena entra no começo da frase, e cada gesto acontece na palavra de `quando`, no tempo ouvido na gravação. Motor em `src/desenho.py`, cenas em `src/cenas.py`, travas em `gates.cena_por_frase`.

**O Segredo** é o personagem fixo da `@cortesecreto.br`. Ficha travada: cadeado dourado, arco de aço, dois olhos grandes, fechadura como boca, moletom roxo, tênis branco. Muda a situação e a expressão, nunca o visual. A `@eduu343` não usa o Segredo.

| Cena | O que mostra | `quando` | Outros campos |
|---|---|---|---|
| `assistir` | reação diante da tela: choro, dúvida, legenda que se entende, cena que repete | choro, dúvida ou legenda; com `volta: true`, repetição e choro | `legenda: certa`, `frase`, `volta` |
| `medidor` | verdade ou exagero, ou outros dois lados; o ponteiro decide | uma palavra por movimento | `alvo: esquerda`, `direita` ou lista; `esquerda`, `direita` (nomes) |
| `caixa3d` | um objeto apresentado, girando em 3D | a palavra que o nomeia | `linhas` (até 2) |
| `prova` | documento que chega e é descartado | chegada, risco | `titulo`, `nota` |
| `sobrou` | uma coisa se quebra, as outras enchem o coração | nome, quebra, um por ícone, total | `balao`, `icones` (`nota`, `silencio`, `rosto`) |
| `porta` | um lado barrado, outro que passa pela fechadura | quem fica, "fora", quem passa, "entrou" | `fora` |
| `balanca` | o que pesa mais | a palavra do peso | `esquerda`, `direita` |
| `legendas` | uma chave que liga e se espalha por várias telas | liga, espalha | `titulo` |
| `ordem` | o que vem primeiro, depois e por último, em três placas numeradas | a palavra de cada passo | `passos` |
| `pergunta` | o Segredo aponta para quem assiste e mostra as duas respostas | a palavra que chama e a de cada resposta | `opcoes` (duas) |

Tudo fica no meio da tela: personagem e objeto principal em x = 540, e o que tem dois lados com a mesma distância do meio. Texto na cena só se der para ler e fizer sentido; frase embaralhada ou inventada para enfeite não entra.

Tema novo pede cena nova: some em `src/cenas.py`, com a sua linha aqui. Repetir as mesmas cenas na mesma ordem em outro vídeo é molde (`gates.repetido`), e a mesma cena entra no máximo 2 vezes no vídeo. Cada cena tem a sua cor de sala. Número e acusação escritos numa cena pedem fonte, como na fala. **Limite conhecido:** `assistir`, `porta` e `balanca` desenham sempre o campo do final de Metal Gear Solid 3; para outro tema, o conteúdo da tela precisa virar parâmetro antes. O desenho é nosso e aparece na tela como "Cena desenhada"; ele explica, nunca finge ser registro do fato.

## Animações pequenas

Ficam para trecho com `imagens`. Campos comuns da animação: `na`, obrigatório no molde novo, são as palavras da narração em que cada elemento aparece, na ordem (no `versus` com vencedor são três: esquerda, direita e a palavra em que o vencedor acende); `dura` é o tempo na tela (padrão 6 s). Número em animação segue a regra de sempre: precisa de `fato_fonte`.

## Uso

| Vídeo | Peças | Situação |
|---|---|---|
| 2026-12-28-chorou-sem-entender | `assistir`, `medidor`, `caixa3d`, `prova`, `sobrou`, `porta`, `balanca`, `legendas`, `ordem`, `pergunta`; o Segredo; três sons | vídeo de prova, espera o julgamento do Matheus |
