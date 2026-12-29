# Auditoria pelo olhar de quem assiste

29/12/2026, pedido do Matheus: "pensando como um usuário que assiste meus vídeos", com mais profissionalismo e cruzando com o que o Muse mandou. Conta: `@cortesecreto.br`.

**Status:** diagnóstico pronto. Nenhuma correção aplicada; a parte 4 espera o ok do Matheus.

## Como foi feito

- Quadros de nove vídeos (os sete regravados em 29/12, "Melhor ano dos games" e "Oito mil capturas"), 24 capas, as 35 pautas de podcast e streamer publicadas e o som medido por programa.
- Leitura do TikTok Studio em 29/12, inclusive espectadores por país.
- Limites: ninguém ouviu os vídeos nesta auditoria. A grade pública do perfil não abriu ("Algo deu errado"). Só 1 vídeo passou de 3 mil visualizações, então a métrica mostra onde o público sai, não prova por quê.

## 1. O que os números dizem

- Nos vídeos com mais de 20 visualizações, o ponto de saída marcado pelo TikTok é 0:01 ou 0:02, em todos.
- O mais visto (14 mil) segura 3,5 s em média; 0,4% chega ao fim.
- 48 dos 77 vídeos lidos de manhã tinham zero visualização. Os cinco últimos de hoje seguiam em zero na conferência da tarde.
- Público: 98,8% Brasil; Estados Unidos, Colômbia, Nicarágua e Portugal abaixo de 1% cada. 88% homens; 89% entre 18 e 34 anos.

## 2. O que o espectador vê, do mais grave ao menos

| # | Problema | Prova | Regra que já existia |
|---|---|---|---|
| 1 | **O começo não mostra o momento.** Todo vídeo abre com a nossa voz explicando; a fala real vem depois. | 35 de 35 abrem com narração; mediana de 19 palavras antes da primeira fala original | `EDICAO.md` 4.2: começar no pico |
| 2 | **Parece dublagem errada.** A nossa voz corre enquanto o Casimiro mexe a boca, em câmera lenta. | "Pedra de ataque": 16 das 18 imagens da narração são ele em cena; "Expulso da creche": 19 de 19 | `CLAUDE.md`: a nossa voz não corre sobre quem está falando |
| 3 | **Pouco do que a pessoa veio ver.** | Fala original em 11% a 32% do tempo nos seis publicados hoje; mediana de 32% nos 35 | `MONETIZACAO.md` pede 40% de condução nossa; estamos muito acima disso |
| 4 | **Metade de baixo roxa.** A sombra da marca cobre boca, roupa e cenário; em algumas cenas sobra uma faixa lisa. | Sombra chega a 84% de opacidade a partir do meio da tela (`src/editor.py`, `narracoes`) | `REALIDADE_VISUAL.md`: mostrar o real |
| 5 | **Rosto cortado e imagem estourada.** | "Expulso da creche" amplia a fonte cerca de 3,6 vezes; há quadro só com cabelo e "Kojima" abre num braço | `EDICAO.md` 4.5: rosto nunca cortado |
| 6 | **Legenda em cima da boca.** | "Expulso da creche", aos 10 s: português, inglês e crédito sobre o rosto | `EDICAO.md` 2: nunca texto sobre o rosto |
| 7 | **Capas fracas.** | "Azul-petróleo" sem ninguém; "Expulso da creche" e "Que ego é esse" com meio rosto; "Pedra de ataque" borrada; as de 26/12 com letra miúda | `THUMBNAIL.md`, teste de miniatura |
| 8 | **Texto demais ao mesmo tempo.** Título, linha de progresso, legenda, inglês, crédito e @. | Até seis elementos por quadro | `EDICAO.md` 2: nunca parede de texto |
| 9 | **Moldura da live aparecendo.** Borda verde e o boneco do Casimiro cortado ao meio. | "Azul-petróleo", "Pedra de ataque" | reenquadrar |
| 10 | **Foto que não é o assunto.** | Rapaz desconhecido em "Melhor ano dos games"; console genérico em "Kojima" | `THUMBNAIL.md` e `REALIDADE_VISUAL.md` |
| 11 | **Título que não diz a história.** "PEDRA DE ATAQUE", "BANGALÔ? NÃO, BRASILEIROS" só fazem sentido depois. | Lista de ganchos nas pautas | `EDICAO.md` 2: anunciar a situação |
| 12 | **Som plano.** Pausa igual de 0,4 s entre as frases, sem efeito nem trilha. | 11 a 14 pausas por vídeo, quase todas entre 0,39 e 0,44 s | `EDICAO.md` 3 |

O que já está bom: volume padronizado (-14 LUFS), fonte e cor constantes, crédito sempre presente, legenda palavra a palavra, uma pergunta só no fim.

**Falha de aprovação:** os itens 5, 6 e 7 quebravam regra escrita e mesmo assim foram aprovados. A confirmação "rosto grande e nenhum texto sobre o rosto" foi marcada sem ser verdade em todos os quadros, e nenhuma trava automática confere isso.

## 3. O que o Muse mandou em 29/12

| Entrada | Efeito nesta conta |
|---|---|
| `MELHORIA_SISTEMA.md` (executar) | Métrica antes de lote, identidade pelo formato, variação real entre peças. Os itens 1, 4 e 7 acima são os que mais contrariam a identidade pelo formato. |
| Escada de internacionalização (executar) | Sinal de idioma lido: 98,8% Brasil. Não há idioma estrangeiro com demanda, nem vídeo com retenção provada; pela própria regra do Muse, dublar agora não se justifica. A legenda em inglês fica, por ordem do Matheus. |
| Radar: notas de R$ 50/100/200, 500 gols do Neymar, IA Soberano 2 (pendente) | Três temas de público grande. Esperam o ok. O das notas é o de prazo mais curto. |

## 4. Correção proposta

**Primeiro, o molde (vale para todo vídeo novo):**

1. Abrir com 2 a 4 s da fala real mais forte, com som, e só depois a nossa voz.
2. Dividir o tempo perto de metade fala original, metade condução nossa, sem descer dos 40% de condução nem dos 61 s.
3. Na narração, usar plano aberto, quem está ouvindo ou imagem do assunto; nunca o falante mexendo a boca.
4. Trocar a sombra roxa por uma faixa leve só atrás da legenda.
5. Enquadrar com o rosto inteiro; ampliação máxima de 2 vezes; fundo desfocado quando não couber.
6. Legenda abaixo do queixo; durante a legenda, sem linha de progresso nem cartela repetida.
7. Título que conta a situação. Exemplo: "ELE USA CRISTAL PARA ATACAR".
8. Capa com rosto inteiro, nítido e olhando para a câmera ou reagindo.
9. Pausas variadas e um efeito discreto na virada.

**Depois, as travas:** rosto cortado, texto sobre rosto, ampliação acima do limite, capa sem rosto e abertura sem fala original passam a reprovar o vídeo.

**Teste antes de escalar:** refazer só "Chorou sem entender" (rascunho) no molde novo e comparar com o atual. Aprovado, aplicar aos próximos e medir a saída em 0:01 e o tempo médio. Trocar também as quatro capas ruins de hoje.
