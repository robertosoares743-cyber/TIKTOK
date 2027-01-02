# Pauta de dado ou documento (`pautas/dados/<id>.yaml`)

Campos que a `AUDITORIA_ZERO_A_CEM.md` tornou obrigatórios para pauta com data a partir de 01/01/2027. Exemplo inteiro: qualquer pauta nova em `pautas/dados/`.

**Ordem dos comandos**, um de cada vez:

1. `python -m src.dados pautas/dados/<id>.yaml voz`: confere a pauta, grava a narração e ouve de volta.
2. `python -m src.dados pautas/dados/<id>.yaml montar`: monta, mede e reprova de verdade. Deixa o vídeo, a ficha, a capa e a folha de conferência em `saida/revisao/`.
3. Olhar a folha, plano por plano, com a frase ao lado. Ouvir todo trecho com número.
4. `python -m src.dados pautas/dados/<id>.yaml envio`: faz a cópia de até 10 MB em `saida/envio/`. Não roda com vídeo reprovado nem com métrica por ler.

**Em cada fala**

- `fato: [{url, trecho}]`: o trecho da fonte que sustenta a frase, lido na página. Sem fonte, só `opiniao: true` ou `ligacao: true`. A última fala é a pergunta.
- `explica: true`: libera 3D fora da abertura.
- `pausa: 0.5`: silêncio depois da fala, antes da revelação. No máximo três por vídeo.
- `forte: true`: a fala mais importante, um pouco mais alta.

**Em cada foto**

- `arq`, `autor`, `licenca` e `url`; no 3D, `tresd` e `plano`.
- `mostra`: o que aparece na imagem de verdade, lugar e data incluídos.
- `aviso`: obrigatório quando não é o próprio assunto ("Na foto: outra jubarte"). Aparece na tela durante o plano inteiro.

**Em cada uso da foto numa fala**

- `cx`, `cy` e `s`: centro e aproximação do recorte. `quadro: 1` mostra a foto deitada inteira.
- `mov`: `entra`, `sai`, `desliza` ou `parada`. `fx` e `fy`: o ponto da foto que não sai do lugar.
- `perto: palavra`: aproxima quando a palavra é dita. `em: palavra`: a foto entra nessa palavra.
- `marcas: [palavra]`: horas que a cena 3D usa para mudar.

**Nas cenas**

- `gancho`: a palavra entre `*asteriscos*` sai na cor do vídeo; o tamanho é automático.
- `alvo` e `rotulo`: com `alvo_foto: [x, y]`, de 0 a 1 da foto, a marca acompanha o zoom.
- Palavra que aparece duas vezes na fala leva `#1` ou `#2`: `"3:cauda#2"`.

**O que reprova:** fala sem fato, foto sem `mostra`, palavra marcada que não existe, licença fora de CC0, CC BY e domínio público, foto ampliada mais de 2,5 vezes, título, abertura,
pergunta ou fecho iguais aos dos últimos vídeos, duração fora de 61 a 65 s, começo parado, imagem parada, volume fora do padrão e texto fora do meio.
