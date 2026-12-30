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

Campos comuns da animação: `na`, obrigatório no molde novo, são as palavras da narração em que cada elemento aparece, na ordem (no `versus` com vencedor são três: esquerda, direita e a palavra em que o vencedor acende); `dura` é o tempo na tela (padrão 6 s). Número em animação segue a regra de sempre: precisa de `fato_fonte`.

## Uso

| Vídeo | Peças | Situação |
|---|---|---|
| 2026-12-28-chorou-sem-entender | versus, desenho, fechadura, três sons | vídeo de prova, espera o julgamento do Matheus |
