# Internacionalização: legenda e áudio em inglês — análise do Mestre

2026-12-28. Pergunta do Matheus: legenda + áudio em inglês abre 3x a 5x mais
visualizações por bater em outros continentes?

## Resposta honesta

Abre mercado, não garante multiplicador. Os números publicados pelo próprio
YouTube: criadores com faixas de áudio em outros idiomas viram, em média,
**mais de 25% do tempo de exibição vir de fora do idioma principal** — ou seja,
cerca de um terço a mais sobre o que o idioma original rende sozinho. O caso
3x (Jamie Oliver) é vitrine, não média. Quem promete 3-5x para todo vídeo está
vendendo curso. O ganho real depende de: tema que viaja (jogo, IA, negócio
global viajam; assunto só brasileiro, não), título/descrição/thumbnail
traduzidos (sem isso o vídeo não é encontrado na busca do outro idioma) e
qualidade da dublagem (voz plana ou nome errado derruba a retenção no
primeiro minuto).

## Ordem de idiomas

1. **Inglês** — maior mercado e RPM mais alto.
2. **Espanhol** — segundo mercado, América Latina + Espanha, tradução próxima
   do português.
Depois, só com dado de Analytics mostrando demanda. Profundidade em 1-2
idiomas vale mais que espalhar em dez.

## Como fazer sem quebrar a lei de monetização

- Tradução é adaptação, não tradução palavra por palavra: gancho, exemplos e
  referências ajustados ao público; números e fatos conferidos de novo.
- Voz em inglês com a mesma regra de licença do `VOZES_IA.md` (Kokoro tem
  vozes em inglês com Apache-2.0; Piper idem por voz). Nada de clone de voz
  de pessoa real.
- Legenda revisada (arquivo próprio .srt/.vtt), não só automática: legenda
  automática erra nome, número e termo técnico.
- Título, descrição e thumbnail traduzidos junto com o áudio — o pacote
  completo é o que a busca do outro idioma enxerga.
- Medir por idioma no Analytics: tempo de exibição e retenção da faixa nova
  decidem se o próximo idioma entra.

## TikTok (este projeto)

- O TikTok **não tem faixa de áudio multilíngue** como o YouTube. O caminho é
  versão própria em inglês: mesmo tema, peça diferente (roteiro adaptado,
  narração em inglês, legenda em inglês queimada e/ou fechada), nunca o mesmo
  vídeo repostado com legenda trocada — isso é conteúdo reutilizado.
- Legenda em inglês na peça em português ajuda quem assiste sem som e o
  público que entende português, mas não abre o mercado de língua inglesa
  sozinha: quem não entende o áudio sai nos primeiros segundos.
- **Ordem do Matheus em 29/12/2026:** mesmo assim, todo vídeo em português leva
  a legenda pequena em inglês (campo `en` em cada trecho, `gates.legenda_en`),
  inclusive o corte de streamer brasileiro. Ela não substitui a peça em inglês
  dos temas que viajam; medir por país nas métricas antes de concluir que funciona.
- Priorizar temas que viajam (jogo global, momento visual, dado comparável);
  corte de streamer brasileiro com gíria e contexto local não viaja — não
  gastar tradução nele.
- Medir retenção da versão em inglês separada da versão em português antes de
  escalar a frente internacional.

## Escada de internacionalização (atualização 2026-12-29, aprovada pelo Matheus)

Legenda em inglês sozinha não é a melhor opção: é o primeiro degrau, para
testar demanda. A escada completa, nesta ordem:

1. **Legenda revisada + título/descrição traduzidos** — custo quase zero,
   mede quais idiomas respondem. Manter a legenda mesmo depois de dublar.
2. **Áudio dublado** — é o que converte: o espectador ouve na língua dele.
   YouTube: faixa de áudio no mesmo vídeo (longo e Shorts), views
   consolidadas. TikTok: versão própria dublada, peça diferente, nunca o
   mesmo vídeo repostado. Voz fixa por idioma, licenciada, registrada.
3. **Canal/conta separada por idioma** — só com mercado provado nas métricas
   e capacidade de publicar e responder comentários naquele idioma. Frente
   nova é decisão do Matheus (ver `MELHORIA_SISTEMA.md`).

**Idioma por dado, não por chute:** espanhol e inglês são os candidatos —
inglês é o maior mercado, espanhol tem tradução próxima do português e menos
concorrência. A ordem sai do Analytics: países que já assistem sem dublagem,
idioma de legenda que o público liga e comentários em outro idioma. Um ou
dois idiomas com profundidade, nunca cinco espalhados.

**Prioridade de qualquer cota** (legenda, dublagem, subida): tema global
monetizável com retenção provada primeiro; vídeo `sem_receita` por último.
Localizar, não só traduzir: título nativo, texto na tela no idioma, número/
moeda/unidade adaptados, gancho refeito para aquele público.
