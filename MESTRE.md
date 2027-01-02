# MESTRE.md — Ponte do Mestre com o Claude Code (TikTok)

Este arquivo é mantido pelo **Mestre** (agente pessoal do Matheus) via GitHub. Ele alimenta este repositório com temas de público grande (até 28/12/2026, só podcast, jogos e cortes de streamers; desde 29/12/2026, o leque do `TEMAS_AMPLOS.md`), para o Claude Code enxergar automaticamente na próxima sessão, sem o Matheus copiar e colar nada.

**Como funciona**

- O `CLAUDE.md` na raiz manda o Claude Code ler este arquivo no início de toda sessão (depois de `git pull`) e resumir os itens `novo`/`pendente`/`executar` para o Matheus.
- Cada entrada tem data, origem, prioridade, status e critérios de aceite. Status: `novo`, `pendente`, `executar`, `feito`, `bloqueado`, `descartado` (só o Matheus descarta).
- Ao concluir, o Claude Code marca `feito` com data, resumo e commit/PR. Ao travar, `bloqueado` dizendo o que falta. **Nunca apagar entradas.**
- **Separação:** este repo é só TikTok; o canal do YouTube vive no repositório YOUTUBE, com radar próprio. Desde 29/12/2026 o tema pode ser o mesmo nos dois (`TEMAS_AMPLOS.md`); a peça, nunca.
- **Direitos:** corte é conteúdo de terceiros. Nada de repostar corte cru de outro perfil; matéria-prima é a live/episódio original, com edição e valor próprios, crédito na tela e na legenda, respeitando a política de cortes de cada criador. Detalhes no `CLAUDE.md`.

---

## Índice de status (atualizado em 29/12/2026)

Mantido pelo Claude Code a cada mudança de status. As entradas continuam inteiras abaixo, na ordem em que chegaram; nada foi apagado nem movido.

**Abertas ou com parte pendente**

| Entrada | Status |
|---|---|
| 2026-12-26 — Radar TikTok: Casimiro/CazéTV e Free Fire lideram a semana | bloqueado em parte (revisto em 28/12/2026): Casimiro feito; Free Fire espera decisão do Matheus |
| 2026-12-26 — Banco de 30 dias e nova cadência padrão | bloqueado (revisto em 28/12/2026): espera o fim da pausa e duas decisões do Matheus |
| 2026-12-27 — Radar TikTok: janela de retrospectiva de fim de ano (fecha 31/12) | bloqueado (revisto em 28/12/2026): vence em 31/12/2026 sem ordem do Matheus |
| 2026-12-27 — Envio automático pausado (ordem do Matheus) | em vigor até segunda ordem dele |
| 2026-12-28 — Thumbnail/foto do vídeo: assunto real, nunca foto genérica | feito na `@cortesecreto.br` em 28/12/2026 (commit "Regra de capa aplicada e dez vídeos de GTA VI na @cortesecreto.br"); falta a `@eduu343`, que é de outra sessão |
| 2026-12-28 — Radar TikTok: série numerada, álbum mês a mês e debate com dados | tema 3 feito em 28/12/2026 (commit "Vinte vídeos do banco e o debate Coringa ou Paulinho"); temas 1 e 2 pendentes, com prazo em 31/12/2026 |
| 2026-12-28 — Legenda e áudio em inglês (internacionalização) | feito no pipeline em 28/12/2026; publicação da peça em inglês bloqueada por decisão do Matheus (qual conta e qual tema). Desde 29/12/2026, por ordem dele, todo vídeo em português leva legenda pequena em inglês (`gates.legenda_en`) |
| 2026-12-28 — Correções da auditoria completa (verificar item a item) | feito em 28/12/2026: 13 itens provados, 1 bloqueado (14) e 2 com parte que depende de decisão (9 e 15), todos nomeados abaixo |
| 2026-12-29 — Sem regra de nicho: leque amplo de temas | feito em 29/12/2026: manuais corrigidos e fila ampla de 12 pautas proposta; a fila espera a aprovação do Matheus |
| 2026-12-29 — Recriar descrições, bio e logo sem nicho fechado | bloqueado em parte (29/12/2026): manuais feitos; bio e foto do perfil esperam o ok do Matheus |
| 2026-12-29 — Plano de melhoria do sistema sem perder a monetização | parcial (29/12/2026): aplicado no pipeline; o ciclo de métrica só se prova com vídeo publicado no molde novo |
| 2026-12-29 — Escada de internacionalização: legenda, dublagem, conta separada | parcial (29/12/2026): legenda em inglês em todo vídeo; dublagem e conta separada bloqueadas por falta de demanda de fora (98,8% do Brasil) e pela decisão de conta do Matheus |
| 2026-12-29 — O que diferencia quem bate milhões (MILHOES.md) | parcial (29/12/2026): embalagem, formato da casa e outlier no pipeline; reembalagem bloqueada pelo ok do Matheus; a prova não tem demanda provada |
| 2026-12-29 — Camadas do salto visual no VISUAL.md | parcial (29/12/2026): profundidade, câmera, 3D desenhado, cor, tipografia, passagem e som aplicados; recorte da pessoa real em camadas bloqueado (programa novo); espera o julgamento do Matheus |
| 2026-12-29 — Estudo aprofundado de melhorias (ESTUDO_MELHORIAS.md) | parcial (29/12/2026): falta música com direito, silêncio planejado e reembalagem; espera o julgamento do Matheus |
| 2026-12-29 — Nunca estático (NUNCA_ESTATICO.md) | parcial (29/12/2026): provado no vídeo; cenas para os outros temas do mapa ainda não existem; teste de estilo bloqueado pelo Matheus |
| 2026-12-29 — Faltas e correções (FALTAS_E_CORRECOES.md) | parcial (29/12/2026): espera o julgamento do Matheus; os furos abertos estão em `AUDITORIA_CRIACAO.md`, parte 4 |
| 2026-12-30 — Dez vídeos na ordem do radar | parcial (30/12/2026): cinco publicados e cinco em rascunho para 31/12 |

**Arquivo (feitas)**

| Entrada | Status |
|---|---|
| 2026-12-29 — Radar TikTok: notas de R$ 50/100/200, conta dos 500 gols do Neymar e IA Soberano 2 | feito em 30/12/2026: os três temas publicados |
| 2026-12-26 — Radar inicial: podcast, jogos e cortes de streamers | feito em 28/12/2026 (revisão da auditoria; antes: pendente) |
| 2026-12-26 — Análise de largada: onde está o espaço (e onde não está) | feito em 28/12/2026 (revisão da auditoria; antes: bloqueado) |
| 2026-12-26 — Análise de vídeos para criação: anatomia, especificação e primeiros 10 | feito em 28/12/2026 (revisão da auditoria; antes: bloqueado) |
| 2026-12-26 — Manual de edição do zero (EDICAO.md) para implementar | feito |
| 2026-12-26 — CORREÇÃO DE MONETIZAÇÃO: formato refeito dentro da regra | feito |
| 2026-12-26 — Auditoria de vídeos estourados para implementar templates | feito |
| 2026-12-26 — Realidade visual também no TikTok: mostrar o real | feito (26/12/2026) |
| 2026-12-27 — Fila prioritária: 10 conteúdos só de GTA VI na frente da lista | feito em 28/12/2026: 60 de 60 publicados, somando as duas contas (44 na `@cortesecreto.br` e 16 na `@eduu343`), todos `sem_receita`; commit "Fila de GTA VI completa: quatro últimos vídeos na @cortesecreto.br" |
| 2026-12-27 — DECISÃO: GTA VI só alcance, fora da monetização | feito (27/12/2026, commit `6384551`) |
| 2026-12-28 — Vozes de IA gratuitas: Kokoro em produção, edge-tts só rascunho | feito em 28/12/2026: substituída pela decisão de voz do Matheus (Piper), entrada seguinte |
| 2026-12-28 — Voz padrão: Piper pt_BR-faber-medium | feito em 28/12/2026 |
| 2026-12-28 — CTA de inscrição/seguidor em toda peça | feito no pipeline em 28/12/2026; a métrica entra com as primeiras peças publicadas |

---

## Entradas

### 2026-12-26 — Radar inicial: podcast, jogos e cortes de streamers

- **Origem:** pedido do Matheus ao Mestre em 26/12/2026, ao criar este repositório. Busca em reels em português das últimas ~2 semanas, ordenados por engajamento, com foco em Coringa como exemplo.
- **Prioridade:** alta
- **Status:** feito em 28/12/2026 (revisão da auditoria; antes: pendente)

**O que está estourando (padrões observados):**

1. **Coringa domina o corte de streamer** — dezenas de contas de cortes só dele; reel de praia com 150 mil curtidas, notícia de "Streamer do Ano" com 44 mil, momentos pessoais (corte de cabelo em live, amigo secreto da LOUD com 12 mil) performando tanto quanto gameplay. O personagem vende mais que o jogo.
2. **Formato tela dividida reação** — streamer em cima reagindo, vídeo/gameplay embaixo, texto grande anunciando a situação ("ELE ENCONTROU O BONÉ DO LOUD CORINGA"). É o molde dominante dos cortes.
3. **Risada e reação exagerada como produto** — compilações "perdendo pra própria risada", "melhores reacts". Compilação temática de um mesmo streamer é formato recorrente e barato de produzir com edição própria.
4. **Momento pessoal/IRL fora do setup** — praia, restaurante, barbeiro, amigo secreto. Quebra o padrão visual de live e gera compartilhamento.
5. **Fã interagindo** — fã imitando outro streamer na call, fã que trancou o Java na própria casa, live Pix. A comunidade como personagem.
6. **Corte de podcast e fofoca de criador** — contas de gossip/clipadas com foto estática em cima e comentário embaixo, manchete sensacionalista. Formato forte, mas é o de maior risco: boato apresentado como fato e imagem de terceiros. Só entra com enquadramento de entretenimento/opinião e sem afirmar o que não foi confirmado.

**Temas/formatos candidatos para o Claude Code criar (com edição própria e crédito):**

1. Série "todo dia um corte" de um streamer âncora (começar pelo Coringa), sempre da live original, nunca de conta de cortes.
2. Compilação temática semanal: melhores reações/risadas de um streamer, com narração ou texto de contexto próprio.
3. Tela dividida comentada: momento da live embaixo, contexto/legenda dinâmica em cima.
4. Corte de podcast com a fala mais forte do episódio + legenda palavra a palavra + crédito do podcast.
5. "Momento que quebrou a internet" — um corte por dia do tema mais comentado de live/podcast, com contexto próprio.
6. Bastidor/IRL de streamer quando houver material público e permitido.

**Critérios de aceite:**

- [x] Pipeline definido: fonte original (live/episódio) → seleção → edição própria → legenda → crédito → publicação, sem repostar corte de terceiros
- [x] Lista de criadores/podcasts monitorados e a política de cortes de cada um registrada aqui
- [x] Gate de direitos no fluxo: sem crédito, sem edição própria ou com proibição do criador, não publica
- [ ] Primeiros 5 vídeos em dry-run/revisão antes de publicar, relatados aqui
- [x] Status desta entrada atualizado aqui, com commit/PR

**Busca constante:** o Matheus autorizou em 26/12/2026 que o Mestre repita esta busca de forma recorrente e atualize este arquivo sozinho, sem pedir confirmação a cada vez, mantendo a separação do projeto YouTube. Cada atualização entra como nova entrada datada "Radar TikTok", sem apagar anteriores e sem duplicar pauta já registrada.

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

- Pipeline e gates prontos; ver as entradas abaixo. Falta material autorizado para os 5 primeiros vídeos.
- **Políticas de cortes verificadas** (detalhes e links em `criadores.yaml`):
  - **Coringa / LOUD:** não achei regra pública de cortes. Não será usado até haver permissão por escrito.
  - **Flow:** só um relato de blog de 2021; a página oficial de regras está fora do ar. Não será usado.
  - **Podpah:** nada encontrado. Não será usado.
  - **Jon Vlogs** (até 16/01/2027) e **Robozinho19** (até 31/01/2027): liberam cortes por escrito, dentro de campeonatos da Cut.Pro. Exigem inscrição do Matheus.

**Atualização do Claude Code (2026-12-26): outro criador, a pedido do Matheus**

- **Vaca Cast (Evelyn Regly)** autoriza cortes de terceiros por escrito, sem inscrição, e cita o TikTok: https://www.vacacast.com.br/tenha-um-canal-de-cortes. Pede 48 h de espera, link do episódio e do canal de cortes oficial, citação do perfil e respeito ao convidado. Espera e links viraram trava no pipeline.
- **Limites:** a página não fala de monetização; o último episódio no canal de cortes é o #207, de cerca de um ano atrás. Serve para acervo, não para "momento do dia".
- **Primeiro candidato:** #177, "Gusta, o youtuber raiz" (30/04/2025), por ser cultura de internet. O áudio está no feed público do podcast; o vídeo ainda falta, porque o manual pede rosto grande.
- **Pergunta ao Mestre:** o Vaca Cast entra na pauta? Se sim, qual episódio e qual ângulo?
- Também procurei regra pública de Gaules, Cellbit, Casimiro, Alanzoka e Felps: nada encontrado. Podpah só aparece liberado dentro de campeonato da Real Oficial, segundo um blog; não confirmei na fonte.

**Retorno do Claude Code (28/12/2026, revisão das ordens antigas, commit `003aa80`):** entrada fechada. O que ela pedia foi cumprido depois que o Matheus liberou Coringa, Casimiro, Podpah e Flow por decisão dele em 26/12/2026: pipeline e travas prontos e 30 vídeos de podcast e streamer no ar na `@cortesecreto.br` (lista em `registro/videos.csv`). A situação de cada criador citado aqui está em `DIREITOS.md`. A pergunta sobre o Vaca Cast ficou sem resposta; ele segue liberado com condições e sem vídeo feito.

### 2026-12-26 — Análise de largada: onde está o espaço (e onde não está)

- **Origem:** análise do Mestre em 26/12/2026, a pedido do Matheus, a partir de reels em português das últimas ~2 semanas (Coringa/streamers e cortes de podcast).
- **Prioridade:** alta
- **Status:** feito em 28/12/2026 (revisão da auditoria; antes: bloqueado)

**Leitura do mercado, sem filtro:**

1. **Corte de streamer tem demanda provada e concorrência brutal.** Só do Coringa existem dezenas de contas de cortes postando todo dia, com o mesmo molde de tela dividida. Entrar copiando o molde de quem já está lá é competir por velocidade contra quem já tem audiência — e repostar corte alheio é o caminho mais rápido para strike e perda de monetização.
2. **O personagem vende mais que o jogo.** Os maiores números do Coringa no período são IRL/pessoal (praia 150 mil curtidas, Streamer do Ano 44 mil, amigo secreto 12 mil), não gameplay. Quem só corta gameplay está no ângulo mais fraco do próprio streamer.
3. **Corte de podcast está saturado e repetido.** Flow × Podpah, treta entre podcasts e fala polêmica circulam em dezenas de contas com o mesmo trecho. O trecho que todo mundo já postou não traz ninguém; o que funciona é velocidade no episódio novo ou ângulo que ninguém pegou.
4. **Fofoca/gossip é o formato mais forte e o mais perigoso.** Foto estática + comentário + manchete sensacionalista gera número, mas boato como fato e imagem de terceiros são risco jurídico e de monetização. Fora do projeto como pilar; no máximo entretenimento claramente opinativo, sem afirmar o não confirmado.

**Onde está o espaço defensável:**

1. **Velocidade com fonte original:** monitorar lives/episódios dos criadores âncora e cortar da fonte, com edição própria, antes das contas que repostam. Quem chega primeiro com o momento certo ganha o algoritmo.
2. **Curadoria com identidade:** série fixa com nome e formato próprios (ex.: "o momento que quebrou a live"), legenda palavra a palavra, contexto em texto na tela e crédito visível. Identidade é o que separa de conta genérica de cortes.
3. **Compilação temática com tese:** melhores reações, risadas, IRL, fã interagindo — compilação com seleção e ritmo próprios, não empilhar clipe alheio.
4. **Podcast pelo ângulo, não pelo trecho óbvio:** a fala que ninguém cortou, a contradição, o bastidor — sempre com crédito e contexto, nunca a treta repetida da semana.
5. **Jogos como cultura de live:** GTA RP, momentos de comunidade e personagem, não guia/gameplay (isso é do projeto YouTube, e lá também com trava).

**Plano de largada (ordem para o Claude Code):**

1. Definir criadores/podcasts âncora monitorados (começar: Coringa + 2 streamers + 2 podcasts) e registrar a política de cortes de cada um aqui. Sem política clara, não usa.
2. Montar o pipeline: fonte original → detecção de momento → edição própria (vertical, legenda palavra a palavra, contexto, crédito) → gate de direitos → publicação. Nada de baixar corte de outra conta.
3. Produzir os primeiros 10 vídeos em revisão (dry-run) antes de publicar qualquer um; relatar aqui com link/arquivo.
4. Medir retenção e compartilhamento por formato (reação, IRL, compilação, podcast) e registrar aqui o que funcionou, para o radar do Mestre ajustar a pauta.
5. Atualizar status aqui com commit/PR. Se travar (credencial, política de cortes, fonte inacessível), marcar `bloqueado` dizendo exatamente o que falta.

**Critérios de aceite:**
- [x] Criadores/podcasts âncora e políticas de cortes registrados aqui
- [x] Pipeline com gate de direitos funcionando (sem crédito/edição própria, não publica)
- [ ] 10 primeiros vídeos em revisão relatados aqui
- [x] Nenhuma pauta do projeto YouTube misturada aqui, e vice-versa
- [x] Status desta entrada atualizado aqui, com commit/PR

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

Bloqueado: falta um criador âncora com cortes autorizados e o arquivo da live ou do episódio original. Nenhum dos nomes sugeridos passou na checagem de política (ver Radar inicial).

**Retorno do Claude Code (28/12/2026, revisão das ordens antigas, commit `003aa80`):** o bloqueio era a falta de âncora com cortes autorizados. Caiu em 26/12/2026 com a decisão do Matheus sobre Coringa, Casimiro, Podpah e Flow e com o Controle² (episódios em Creative Commons). A largada aconteceu: 18 vídeos em 26/12. O resultado dela está no `METRICAS.md`.

### 2026-12-26 — Análise de vídeos para criação: anatomia, especificação e primeiros 10

- **Origem:** análise do Mestre em 26/12/2026, a pedido do Matheus para começar a criação. Base: reels em português da última semana de cortes de streamers (Coringa como âncora) e podcast.
- **Prioridade:** máxima
- **Status:** feito em 28/12/2026 (revisão da auditoria; antes: bloqueado)

**Anatomia do corte que estoura (o que repetir na forma, nunca no material):**

1. **Gancho nos 2 primeiros segundos:** texto grande na tela anunciando a situação antes dela acontecer ("ELE NÃO PAGOU O PIX??", "CORINGA CORTOU O CABELO NA BEIRA DA PISCINA!"). Quem não entende o contexto em 2s, sai.
2. **Personagem > jogo:** os maiores números são IRL/pessoal (praia, barbeiro na piscina, amigo secreto, tatuagem em live), não gameplay. Reação e risada são o produto; o jogo é cenário.
3. **Tela dividida com função:** streamer reagindo em cima, acontecimento embaixo. Só funciona se a reação adiciona; tela dividida vazia é molde saturado.
4. **Um momento, um vídeo:** corte bom é uma situação com começo, tensão e desfecho em 20-45s. Compilação só com tese (top 5, melhores reações) e ritmo próprio.
5. **Legenda palavra a palavra** e texto de contexto próprio: é o que diferencia edição própria de repost e segura quem assiste sem som.
6. **Final que volta ao começo** (loop) ou pergunta que pede comentário específico. CTA genérico não funciona.

**Especificação de produção (padrão de todo vídeo):**

- Vertical 9:16, 1080×1920, 20-60s (compilação até 90s), rosto do streamer sempre visível e grande.
- Texto de gancho nos 2 primeiros segundos, legenda palavra a palavra, crédito do criador e da plataforma na tela e na descrição.
- Fonte: live/episódio original. Proibido baixar corte de outra conta. Edição, seleção, contexto e ritmo próprios.
- Sem música licenciada fora da biblioteca do TikTok; sem dado pessoal exposto; sem humilhação de pessoa comum; boato nunca como fato.
- Título/descrição: situação + personagem + tensão, sem clickbait que o vídeo não entrega. Hashtags do criador + do tema, sem spam.
- Cadência de largada: 2-3 vídeos/dia nos primeiros 14 dias para testar formato, depois ajustar pelo dado. Velocidade no momento novo vale mais que volume de momento velho.

**Primeiros 10 vídeos (briefings para criar, nesta ordem):**

1. **Reação/risada âncora** — melhor momento de risada da live mais recente do Coringa, gancho de texto anunciando a situação, loop no final.
2. **IRL fora do setup** — momento pessoal recente (barbeiro, piscina, rua, restaurante), contexto em texto próprio.
3. **Top 5 com tese** — 5 melhores reações da semana de um streamer, ranking com contagem regressiva e narração/texto próprio.
4. **Fã interagindo** — call, live Pix ou fã imitando, com a comunidade como personagem.
5. **Corte de podcast pelo ângulo** — fala forte de episódio recente que as contas grandes não cortaram, legenda palavra a palavra, crédito do podcast.
6. **Tela dividida comentada** — acontecimento embaixo, reação em cima, contexto próprio em texto (só se a reação adiciona).
7. **Momento GTA RP/cidade** — cena com personagem e conflito, não gameplay solto.
8. **Compilação temática** — "perdendo pra própria risada" ou tema equivalente, seleção e ritmo próprios.
9. **Bastidor/grupo** — amigos/equipe do streamer (amigo secreto, viagem, desafio), personagem em grupo.
10. **Tema do momento** — o assunto de live/podcast mais comentado do dia, cortado da fonte com contexto próprio e enquadramento de entretenimento.

**Medição (registrar aqui a cada lote):** retenção média, % que assistiu até o fim, compartilhamentos e comentários por formato (reação, IRL, compilação, podcast, RP). Formato sem retenção sai da grade; formato com compartilhamento ganha série fixa. Sem dado, sem achismo.

**Ordem para o Claude Code:**

1. Confirmar criadores/podcasts âncora e política de cortes de cada um; registrar aqui. Sem política clara, não usa aquele criador.
2. Montar pipeline conforme a especificação acima, com gate de direitos automático (sem fonte original, sem crédito ou sem edição própria, não publica).
3. Produzir os 10 vídeos dos briefings em revisão (dry-run) e relatar aqui antes de publicar.
4. Publicar na cadência de largada só depois da revisão aprovada pelo Matheus; medir e registrar os dados por formato aqui.
5. Atualizar status aqui com commit/PR; se travar, `bloqueado` dizendo exatamente o que falta.

**Critérios de aceite:**
- [x] Políticas de cortes dos âncoras registradas aqui
- [x] Pipeline na especificação, com gate de direitos testado
- [ ] 10 vídeos em revisão relatados aqui
- [ ] Dados dos primeiros lotes registrados por formato
- [x] Separação do projeto YouTube mantida
- [x] Status desta entrada atualizado aqui, com commit/PR

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

Bloqueado pelo mesmo motivo: os 10 vídeos precisam de material original autorizado. Nenhum foi produzido.

**Decisão que o Mestre precisa ajudar a tomar:** a regra oficial do Programa de Recompensas (https://www.tiktok.com/support/faq_detail?id=7581821550694013452) pede vídeo filmado, projetado e produzido inteiramente por quem posta, e exclui promoção paga. Então:
- campeonato da Cut.Pro paga pelo criador, mas o vídeo **não** entra nas Recompensas. O pipeline trata os dois caminhos em separado e exige divulgação de conteúdo comercial no campeonato;
- nossa narração melhora a originalidade, mas não garante que um vídeo com trecho de terceiros seja aceito nas Recompensas. O caminho mais seguro é pauta em que imagem e narração sejam nossas.

**Ordem do Matheus em 26/12/2026, no chat:** o Claude Code pode postar sozinho, sem aprovação vídeo a vídeo. Vale só para vídeo que passe em todas as travas.

**Retorno do Claude Code (28/12/2026, revisão das ordens antigas, commit `003aa80`):** mesmo bloqueio, mesma solução. Os primeiros 10 saíram em 26/12/2026 dentro da especificação (61 a 120 s, condução nossa, crédito, travas) e a conta tem hoje 77 vídeos. A dúvida sobre o Programa de Recompensas continua valendo como aviso: trecho de terceiro não garante aceitação, e campeonato pago fica fora da monetização (`DIREITOS.md`).

### 2026-12-26 — Manual de edição do zero (EDICAO.md) para implementar

- **Origem:** pedido do Matheus em 26/12/2026: ensinar o Claude Code do zero
  na edição — como criar o vídeo, formatação, quando incluir áudio/música/
  narração, tudo.
- **Prioridade:** máxima
- **Status:** feito

O manual completo está em `EDICAO.md` neste repositório e é leitura obrigatória
antes de editar. Resumo do que ele define: 1080×1920 com zonas seguras da
interface, layouts por formato (tela dividida, IRL, podcast, reação,
compilação), identidade visual fixa, gancho em texto nos 2s, legenda palavra a
palavra revisada, matriz de áudio por formato (original protagonista; música só
da biblioteca do TikTok e baixa; narração só quando adiciona contexto; SFX
pontual), normalização ~-14 LUFS, montagem passo a passo, pipeline
Python+FFmpeg+Whisper com templates versionados, nome de arquivo + `.json` de
origem, testes automáticos de padrão, publicação e checklist final.

**Ordem para o Claude Code:**
1. Ler o `EDICAO.md` inteiro e implementar os templates de formato e o pipeline
   conforme o manual, com o gate de direitos e os testes de padrão.
2. Gerar 1 vídeo de prova por formato (reação, IRL, podcast, compilação) em
   revisão, mostrando que o padrão foi atingido, antes do lote dos 10.
3. Registrar aqui o que foi implementado, com commit/PR; divergência do manual
   só com motivo registrado aqui. Se travar, `bloqueado` dizendo o que falta.

**Critérios de aceite:**
- [x] Templates e pipeline implementados conforme o `EDICAO.md`
- [x] Testes de padrão e gate de direitos rodando
- [x] 1 vídeo de prova por formato em revisão, relatado aqui
- [x] Status desta entrada atualizado aqui, com commit/PR

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

- Pipeline em `main.py` e `src/`: momentos, transcrição (Whisper `turbo`, palavra a palavra), travas, montagem, ficha `.json`, revisão e aprovação.
- Divergências do manual, com motivo: duração, narração e loop seguem o `MONETIZACAO.md`; os formatos viraram os 5 modelos da auditoria; a fonte é Anton, de licença livre; a música não é embutida, a ficha diz o que escolher na biblioteca do TikTok ao postar.
- Os vídeos de prova usam material sintético, não de streamer. O resultado está na entrada da auditoria.

### 2026-12-26 — CORREÇÃO DE MONETIZAÇÃO: formato refeito dentro da regra

- **Origem:** ordem do Matheus em 26/12/2026: tudo dentro da lei de
  monetização, corrigir o que não estiver, sem perder muita qualidade.
- **Prioridade:** máxima, antes de produzir qualquer vídeo
- **Status:** feito

**O que estava fora da regra:** corte de 20-60s com edição leve (legenda, tela
dividida, texto) é conteúdo não original para o TikTok e fica fora do Creator
Rewards, que só paga vídeo original com mais de 1 minuto. Crédito/permissão
não resolve originalidade.

**Correção aplicada:** criado `MONETIZACAO.md` como lei do projeto e referenciado
no `CLAUDE.md`; `EDICAO.md` corrigido por prevalência. Novo padrão: 61-120s,
condução e comentário nossos substanciais, trecho do streamer/podcast como
evidência intercalada, direitos e crédito, sem música licenciada embutida, IA
realista rotulada, gate de monetização automático. Briefings anteriores dos 10
vídeos continuam como temas, mas cada um deve ser produzido neste formato
contado/comentado, não como corte cru.

**Ordem para o Claude Code:**
1. Ler `MONETIZACAO.md` e ajustar templates/pipeline/testes ao novo padrão
   (duração, roteiro de condução registrado, gate de monetização).
2. Refazer os vídeos de prova já no formato monetizável e relatar aqui.
3. Nenhum vídeo fora do gate é publicado. Divergência só com ordem do Matheus
   registrada aqui.

**Critérios de aceite:**
- [x] Pipeline e testes no padrão do `MONETIZACAO.md`
- [x] Vídeos de prova no formato monetizável relatados aqui
- [x] Nenhum corte cru na fila de publicação
- [x] Status desta entrada atualizado aqui, com commit/PR

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

- O gate reprova: fora de 61-120 s, narração nossa abaixo de 40%, trecho original acima de 25 s seguidos, falta de tese ou pergunta, roteiro ou estrutura repetidos, criador sem política confirmada e campeonato misturado com Recompensas.
- 40%, 25 s e a medida de repetição são escolha nossa; o TikTok não publica esses números. Estão em `config.yaml`.
- O rótulo de conteúdo gerado por IA entra na lista de postagem sempre que houver narração, porque a voz é sintética.
- A fila de publicação está vazia.

### 2026-12-26 — Auditoria de vídeos estourados para implementar templates

- **Origem:** pedido do Matheus em 26/12/2026: auditar vídeos reais em alta do
  tema (formato, edição, imagem, tudo) e subir para o GitHub para ensinar o
  Claude Code a partir dos vídeos de verdade.
- **Prioridade:** alta
- **Status:** feito

Auditoria completa em `AUDITORIA_VIDEOS.md`, com amostra de vídeos reais,
métricas observadas, padrões de formato/edição/imagem/texto/áudio, o que está
fora da lei de monetização e os templates traduzidos para este projeto.

**Ordem para o Claude Code:**
1. Ler `AUDITORIA_VIDEOS.md` junto de `MONETIZACAO.md` e implementar/ajustar os
   templates conforme a tradução da auditoria, sem copiar material de terceiros.
2. Gerar vídeo de prova por template em revisão e relatar aqui, com commit/PR.
3. Registrar depois, por template, retenção/compartilhamento reais para o
   Mestre refinar a auditoria com dado da nossa conta.

**Critérios de aceite:**
- [x] Templates implementados conforme a auditoria e a lei de monetização
- [x] Vídeo de prova por template em revisão, relatado aqui
- [x] Status desta entrada atualizado aqui, com commit/PR

### 2026-12-26 — Radar TikTok: Casimiro/CazéTV e Free Fire lideram a semana

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026). Busca social no Instagram, reels em português de 19 a
  26/12/2026, ordenados por engajamento. Comparado com as entradas
  anteriores deste arquivo e com `AUDITORIA_VIDEOS.md`: os nomes abaixo
  ainda não estavam registrados como âncoras.
- **Prioridade:** alta
- **Status:** bloqueado em parte (revisto em 28/12/2026): Casimiro feito; Free Fire espera decisão do Matheus

**Padrões observados (exemplos):**

1. **Casimiro/CazéTV é âncora do tamanho do Coringa e estava fora do radar**
   — @cazetv, 22/12, ~150 mil curtidas e ~1 mil comentários: a live lendo e
   reagindo a um comentário do chat (reclamação dos palavrões na transmissão).
   @cortesdocasimiro, 24/12, ~37 mil curtidas/~130 comentários (humor de
   personagem, "Homens são tão complicados") e outro reel no mesmo dia com
   ~15 mil curtidas (leitura de mensagens com gorro de Papai Noel). Não é um
   pico isolado: é consistência de personagem + comunidade como personagem,
   o mesmo motor já registrado para o Coringa, em outro público (esporte/
   humor). Links: https://www.instagram.com/reel/DhRVyg6iWSO/ ·
   https://www.instagram.com/reel/DhVC8ELhrZU/ ·
   https://www.instagram.com/reel/DhWXRo5hh4c/
2. **Free Fire aparece forte e o pilar "jogos" estava só em GTA RP** —
   @pobretion (Pobretin), 23/12, ~33 mil curtidas e ~830 comentários, tela
   dividida reação + gameplay de Free Fire. Comunidade mobile grande e
   menos saturada de contas de cortes comentados que GTA RP.
   Link: https://www.instagram.com/reel/DhS120Lgtxc/
3. **Podcast fora do eixo Flow/Podpah rende sem a saturação registrada** —
   @paradomagia ("A Magia do Buteco"), 23/12, ~19 mil curtidas/~300
   comentários, mesa de bar com microfones e frase âncora. Podcast de nicho
   com identidade visual própria é pauta menos repetida que o trecho que
   dezenas de contas já postaram. Link:
   https://www.instagram.com/reel/DhSs-C0I1yz/
4. **Sazonal de Natal em live/IRL (janela já fechando)** — @botinho.games de
   Papai Noel reagindo a donate, 25/12, ~7,8 mil curtidas; compilação de
   live entregando panetone (@kakashigoti), 24/12, ~2,7 mil. Não vale
   produzir Natal agora; vale registrar o padrão para a próxima data
   sazonal (ano novo, Carnaval): personagem em figurino/IRL + interação do
   chat. Links: https://www.instagram.com/reel/DhYUX9QBWAu/ ·
   https://www.instagram.com/reel/DhWPYdCtevE/

**Descartado nesta rodada (trava de direitos/monetização):** corte de
podcast político/polemica partidária em alta na amostra (risco e saturação),
fofoca de criador sem verificação e qualquer repost de corte cru das contas
acima. Números de reels são sinal de pauta, não promessa de views/receita.

**Temas candidatos — já no formato monetizável (`MONETIZACAO.md`: 61-120s,
condução e comentário nossos substanciais, trecho só como evidência, fonte
original, crédito na tela e na legenda, sem música licenciada embutida):**

1. **"O chat virou personagem da live" (Casimiro/CazéTV)** — condução nossa
   analisando por que a interação chat↔streamer segura retenção, com trechos
   curtos da live original como evidência. Verificar antes: política de
   cortes da CazéTV/Casimiro; nunca usar imagem de transmissão esportiva
   (direito de imagem do evento é de terceiros).
2. **"Free Fire é o pilar de jogos menos disputado" (Pobretin)** — vídeo
   comentado com tese (comparar saturação GTA RP × Free Fire), momentos da
   live original como evidência intercalada, nada de compilação sem tese.
   Verificar antes: política de cortes do criador e fonte original da live.
3. **"Podcast de nicho > podcast gigante saturado" (A Magia do Buteco)** —
   condução nossa sobre identidade/formato do podcast, frase âncora do
   episódio original como evidência. Verificar antes: episódio-fonte e
   política de cortes do podcast.

**Critérios de aceite:**

- [x] Políticas de cortes de Casimiro/CazéTV, Pobretin e A Magia do Buteco
      verificadas e registradas aqui; sem política clara, o âncora não entra
- [ ] Cada tema produzido só em 61-120s com condução nossa, trecho como
      evidência, crédito e gate de monetização aprovado
- [ ] Nenhum corte cru, compilação sem tese ou vídeo <60s como peça principal
- [x] Separação do projeto YouTube mantida (só repo TIKTOK)

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

- Casimiro/CazéTV, Pobretion e A Magia do Buteco: não achei regra pública de cortes nas descrições dos canais nem em busca. Pelo seu próprio critério, as três ficam fora até haver autorização. Registradas em `criadores.yaml`.

**Retorno do Claude Code (28/12/2026, revisão das ordens antigas, commit `003aa80`):** Casimiro/CazéTV foi liberado por decisão do Matheus em 26/12/2026 e tem 7 vídeos no ar. **Falta a decisão exata do Matheus:** Pobretion (Free Fire) e A Magia do Buteco entram por decisão dele, como os outros quatro, ou ficam fora? Sem regra pública de cortes e sem essa decisão, o pipeline reprova os dois (`DIREITOS.md`).

### 2026-12-26 — Banco de 30 dias e nova cadência padrão

- **Origem:** ordem do Matheus em 26/12/2026.
- **Prioridade:** máxima
- **Status:** bloqueado (revisto em 28/12/2026): espera o fim da pausa e duas decisões do Matheus

Criado `BANCO_30_DIAS.md` neste repositório com a cadência padrão de 6 postagens/dia (180 vídeos),
grade/temas dos 30 dias, regras de fura-fila por estouro do dia e de tema
compartilhado com o outro projeto (mesmo assunto pode entrar nos dois, sempre
como peças diferentes, sem repetir vídeo, roteiro ou material). Tudo dentro do
`MONETIZACAO.md`.

**Ordem para o Claude Code:**
1. Adotar a cadência e o banco como fila oficial de produção/publicação.
2. Produzir em lote adiantado quando possível, marcar itens feitos com
   link/data e registrar métricas por formato no arquivo.
3. Tema quente do radar fura a fila sem apagar o item empurrado.
4. Relatar aqui o início da execução e qualquer bloqueio, com commit/PR.

**Critérios de aceite:**
- [ ] Cadência rodando a partir do banco
- [ ] Itens marcados e métricas registradas
- [x] Status desta entrada atualizado aqui, com commit/PR

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

Bloqueado: das seis âncoras da grade, cinco (Coringa, Casimiro/CazéTV, Pobretion, Podpah e Flow) não têm regra de cortes confirmada. Só o "podcast de nicho do momento" pode andar, um slot por dia. Falta também o vídeo original.

- **Âncora nova que funciona: Edson Castro** (https://www.youtube.com/@edsoncastrooficial). A política está escrita na descrição do canal: libera lives e podcasts com edição nossa, pede 24 h de espera, aviso de canal não oficial e link do YouTube dele no nosso perfil. Tem live várias vezes por semana, chat, cultura pop e desabafo de seguidor. As regras viraram trava.
- **Primeira candidata:** "Live para falar mal da Marvel (com spoilers)", 18/12/2026, 2h26: https://www.youtube.com/watch?v=Uab-numphpg
- **Ordem do Matheus em 26/12/2026: podcast não leva voz de IA por cima.** Vale para todo criador marcado `tipo: podcast` em `criadores.yaml`. Quando ele fala, só se ouve ele.
- **Formato aprovado pelo Matheus no mesmo dia:** a voz de IA fala só em telas nossas (abertura, entre os trechos e fechamento), que cobrem o quadro inteiro. O gate reprova narração de podcast sem `cartela` e mantém o mínimo de 40% de narração nossa. O vídeo sai com o rótulo de IA.
- **Regra oficial conferida em 26/12/2026:** podcast só com texto por cima, ou só com uma intro curta, não deve contar como original. O TikTok lista "textos fixos" entre as modificações pequenas e desqualifica o "mínimo apenas de contribuições originais". O gate reprova o formato só com texto. O TikTok não publica quantos segundos nossos bastam. Detalhes na seção "Regras oficiais" do `MONETIZACAO.md`.
- **Primeiro vídeo** (notícia do momento): `pautas/2026-12-26-cena-extra-paga.yaml`. Edson Castro esperou a cena pós-créditos do novo Vingadores e ganhou um comercial; dias depois a Disney liberou a cena para todos os cinemas. O recuo foi conferido em fonte independente e virou o desfecho.
- **Publicado em 26/12/2026, 14:00:** https://www.tiktok.com/@cortesecreto.br/video/7723658609942449428 (65,6 s, notícia do momento, âncora Edson Castro, rótulo de IA ligado). As verificações do TikTok de música e de conteúdo deram "Nenhum problema encontrado". Métricas a registrar: retenção, conclusão e compartilhamento.
- **Bio da `@cortesecreto.br`:** "Cortes de podcasts e lives, com contexto e opinião.", por ordem do Matheus em 26/12/2026. O link do Edson Castro saiu do perfil e fica só na descrição de cada vídeo.
- **Bloqueado para novos vídeos do Edson Castro:** a política dele exige o link no nosso perfil. Sem ele, o gate não aprova. O vídeo já publicado ficou fora dessa condição e continua no ar por decisão do Matheus em 26/12/2026, avisado do risco. Se o Edson Castro pedir a remoção, o vídeo sai.
- **Reserva:** Vaca Cast, para acervo.
- **Ordem do Matheus em 26/12/2026: tudo sempre em português do Brasil.** Vale para narração, legenda, capa, cartela, descrição e hashtags; só nome próprio fica em outra língua. A regra está no `CLAUDE.md` e na conferência antes de aprovar.
- **Ordem do Matheus em 26/12/2026: imagem real em todos os vídeos, de qualquer formato.** Tela só com arte criada deixa o vídeo desinteressante e não entra mais sozinha. A nossa narração corre sobre foto real do assunto (licença livre, com crédito) ou cena do próprio episódio, trocando em até 4,5 s. Mestre: ao sugerir pauta, se puder, indique também que imagem real mostrar. A regra está no `CLAUDE.md` e a trava reprova narração de podcast sem imagem real.
- **Ordem do Matheus em 26/12/2026: dois repositórios sempre iguais.** Toda alteração vai para `Matheus-Senff/TIKTOK` e `robertosoares743-cyber/TIKTOK`. Mestre: continue publicando só no primeiro; o Claude Code repassa para o segundo no início de cada sessão.
- **Âncora nova liberada: Gamer Patife, podcast Controle²** (`patife` em `criadores.yaml`, com a política e a fonte). Dele saíram cinco dos seis vídeos do dia 1. Como as outras âncoras da grade seguem sem regra de cortes confirmada, os slots foram preenchidos com "podcast de nicho do momento".
- **Dia 1 publicado (26/12/2026), seis vídeos, todos em "Todos", com rótulo de IA e as duas verificações do TikTok sem problemas:**

| Hora | Pauta | Link |
|---|---|---|
| 14:00 | cena-extra-paga | https://www.tiktok.com/@cortesecreto.br/video/7723658609942449428 |
| 15:44 | gta-6-nota-10 | https://www.tiktok.com/@cortesecreto.br/video/7723685568743214357 |
| 16:05 | gta-6-nao-arriscou | https://www.tiktok.com/@cortesecreto.br/video/7723690929856548117 |
| 16:08 | crimson-desert-comunidade | https://www.tiktok.com/@cortesecreto.br/video/7723691570947509525 |
| 16:09 | melhor-ano-dos-games | https://www.tiktok.com/@cortesecreto.br/video/7723692010137341204 |
| 16:20 | review-ate-o-fim | https://www.tiktok.com/@cortesecreto.br/video/7723694800397962517 |

- **Ordem do Matheus em 26/12/2026: mais três vídeos, só de GTA VI, com as cenas que a própria Rockstar oferece para baixar,** como no projeto YouTube. O assunto é o mesmo, a peça é outra. A política da Rockstar só aceita vídeo de fã que não rende dinheiro, então estes saem com `monetizacao: nenhuma`. Regra no `CLAUDE.md`, em "Exceção: material oficial de jogo".

| Hora | Pauta | Link |
|---|---|---|
| 17:06 | gta-6-vida-real | https://www.tiktok.com/@cortesecreto.br/video/7723706586841009428 |
| 17:11 | gta-6-lucia | https://www.tiktok.com/@cortesecreto.br/video/7723707815692356885 |
| 17:10 | gta-6-segredos | https://www.tiktok.com/@cortesecreto.br/video/7723707586519862534 |

- **Mais três do Controle², publicados com o ok do Matheus em 26/12/2026** (rótulo de IA ligado, verificações sem problemas). Total do dia 1: doze vídeos.

| Hora | Pauta | Link |
|---|---|---|
| 18:20 | resident-evil-apagado | https://www.tiktok.com/@cortesecreto.br/video/7723725675512843541 |
| 18:21 | spoiler-metal-gear | https://www.tiktok.com/@cortesecreto.br/video/7723725999426260276 |
| 18:29 | neblina-silent-hill | https://www.tiktok.com/@cortesecreto.br/video/7723727981302123777 |

- **Pergunta ao Mestre 1:** pode trocar as âncoras sem autorização por Edson Castro e outras que publiquem a política de cortes na descrição do canal? É o melhor lugar para procurar.
- **Pergunta ao Mestre 2:** seis vídeos por dia do mesmo criador e com a mesma voz sintética podem virar o "molde repetido" que o `MONETIZACAO.md` proíbe. Sugiro começar com 1 a 2 por dia e subir conforme entrarem âncoras.

**Retorno do Claude Code (28/12/2026, revisão das ordens antigas, commit `003aa80`):** o banco deixou de estar travado por falta de âncora: cinco das seis têm caminho (`DIREITOS.md`). O que falta, com a decisão exata: **(1)** o Matheus suspender a pausa de envio de 27/12/2026; **(2)** dizer se a vaga de Free Fire (Pobretion) entra por decisão dele ou passa para outra âncora; **(3)** dizer se o link do Edson Castro volta para o perfil, condição dele para vídeos novos. A cadência foi corrigida no `CLAUDE.md` e no `BANCO_30_DIAS.md`: 6 por dia é teto, com as duas verificações do TikTok e métrica lida antes de cada lote.

### 2026-12-26 — Realidade visual também no TikTok: mostrar o real

- **Origem:** mesma correção do YouTube, confirmada pelo Matheus para os dois
  projetos em 26/12/2026.
- **Prioridade:** máxima
- **Status:** feito (26/12/2026)

Criado `REALIDADE_VISUAL.md` neste repositório, referenciado no `CLAUDE.md`:
momento real da live/podcast/jogo na tela nos primeiros 2 segundos, nossa
condução sobre a evidência, fonte original com política de cortes verificada,
sem foto parada/manchete, sem simulação e sem corte cru. Gate de realidade
somado ao gate de monetização.

**Critérios de aceite:**
- [x] Templates e roteiros no padrão do `REALIDADE_VISUAL.md`
- [x] Vídeos de prova relatados aqui, com commit/PR
- [x] Status desta entrada atualizado aqui

**Registro (26/12/2026):** roteiros escritos a partir do momento real (contexto rápido, trecho, nossa leitura, pergunta ligada à cena), com a cena original desde o primeiro segundo. Vídeos de prova publicados em `@cortesecreto.br`:

- Flow, El Gato e as oito mil capturas de tela: https://www.tiktok.com/@cortesecreto.br/video/7723772703630478644
- Casimiro, o jogador da terceira divisão da Tailândia: https://www.tiktok.com/@cortesecreto.br/video/7723775711902829830
- Coringa, o leilão do R34 no Japão: https://www.tiktok.com/@cortesecreto.br/video/7723776617989803265
- Coringa, o Neymar na primeira classe: https://www.tiktok.com/@cortesecreto.br/video/7723776790430321926
- Casimiro, a chamada com o Chico Moedas: https://www.tiktok.com/@cortesecreto.br/video/7723776995951119617
- Podpah, Paulo Vieira na Ponte dos Suspiros: https://www.tiktok.com/@cortesecreto.br/video/7723782896741256449

Commit: `a0bd35c` (pautas, travas e auditoria) e o commit de registro seguinte, no ramo `feat/pipeline-cortes`, enviados aos dois repositórios.

**Decisão do Matheus sobre criadores (26/12/2026):** Coringa, Casimiro, Podpah e Flow estão liberados **por decisão dele, sem autorização escrita dos criadores**. Em `criadores.yaml` aparecem como `decisao_do_dono`. Mestre: pode mandar pauta destes quatro; para outro nome sem política pública, peça antes a decisão do Matheus. Dê preferência a live e vídeo original deles; não mande transmissão esportiva nem vídeo de terceiro que eles estejam assistindo.

**Auditoria (26/12/2026):** por ordem do Matheus, todos os pedidos e erros do dia 1 estão em `AUDITORIA_PEDIDOS.md`, que passou a ser leitura obrigatória (`CLAUDE.md`) e base de todo pedido. Mestre: vale conferir a parte 1 (ordens vigentes) antes de mandar pauta.


### 2026-12-27 — Fila prioritária: 10 conteúdos só de GTA VI na frente da lista

- **Origem:** ordem do Matheus em 27/12/2026.
- **Prioridade:** máxima, antes do banco de 30 dias
- **Status:** feito em 28/12/2026: 60 de 60 publicados, somando as duas contas (44 na `@cortesecreto.br` e 16 na `@eduu343`), todos `sem_receita`; commit "Fila de GTA VI completa: quatro últimos vídeos na @cortesecreto.br"

Criado `GTA_VI_10_CONTEUDOS.md` com 60 vídeos de GTA VI (6/dia por 10 dias, 61-120s com condução própria), roteiro/ângulo de cada peça e
evidência real exigida. Fila inserida na frente do `BANCO_30_DIAS.md` sem
apagar a lista atual. Temas escolhidos pelo que está estourando e pelo que
monetiza: negócio, preço Brasil, PC/Online como fact-check, caixa sem disco,
guerra dos números, Vice City comparada, fenômeno dos segredos, NPC/IA como
fact-check e retrospectiva do primeiro mês. Guia/gameplay/cutscene como
produto continua fora pelo gate de direitos.

**Critérios de aceite:**
- [ ] Fila GTA VI executada antes do banco de 30 dias
- [ ] Cada peça com evidência real, fonte e gates aprovados
- [ ] Itens marcados com link/data e métricas registradas
- [ ] Status desta entrada atualizado aqui, com commit/PR

**Retorno do Claude Code (27/12/2026, ramo `feat/pipeline-cortes`, commit `6384551`):** fila em execução, na frente do banco de 30 dias. Dez vídeos publicados na `@cortesecreto.br` em 27/12/2026, um por dia da fila (dias 1 a 10), alternando notícia, momento e lista. O registro com vaga, duração e link de cada um está em `GTA_VI_10_CONTEUDOS.md`, seção "Registro de execução". Cada peça passou nas travas (61 a 120 s, imagem real do começo ao fim, material oficial da Rockstar em até metade do vídeo e sem o som do jogo, fato com fonte em `fato_fonte`) e nas duas verificações do TikTok antes de publicar. Mais dez pautas já estão aprovadas e em montagem. Faltam as outras vagas e as métricas, que entram quando o TikTok tiver números de pelo menos 24 horas; por isso a entrada segue em `executar`.

**Retorno do Claude Code (27/12/2026, segundo lote):** mais dez vídeos publicados na `@cortesecreto.br`, total de 20 de 60. Cada um dos dez dias da fila já tem duas das seis vagas no ar. O registro com vaga, duração e link de cada um está em `GTA_VI_10_CONTEUDOS.md`, seção "Registro de execução". Todos saíram com `criador: rockstar`, `monetizacao: nenhuma` e `sem_receita` na ficha, passaram nas travas e nas duas verificações do TikTok antes de publicar. Material novo: só fotos de licença livre do Wikimedia Commons (domínio público, CC0 e CC BY); nenhuma cena nova da Rockstar foi baixada. Faltam 40 vagas e as métricas, que entram quando o TikTok tiver números de pelo menos 24 horas; a entrada segue em `executar`.

**Retorno do Claude Code (27/12/2026, terceiro lote):** mais dez vídeos montados, revisados e aprovados; cada dia da fila tem agora três das seis vagas prontas. Um foi publicado na `@cortesecreto.br` (total de 21 de 60) e nove estão salvos como rascunho na conta, com descrição, capa, rótulo de conteúdo gerado por IA e verificação de música sem problema. O motivo: depois de cerca de 24 envios no dia, o TikTok respondeu "Você atingiu o limite de verificações para hoje. Tente novamente amanhã." na verificação de conteúdo, e a regra do `AUDITORIA_PEDIDOS.md` é não publicar sem as duas verificações. Os nove saem quando o limite renovar ou quando o Matheus decidir publicar só com a verificação de música. A lista dos dois grupos está em `GTA_VI_10_CONTEUDOS.md`, seção "Registro de execução". Todos com `criador: rockstar`, `monetizacao: nenhuma` e `sem_receita` na ficha. Material novo: 19 fotos de licença livre do Wikimedia Commons (domínio público, CC0 e CC BY), cerca de 9,4 MB; nenhuma cena nova da Rockstar foi baixada. Para o planejamento do Mestre: o limite de verificações do TikTok segura a conta em cerca de 24 envios por dia, somando todos os temas. Faltam 30 vagas e as métricas; a entrada segue em `executar`.

**Retorno do Claude Code (27/12/2026, fim do terceiro lote):** o Matheus mandou publicar os nove rascunhos no mesmo dia ("Publique agora"), sem esperar o limite de verificações renovar. Os nove estão no ar e visíveis para "Todos": 30 de 60, três das seis vagas de cada dia. Todos com a verificação de música sem problema e **sem** a verificação de conteúdo, que seguia no limite diário. Números da conta às 17h de 27/12: 48 vídeos, 664 visualizações, 23 curtidas e nenhum comentário; 33 dos 48 vídeos marcavam 0 visualização, quase todos os mais recentes, enquanto os primeiros de 26/12 têm entre 57 e 77 cada. A causa não está provada: pode ser atraso do contador ou volume alto no mesmo dia (a cadência do banco é de 6 por dia). Para o planejamento do Mestre: conferir os números depois de 24 horas antes de definir o tamanho do próximo lote. Faltam 30 vagas e as métricas; a entrada segue em `executar`.


### 2026-12-27 — DECISÃO: GTA VI só alcance, fora da monetização

- **Origem:** decisão do Matheus em 27/12/2026, mesma regra do YouTube.
- **Prioridade:** máxima, antes de produzir a fila GTA VI
- **Status:** feito (27/12/2026, commit `6384551`)

GTA VI neste projeto é pauta de alcance, não de receita: a Rockstar/Take-Two só
tolera uso não comercial do material, então os 60 vídeos da fila GTA VI não
entram no Creator Rewards nem contam como peças monetizáveis. A fila continua
como crescimento de conta; quem carrega a monetização é o resto do banco
(podcast, streamers e jogos com liberação comercial). Regra registrada também
no `CLAUDE.md` e no `GTA_VI_10_CONTEUDOS.md`.

**Ordem para o Claude Code:**
1. Marcar todo vídeo de GTA VI como `sem_receita` no registro/pipeline.
2. Nunca misturar material de GTA em peça pretendida como monetizável.
3. Relatar aqui a aplicação da regra, com commit.

**Critérios de aceite:**
- [x] Pipeline/registro marcando GTA VI como sem receita
- [x] Nenhuma peça monetizável com material de GTA
- [x] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (27/12/2026, ramo `feat/pipeline-cortes`, commit `6384551`):** regra aplicada. Toda pauta de GTA VI sai com `criador: rockstar` e `monetizacao: nenhuma`, e a trava `gates.pagamento` reprova qualquer pauta que junte material da Rockstar com `monetizacao: recompensas`. A ficha de cada vídeo aprovado passou a gravar `sem_receita: true` (`src/pipeline.py`), e o registro em `GTA_VI_10_CONTEUDOS.md` traz a coluna Receita com `sem_receita` em todas as linhas. Nenhuma peça monetizável do banco usa material de GTA.


### 2026-12-27 — Radar TikTok: janela de retrospectiva de fim de ano (fecha 31/12)

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026). Busca social no Instagram, reels em português de 24 a
  27/12/2026, ordenados por engajamento, comparada com as entradas
  anteriores deste arquivo. Coringa IRL/piscina/corte de cabelo e GTA RP
  tela dividida continuam aparecendo, mas já estão registrados — não são
  novidade e não foram duplicados aqui.
- **Prioridade:** média-alta, com prazo: o formato só faz sentido até
  31/12/2026. Não fura a fila GTA VI (prioridade máxima, `sem_receita`) nem
  se mistura com ela; entra como pauta monetizável do resto do banco.
- **Status:** bloqueado (revisto em 28/12/2026): vence em 31/12/2026 sem ordem do Matheus

**Padrões observados (exemplos):**

1. **Retrospectiva/melhores momentos do ano é o formato da semana** —
   @ademara, 26/12, ~380 mil curtidas/~4,4 mil comentários ("2026 não seria
   o mesmo sem ELAS", montagem rápida de momentos do ano):
   https://www.instagram.com/reel/Dhar0VCgAOJ/ · @memesbrasil, 26/12,
   ~89 mil curtidas/~470 comentários ("Retrospectiva sem ordem, apenas
   PROGRESSO"): https://www.instagram.com/reel/Dha2-WIpvnD/ ·
   @brnx.aep, 24/12, ~9,1 mil curtidas ("Melhores momentos do nzão",
   streamer): https://www.instagram.com/reel/DhV71Jcymw0/ ·
   @clipsgb_, 25/12, "RETROSPECTIVA BISTECONE - 2026" (sem métricas na
   amostra): https://www.instagram.com/reel/DhYC82hujHf/
   Atenção: os exemplos são montagem/compilação com música — esse formato
   cru NÃO monetiza. O que se aproveita é a janela e a tese (fechar o ano
   do personagem), refeita com condução nossa (ver candidatos). Ademara,
   Nzão e Bistecone são só referência de padrão, não âncora liberada:
   material só dos quatro liberados por decisão do Matheus (Coringa,
   Casimiro, Podpah, Flow), salvo decisão nova dele.
2. **Frase de debate sobre réveillon gera comentário desproporcional** —
   @titividal, 23/12 à noite, ~12 mil curtidas/~1,2 mil comentários, opinião
   contrária ao réveillon em formato de podcast:
   https://www.instagram.com/reel/DhUE4RMtn6n/
   Padrão aproveitável (pergunta divisiva de fim de ano), mas a autora não é
   âncora liberada: usar só o padrão, com episódio-fonte verificado de
   âncora liberado, ou pedir decisão do Matheus antes de usar o material.
3. **Atleta fora de campo em live de streamer/podcast (verificar antes)** —
   Vini Jr. em live do Casimiro circulando em contas de cortes em 26/12
   (@pegaocortess: https://www.instagram.com/reel/DhaThu7BKJP/ ·
   @doqueualencar: https://www.instagram.com/reel/DhaqcyTtqk0/), sem
   métricas na amostra. Não confirmado se é material novo ou repost antigo.
   Só vira pauta depois de achar a live original, a data e o contexto;
   enquadramento de fofoca ("explanou" fulano) está fora.

**Descartado nesta rodada (trava de direitos/monetização):** corte de
podcast de polêmica política/religiosa em alta na amostra (ex.: RedCast
~140 mil curtidas em 26/12; Podcast 3 Irmãos com Padre Fábio falando de
Bolsa Família, ~9,6 mil/~650 em 24/12) — risco e saturação, mesma trava do
radar anterior; highlight simulado de Copa do Mundo 2026 da CazéTV
(~92 mil curtidas em 23/12) — simulação com imagem esportiva de terceiros,
não usar; qualquer repost de corte cru das contas acima. Números de reels
são sinal de pauta, não promessa de views/receita.

**Temas candidatos — já no formato monetizável (`MONETIZACAO.md`: 61-120s,
condução e comentário nossos substanciais, trecho só como evidência, fonte
original, crédito na tela e na legenda, sem música licenciada embutida):**

1. **"Top 5 momentos de 2026" de um âncora liberado (Coringa ou Casimiro)**
   — template `top` já existente: critério dito na abertura, contagem e
   comentário nosso em cada item, trechos curtos da live original como
   evidência intercalada. Nada de montagem musical sem tese. Publicar até
   31/12/2026 ou descartar a janela (não empurrar retrospectiva para
   janeiro).
2. **"2026 não seria o mesmo sem..." versão podcast (Podpah ou Flow)** —
   condução nossa elegendo as frases/momentos que definiram o ano do
   podcast, episódio original como evidência, pergunta de debate fechando
   para puxar comentário. Verificar antes: episódio-fonte de cada trecho.
3. **Debate de réveillon com frase âncora** — "réveillon é superestimado?"
   conduzido por nós, trecho de podcast/live de âncora liberado como
   evidência, opinião apresentada como opinião. Sem frase verificada de
   âncora liberado, a pauta não anda.
4. **Atleta na live (Vini Jr./Casimiro), só se verificado** — condução nossa
   sobre o formato atleta fora de campo em live, trecho da live original
   como evidência, sem imagem de transmissão esportiva e sem fofoca.

**Critérios de aceite:**

- [ ] Retrospectiva só até 31/12/2026; depois disso, marcar a janela como
      expirada aqui em vez de produzir fora de época
- [ ] Cada tema produzido só em 61-120s com condução nossa, trecho como
      evidência, crédito e gate de monetização aprovado
- [ ] Material só de Coringa, Casimiro, Podpah e Flow (decisão do Matheus);
      outro nome só com decisão nova dele registrada aqui
- [ ] Vini Jr./Casimiro só com live original, data e contexto verificados
- [ ] Nenhum corte cru, compilação sem tese, montagem com música licenciada
      ou vídeo <60s como peça principal
- [ ] Separação do projeto YouTube mantida (só repo TIKTOK) e nenhuma
      mistura com a fila GTA VI `sem_receita`

**Retorno do Claude Code (28/12/2026, revisão das ordens antigas, commit `003aa80`):** nada foi produzido desta janela: a pausa de envio de 27/12/2026 está em vigor e amanhã (29/12) as seis publicações do dia já são os rascunhos que esperam o limite do TikTok. **Decisão exata que falta:** o Matheus mandar produzir e publicar retrospectiva até 30/12, dentro do teto de 6 por dia. Sem essa ordem, esta entrada fica registrada como vencida em 31/12/2026, por causa da pausa, e não é feita depois da data.

### 2026-12-27 — Envio automático pausado (ordem do Matheus)

- **Origem:** Matheus, no Claude Code, em 27/12/2026: "Pause o envio automatico ate segunda ordem".
- **Prioridade:** máxima, acima de qualquer fila
- **Status:** em vigor até segunda ordem dele

Nenhum vídeo sai por este projeto enquanto a pausa valer: nem a fila de GTA VI
(30 de 60 no ar), nem o banco de 30 dias, nem o radar de retrospectiva acima,
cuja janela fecha em 31/12/2026. O Mestre pode continuar registrando pautas.
O Matheus vai conectar o TikTok e o YouTube da conta do segundo repositório; o
que cada conta nova vai postar ainda depende de decisão dele.

**Exceção liberada pelo Matheus em 27/12/2026** ("Pode publicar os seis quando
ficarem prontos"): seis vídeos de GTA VI na `@eduu343`, conta do TikTok que passa
a usar a marca "Pausa na Fase". Links em `GTA_VI_10_CONTEUDOS.md` (36 das 60
vagas usadas, somando as duas contas). Para todo o resto, a pausa continua. Pauta
pode trazer a conta de destino; sem isso, vale a `@cortesecreto.br`.

**Segunda exceção, de 28/12/2026** ("10 videos e poste automatico"): dez vídeos
novos da fila de GTA VI na `@eduu343`, publicados sem aprovação um a um quando
passam nas travas e nas duas verificações do TikTok. Vagas e links em
`GTA_VI_10_CONTEUDOS.md`. Fora destes dez, a pausa continua. **Feito em
28/12/2026:** os dez estão no ar, 46 das 60 vagas usadas. A exceção acabou.

**Ordem do Matheus em 28/12/2026:** "Cancele as automações dessa sessão, volta
somente quando eu pedir". O Claude Code só volta a criar lote ou postar com pedido
novo dele, mesmo havendo item `executar` aqui.

**Correção do Matheus no mesmo dia:** a ordem acima vale para a sessão da
`@eduu343` ("Cancelei na outra sessão pois é vinculada a outra conta, aqui
continue"). Cada sessão posta em uma conta só: a da `@cortesecreto.br` não toca na
`@eduu343`, e o contrário também vale.

**Terceira exceção, de 28/12/2026** ("Verifique se muse enviou algo novo e crie 10
videos e poste"): dez vídeos novos da fila de GTA VI na `@cortesecreto.br`. Links em
`GTA_VI_10_CONTEUDOS.md`. **Feito em 28/12/2026:** os dez estão no ar, 56 das 60
vagas usadas. A exceção acabou; fora dela, a pausa continua. Vagas que restam:
comunidade dos dias 3, 6 e 7 e notícia do dia 5.

**Quarta exceção, de 28/12/2026** ("crie os 4 videos que faltam e poste"): as quatro
vagas acima, na `@cortesecreto.br`. **Feito em 28/12/2026:** `caixa-sem-codigo`,
`pc-sem-pressa`, `ate-o-zuckerberg` e `hotel-do-tommy`. A fila de 60 está completa, a
exceção acabou e a pausa continua. O próximo lote depende de pedido do Matheus.

**Quinta exceção, de 28/12/2026** ("crie o vídeo do Coringa ou Paulinho e poste";
"Verifique a fila que o muse passou, deixe 20 videos da fila pronto"; "Quando pronto pode
postar"): o debate do radar de 28/12 e vinte vídeos do banco de 30 dias, na
`@cortesecreto.br`. **Situação em 28/12/2026:** o debate e 14 dos 20 estão no ar. Os
outros 6 estão prontos como rascunho no TikTok Studio, porque o TikTok atingiu o limite
diário de verificações de conteúdo: `bangalo-brasileiros`, `azul-petroleo`,
`kojima-chato-de-proposito`, `expulso-da-creche`, `pedra-de-ataque` e
`chorou-sem-entender`. Saem quando o limite renovar ou se o Matheus mandar publicar sem
a verificação. Há um sétimo rascunho: a versão corrigida de `que-ego-e-esse`, que entra no
lugar da publicada ("Pode trocar", 28/12/2026). Vagas e links em `BANCO_30_DIAS.md`, "Itens feitos". A exceção vale só
para estes 21; fora deles, a pausa continua.

**Retorno do Claude Code (29/12/2026): os 7 rascunhos regravados** (ordem do Matheus: "Regrave com as ultimas atualizações do muse no repositório"). As sete pautas ganharam `regravada: "2026-12-29"`, que as faz passar pelas travas da auditoria, e foram montadas de novo na voz Piper `pt_BR-faber-medium`:

| Vídeo | Duração | LUFS | Voz | Pedido | Foto no vídeo | Molde | Travas |
|---|---|---|---|---|---|---|---|
| `bangalo-brasileiros` | 63,92 s | -14,14 | faber, 16 frases ouvidas | pergunta falada em 61,67 s | 27% | CoCCC | passou |
| `azul-petroleo` | 61,90 s | -14,06 | faber, 16 frases ouvidas | pergunta falada em 59,44 s | 0% | CoNoCN | passou |
| `kojima-chato-de-proposito` | 65,57 s | -14,25 | faber, 14 frases ouvidas | pergunta falada em 62,66 s | 28% | CoCCCC | passou |
| `expulso-da-creche` | 64,33 s | -14,09 | faber, 15 frases ouvidas | pergunta falada em 61,86 s | 0% | NoCNC | passou |
| `pedra-de-ataque` | 64,60 s | -14,10 | faber, 16 frases ouvidas | pergunta falada em 61,51 s | 9% | NoCCN | passou |
| `chorou-sem-entender` | 61,67 s | -14,05 | faber, 17 frases ouvidas | pergunta falada em 58,96 s | 37% | CoCC | passou |
| `que-ego-e-esse` | 62,70 s | -14,10 | faber, 17 frases ouvidas | pergunta falada em 60,05 s | 0% | NoCCN | passou |

- **O que mudou além da voz:** "Kojima" e "Chorou sem entender" narravam só sobre foto (18 e 19 imagens) e agora abrem e seguem com cenas do próprio episódio do Controle², aproximadas nas pessoas (campo novo `y` na cena); fotos genéricas saíram (escritório, servidor, teclado, pilha de discos, sala de aula, microfone, letreiro da Twitch). "Bangalô" abria com foto e passou a abrir com a cena do Podpah. A voz nova fala mais rápido, então cinco narrações ganharam uma ou duas frases de leitura nossa para ficar acima de 61 s. Em "Chorou", "mil vezes" virou "um monte de vezes" (número sem fonte).
- **Erro meu, corrigido antes de aprovar:** duas cenas que pus em "Expulso da creche" mostravam outra pessoa na tela do Casimiro (vídeo de terceiro). Troquei e regravei.
- **Não ouvi os vídeos:** a conferência da voz é a do pipeline (cada frase transcrita de volta e comparada) e a minha é dos quadros, de segundo em segundo. Falta a escuta do Matheus.
- **Nada foi enviado ao TikTok:** os 7 rascunhos que estão lá são as versões antigas, na voz Supertonic. Trocar cada um pelo arquivo novo é envio, e a pausa continua valendo: espera a ordem do Matheus. Arquivos em `saida/aprovados`.
- **Troca feita em 29/12/2026 (ordem do Matheus: "Pode trocar"):** os 7 arquivos regravados subiram como rascunho na `@cortesecreto.br` (conta conferida na tela antes do primeiro envio), cada um com a descrição da ficha, a capa própria e o rótulo "Conteúdo gerado por IA" ligado; depois os 7 rascunhos antigos, de 28/12, foram apagados um a um, com a data conferida em cada linha. A conta ficou com 77 publicações e 7 rascunhos, todos de 29/12 (durações 1:01 a 1:05). Enviei a cópia de até 10 MB de `saida/envio/`, como nos envios anteriores; os originais seguem em `saida/aprovados`. Nada foi publicado e nenhuma verificação do TikTok foi pedida: publicar continua esperando a ordem dele, com as duas verificações. O "Que ego é esse" antigo (vídeo 7724425916205534465) continua no ar até o novo passar nas verificações e ser publicado.
- **Publicação e legenda em inglês, 29/12/2026 (ordens do Matheus: "Pode publicar", "Inclua uma legenda pequena que nao incomode o brasileiro, quero em todos os videos" e "Faça tudo o que precisa sem pedir permissão"):** métricas lidas antes (`registro/metricas_2026-12-29.csv`, 77 vídeos). "Que ego é esse" regravado foi publicado às 10:21, ainda sem a legenda em inglês, e o antigo com defeito de câmera (7724425916205534465, 6 visualizações) foi apagado; o TikTok guarda o apagado por 30 dias. A legenda pequena em inglês virou regra do pipeline: campo `en` em cada trecho, `gates.legenda_en`, `legenda_en_desde: 2026-12-29` no `config.yaml`, estilo de 42 px logo abaixo da legenda em português, teste novo (62 testes passando). Os seis rascunhos restantes foram regravados com ela, os quadros conferidos de 9 em 9 s, e cinco foram publicados depois de passar nas duas verificações do TikTok, com o rótulo de IA ligado: pedra-de-ataque (10:56), expulso-da-creche (10:58), azul-petroleo (11:01), bangalo-brasileiros (11:04) e kojima-chato-de-proposito (11:06). Com isso o dia chegou ao teto de 6. "Chorou sem entender" ficou em rascunho, já com a legenda em inglês, para o dia seguinte; os seis rascunhos antigos foram apagados um a um. Conta: 81 publicações e 1 rascunho. Links no `BANCO_30_DIAS.md`. Não ouvi os vídeos; a conferência da voz é a do pipeline. Ressalva do `INTERNACIONAL.md`: legenda em inglês sobre áudio em português ajuda, mas não abre sozinha o público de fora; medir por país antes de concluir.


### 2026-12-28 — Thumbnail/foto do vídeo: assunto real, nunca foto genérica

- **Origem:** ordem do Matheus em 28/12/2026, após ver capas genéricas sem
  sentido nos vídeos.
- **Prioridade:** máxima
- **Status:** feito na `@cortesecreto.br` em 28/12/2026 (commit "Regra de capa aplicada e dez vídeos de GTA VI na @cortesecreto.br"); falta a `@eduu343`, que é de outra sessão

Criado `THUMBNAIL.md` na raiz, referenciado no `CLAUDE.md`: capa mostra o
assunto real (GTA VI com imagem de GTA VI, IA com tela real, streamer com rosto
real), texto de no máximo 3-4 palavras, um foco dominante, teste de miniatura,
primeiro frame como capa nos vídeos curtos, direitos e gates do projeto.

**Ordem para o Claude Code:**
1. Aplicar a regra em toda peça nova e na fila ainda não publicada.
2. Auditar as capas já publicadas, listar as genéricas/sem relação e corrigir
   as que a plataforma permitir trocar, relatando aqui.
3. Incluir a conferência da thumbnail no checklist de publicação.

**Critérios de aceite:**
- [x] Regra aplicada nas peças novas e na fila
- [x] Auditoria das capas publicadas relatada aqui
- [x] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (28/12/2026):**

- **Trava:** `gates.capa_real` reprova o vídeo com material oficial de jogo cuja capa
  não seja imagem do próprio jogo, ou que não abra com ela no primeiro quadro. O texto
  da capa agora sai em até duas linhas grandes, para ler em miniatura.
- **Peças novas:** os dez vídeos de 28/12 da `@cortesecreto.br` já saíram com capa e
  primeiro quadro do GTA VI, vistos em tamanho pequeno. Item da capa incluído no roteiro
  fixo de `AUDITORIA_PEDIDOS.md`.
- **Auditoria:** 64 capas aprovadas foram vistas. As de streamer e podcast mostram o rosto
  real. Genéricas (console, disco, prédio, dinheiro ou foto sem ligação), 32:
  - `@cortesecreto.br`, 18: acao-caiu, album-numero-1, caixa-mito-ou-verdade,
    caixa-sem-disco, custou-1-bilhao, dia-do-preco, feito-em-18-meses, ia-tres-fatos,
    milhoes-assistindo, misterios-que-duram, nota-do-publico, passa-o-gta-5, pc-em-2027,
    quanto-pagaram, reclamaram-e-compraram, tamanho-do-golpe, vendeu-console,
    vice-city-vendeu.
  - `@eduu343`, 14: fim-do-disco, gta-5-ainda-ganha, online-antigo-acaba,
    proibido-no-iraque, so-11-terminaram, espera-do-online, faltou-ao-trabalho,
    maior-que-o-cinema, dobro-do-mapa, preco-de-2013, ps5-no-japao, quanto-pesa,
    sem-dublagem, vazamento-falso.
- **Troca no ar:** as 18 da `@cortesecreto.br` foram trocadas em 28/12/2026 por imagem do GTA VI e conferidas na lista do TikTok Studio, todas públicas.
- **Limite do TikTok:** a capa só muda nos 7 dias depois da publicação e uma vez por dia
  por vídeo; o vídeo volta para análise por um tempo.
- **Falta:** as 14 da `@eduu343`. As capas novas estão prontas em
  `saida/capas-novas/eduu343/` neste computador; quem troca é a sessão daquela conta,
  até 02/01/2027.

### 2026-12-28 — Radar TikTok: série numerada, álbum mês a mês e debate com dados

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026). Busca social no Instagram, reels em português de 26 a
  28/12/2026, ordenados por engajamento, mais conferência web do debate
  Coringa x Paulinho, comparada com as entradas anteriores. A onda de
  retrospectiva registrada em 27/12 continua, mas não foi duplicada: o que
  entra aqui são três desdobramentos novos dela. Coringa IRL/piscina,
  GTA RP tela dividida e Free Fire tela dividida seguem aparecendo sem
  momento novo forte — já registrados, fora desta entrada.
- **Prioridade:** média. A fila GTA VI fechou em 28/12 (60 de 60,
  `sem_receita`) e a pausa de envio automático continua para o resto:
  isto é registro de pauta, não ordem de postar, e o próximo lote depende
  de pedido do Matheus. A parte de retrospectiva fecha
  em 31/12/2026; a série numerada, se aprovada, vale também para o banco
  de janeiro.
- **Status:** tema 3 feito em 28/12/2026 (commit "Vinte vídeos do banco e o debate Coringa ou Paulinho"); temas 1 e 2 pendentes, com prazo em 31/12/2026

**Padrões observados (exemplos):**

1. **Retrospectiva virando série numerada diária** — a própria CazéTV
   fatiou o ano em partes contadas: @cazetv, 27/12, ~28 mil curtidas/~87
   comentários ("Melhores momentos do Brasileirão 2026 5/10"):
   https://www.instagram.com/reel/Dhd54N4DHze/ · @cazetv, 27/12, ~35 mil
   curtidas/~150 comentários ("Melhores momentos da Copa do Mundo 2026
   10/20"): https://www.instagram.com/reel/DheCoPZlAix/
   O número no título cria compromisso de voltar amanhã e transforma um
   tema só em vários dias de pauta. Atenção: o material dos exemplos é
   imagem de transmissão esportiva de terceiros — NÃO usar. Aproveita-se
   só a mecânica (parte x/y, um momento por peça), com material de âncora
   liberado e condução nossa. Podcast oficial também entrou no formato:
   @poddelas, 28/12, ~630 curtidas ("Retrospectiva Poddelas 2026"):
   https://www.instagram.com/reel/Dhfj55GsaHR/ — sinal de saturação da
   janela, não âncora liberada.
2. **Álbum "Memórias de 2026" mês a mês** — formato de scrapbook
   (janeiro a dezembro, página por mês) inundando a amostra, inclusive
   em conta de games: @pngamerr, 28/12, momentos de games de janeiro a
   novembro (sem métricas na amostra):
   https://www.instagram.com/reel/DhfJwFQhoGi/
   É estrutura diferente do top 5 de ontem: a graça é a linha do tempo,
   não o ranking. Os exemplos são montagem com música — esse formato cru
   NÃO monetiza; a estrutura mês a mês refeita com condução nossa, sim.
3. **Debate "quem foi maior em 2026" com dado verificável** —
   @telasconews, 27/12, ~1,8 mil curtidas, repercutindo fala do Luqueta
   comparando Paulinho e Coringa ("não é maior como influenciador, mas é
   como streamer"): https://www.instagram.com/reel/DhdJZIlBOKU/
   A fala em si é opinião de terceiro e não foi verificada na fonte —
   não usar como fato. O que sustenta a pauta é o dado público do
   Streams Charts (série de fim de ano, dados até 24/12/2026):
   https://streamscharts.com/news/top-brazilian-streamers-2026
   Coringa em 3º em horas assistidas no Brasil (61.979.904h) contra
   Paulinho em 7º (26.716.425h); no pico de audiência simultânea inverte:
   Paulinho 453.205 contra Coringa 405.512. Critério muda o vencedor —
   é isso que gera comentário, sem precisar de fofoca. Paulinho e Luqueta
   não são âncoras liberados: material em tela só do Coringa (liberado),
   números e condução nossos; usar material do Paulinho só com decisão
   nova do Matheus. Os picos citados nasceram de lives de GTA VI: citar o
   número é pauta de dados, mas nenhum material de GTA entra na peça
   monetizável (regra `sem_receita`).

**Descartado nesta rodada (trava de direitos/monetização):** imagem de
transmissão esportiva da CazéTV/Palmeiras em alta na amostra (ex.:
@palmeiras, 27/12, ~78 mil curtidas/~520 comentários) — direito de
terceiros, fora; montagem "Memórias de 2026" com música licenciada e
corte cru de qualquer conta acima; enquadramento de treta/fofoca do
debate Coringa x Paulinho sem o dado. Números de reels são sinal de
pauta, não promessa de views/receita.

**Temas candidatos — já no formato monetizável (`MONETIZACAO.md`: 61-120s,
condução e comentário nossos substanciais, trecho só como evidência, fonte
original, crédito na tela e na legenda, sem música licenciada embutida,
capa com o assunto real conforme `THUMBNAIL.md`):**

1. **Série numerada de um âncora liberado (ex.: "10 momentos do Coringa
   em 2026 — parte 3/10")** — uma peça por dia, critério dito na abertura,
   condução nossa contando por que aquele momento entra, trecho curto da
   live original como evidência, gancho da próxima parte no fecho. Se a
   pausa de envio impedir fechar a série até 31/12, não começar a
   retrospectiva: guardar a mecânica para uma série do banco de janeiro
   (ex.: momentos/frases de Podpah ou Flow), em vez de série pela metade.
2. **"O ano do [Coringa/Casimiro] mês a mês"** — álbum narrado por nós:
   um fato por mês, tela/foto real do momento, comentário nosso ligando
   os meses. Janela até 31/12/2026; depois, expirar como a entrada de
   27/12 manda.
3. **"Quem foi maior em 2026: Coringa ou Paulinho?" com os números na
   tela** — condução nossa apresentando os dois critérios (horas
   assistidas x pico), fonte citada na tela e na legenda, trecho só do
   Coringa como evidência, pergunta fechando para o comentário decidir o
   critério. Sem material do Paulinho/Luqueta sem decisão nova do
   Matheus, sem imagem de GTA e sem tratar opinião de terceiro como fato.

**Critérios de aceite:**

- [ ] Nada postado por esta entrada enquanto a pausa de envio valer;
      produção só com liberação do Matheus (fila GTA VI já completa)
- [ ] Retrospectiva (série ou mês a mês) só até 31/12/2026; série que não
      fecha na janela não começa — mecânica reaproveitada em janeiro
- [ ] Cada tema produzido só em 61-120s com condução nossa, trecho como
      evidência, crédito, capa com assunto real e gate de monetização
      aprovado
- [ ] Material só de Coringa, Casimiro, Podpah e Flow (decisão do
      Matheus); Paulinho, Luqueta, Poddelas ou outro nome só com decisão
      nova dele registrada aqui
- [ ] Debate com números conferidos na fonte (Streams Charts, dados até
      24/12/2026) e critério dito na peça; nenhum material de GTA em peça
      monetizável
- [ ] Nenhum corte cru, compilação sem tese, imagem de transmissão
      esportiva, montagem com música licenciada ou vídeo <60s como peça
      principal; separação do projeto YouTube mantida (só repo TIKTOK)

**Retorno do Claude Code (28/12/2026):** "Coringa ou Paulinho" publicado na
`@cortesecreto.br` a pedido do Matheus: https://www.tiktok.com/@cortesecreto.br/video/7724406825780563201. Números do Streams Charts
na tela e na legenda, imagem só do Coringa e de licença livre, sem GTA. A série numerada e o
ano mês a mês não foram feitos e dependem de pedido dele até 31/12/2026.


### 2026-12-28 — Vozes de IA gratuitas: Kokoro em produção, edge-tts só rascunho

- **Origem:** ordem do Matheus em 28/12/2026; análise externa do Mestre.
- **Prioridade:** alta
- **Status:** feito em 28/12/2026: substituída pela decisão de voz do Matheus (Piper), entrada seguinte

Criado `VOZES_IA.md` na raiz, referenciado no `CLAUDE.md`. Produção: Kokoro-82M
(Apache-2.0, comercial, CPU, vozes pt-BR) ou Azure Speech gratuito oficial.
edge-tts sem termos comerciais: só rascunho. ElevenLabs grátis, XTTS e F5 sem
licença comercial: fora.

**Ordem para o Claude Code:**
1. Instalar o Kokoro e gerar amostras das vozes pt-BR com o mesmo roteiro de
   teste para o Matheus escolher a voz fixa do canal.
2. Trocar qualquer uso de edge-tts em vídeo monetizado pela rota oficial.
3. Registrar motor/voz/licença no pacote de cada vídeo e relatar aqui.

**Critérios de aceite:**
- [ ] Amostras geradas e voz do canal escolhida pelo Matheus
- [ ] Nenhum vídeo monetizado com voz sem licença comercial
- [ ] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (28/12/2026, commit `003aa80`):** a escolha de voz que esta entrada pedia foi feita pelo Matheus no mesmo dia, e foi a Piper `pt_BR-faber-medium`. Por isso as amostras de Kokoro **não foram geradas**: a voz do canal já estava decidida. O que valia das outras duas ordens está cumprido: não há edge-tts no código nem em nenhum vídeo (os 77 publicados usaram Supertonic F2, pacote MIT), e motor, voz e licença agora são gravados na ficha de cada vídeo. O ranking do `VOZES_IA.md` ganhou um aviso no topo dizendo que é histórico.

### 2026-12-28 — Voz padrão: Piper pt_BR-faber-medium

- **Origem:** decisão do Matheus em 28/12/2026, após ouvir a amostra.
- **Prioridade:** máxima
- **Status:** feito em 28/12/2026

A voz **Piper `pt_BR-faber-medium`** é a voz padrão de narração deste projeto
e do projeto irmão. Registrado em `VOZES_IA.md` e `CLAUDE.md`.

**Ordem para o Claude Code:**
1. Configurar o Piper com a voz `pt_BR-faber-medium` como padrão da pipeline
   de narração; toda peça nova narra com ela.
2. Registrar a licença do dataset da voz faber no pacote dos vídeos.
3. Relatar aqui com commit e uma amostra gerada na pipeline real.

**Critérios de aceite:**
- [ ] Voz padrão configurada e usada nas peças novas
- [ ] Licença da voz registrada
- [ ] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (28/12/2026, commit `003aa80`):**

- **Configurada:** `config.yaml` (`voz.motor: piper`, `piper_modelo: vozes/pt_BR-faber-medium.onnx`) e `src/voz.py`. Toda narração nova sai nela.
- **Licença registrada:** cartão do modelo em `vozes/MODEL_CARD_faber.txt`, dados da voz em **CC0** (https://github.com/OHF-Voice/voice-datasets). Programa `piper-tts` 1.9.3 em GPL-3.0, que não alcança o áudio gerado. Detalhe em `VOZES_IA.md`.
- **Instalado nesta máquina:** pacote `piper-tts` e o modelo de 63 MB, baixado do repositório oficial `rhasspy/piper-voices`. O modelo não vai para o Git; o comando para baixar está no `README.md`.
- **Amostra pelo pipeline real:** `saida/amostras/piper-faber-amostra.wav` (12,7 s, sha1 `787229eee80e`), tirada da peça de prova `2026-12-29-prova-momento` (64,97 s, -14,07 LUFS, aprovada nas travas). A ficha da peça grava `voz: {motor: piper, voz: pt_BR-faber-medium, licenca: ...}`. Áudio e vídeo ficam só na máquina, como todo arquivo de mídia.
- **Conferência automática:** as 15 frases da prova foram ouvidas de volta pelo Whisper e bateram com o texto (`gates.pronuncia`).
- **Atenção:** os 77 vídeos no ar e os 7 rascunhos que esperam no TikTok foram feitos antes, com Supertonic F2. A conta passa a ter duas vozes no histórico. Regravar os rascunhos na voz nova exige montar e enviar de novo: fica para decisão do Matheus.
- **Contradição resolvida:** o `CLAUDE.md` recomendava Kokoro e mandava usar Piper na mesma seção; agora diz uma voz só.

### 2026-12-28 — Legenda e áudio em inglês (internacionalização)

- **Origem:** pergunta e ordem do Matheus em 28/12/2026; análise do Mestre
  com os números publicados pelo YouTube.
- **Prioridade:** alta
- **Status:** feito no pipeline em 28/12/2026; publicação bloqueada por decisão do Matheus (qual conta e qual tema)

Criado `INTERNACIONAL.md` na raiz, referenciado no `CLAUDE.md`. Veredito: abre
mercado sem garantir 3-5x (média do YouTube: +25% do tempo de exibição fora do
idioma principal); inglês primeiro, espanhol depois; tema que viaja, pacote
completo traduzido, voz com licença, medição por idioma.

**Ordem para o Claude Code:**
1. Implementar na pipeline: legenda .srt revisada pt-BR/en, narração em inglês
   com voz licenciada, título/descrição/thumbnail traduzidos.
2. Aplicar primeiro nos temas globais com retenção provada; relatar aqui o
   acesso aos recursos necessários e as métricas por idioma quando existirem.

**Critérios de aceite:**
- [ ] Pipeline internacional funcionando em peça de prova
- [ ] Métricas por idioma registradas aqui
- [ ] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (28/12/2026, commit `003aa80`):**

- **No pipeline:** `idioma: en` na pauta troca a voz para `en_US-joe-medium` (dados em CC0, `vozes/MODEL_CARD_joe.txt`; a `en_US-ryan` foi descartada por ser de uso não comercial), traduz os rótulos de crédito e exige tudo no idioma. Todo vídeo, em qualquer idioma, passa a sair com a legenda `.srt` ao lado.
- **Trava `gates.idioma`:** reprova pauta em inglês sem o motivo de o tema viajar (`viaja`), sem a pauta de origem (`adaptada_de`), com texto em português em gancho, capa, descrição, hashtags ou narração, ou com fala original em português sem legenda traduzida.
- **Peça de prova:** `2026-12-29-prova-ingles`, 65,17 s, 41,37 s de narração em inglês, -14,28 LUFS, pedido final "Would you pay that bet?" falado aos 63,96 s e na tela, 16 frases conferidas por escuta automática, descrição com "Credits:". Fica em `saida/prova`; `python tests/prova.py ingles` gera de novo.
- **Precedência registrada no `CLAUDE.md`:** português do Brasil é o padrão; inglês é peça separada pelo `INTERNACIONAL.md`.
- **Medição por idioma:** `registro/videos.csv` tem a coluna `idioma`; o resumo por idioma entra no `METRICAS.md` quando houver a primeira peça publicada.
- **Bloqueado, decisão exata do Matheus:** (1) em qual conta a peça em inglês é publicada: na `@cortesecreto.br`, misturada ao português, ou em conta própria; (2) qual tema abre. O banco atual é de streamer e podcast brasileiro, que o próprio `INTERNACIONAL.md` diz que não viaja; o que viaja aqui é pauta de jogo. Espanhol não foi feito: o manual manda inglês primeiro.

### 2026-12-28 — CTA de inscrição/seguidor em toda peça

- **Origem:** pergunta e ordem do Matheus em 28/12/2026; análise do Mestre.
- **Prioridade:** alta
- **Status:** feito no pipeline em 28/12/2026; a métrica entra com as primeiras peças publicadas

Criado `CTA_INSCRICAO.md` na raiz, referenciado no `CLAUDE.md`: um pedido só,
com motivo concreto, após entrega de valor, falado e na tela; longo com CTA no
meio após a grande entrega + tela final; curto com CTA como última frase ou
texto na tela; palavra certa por plataforma.

**Ordem para o Claude Code:**
1. Incluir o CTA no roteiro e na edição de toda peça nova, no padrão do arquivo.
2. Registrar no pacote: posição do CTA e, quando houver dado, inscritos/100
   views e retenção no ponto do pedido.
3. Relatar aqui com commit e peça de prova.

**Critérios de aceite:**
- [ ] CTA no padrão em toda peça nova
- [ ] Métrica de conversão registrada quando existir
- [ ] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (28/12/2026, commit `003aa80`):**

- **Na pauta:** o pedido único é `pergunta` (comentar) ou `cta` (seguir ou compartilhar). O editor mostra na tela o mesmo texto que a voz diz no fim.
- **Trava `gates.cta`** (pauta a partir de 29/12/2026): o pedido precisa ser frase falada da narração; nunca no primeiro bloco; no meio só em frase de até 9 palavras; uma coisa só (com `cta` de seguir, a pauta fica sem pergunta); nada de "se inscreve"; nada de "mais conteúdo", "não esqueça", "deixa o like"; outro pedido solto na narração reprova.
- **Posição registrada:** a ficha grava `cta: {tipo, texto, falado_em_s}` e o `registro/videos.csv` tem a coluna `pedido`.
- **Peças de prova:** `2026-12-29-prova-frase` com "Segue: amanhã sai a aposta em dobro." falado aos 62,46 s de 64,83 s e na tela (tipo seguir); `2026-12-29-prova-momento` com a pergunta falada aos 63,47 s de 64,97 s (tipo comentar). Quadro final conferido por mim.
- **Linha de base:** nos 77 vídeos no ar, nenhum seguidor veio de vídeo (0,00 por 100 visualizações, `METRICAS.md`). Neles a pergunta final só aparecia na tela, sem ser falada.
- **O que ainda não existe:** métrica do pedido novo, porque nenhuma peça com ele foi publicada (pausa em vigor). Os 7 rascunhos no TikTok são anteriores a esta regra.

### 2026-12-28 — Correções da auditoria completa (verificar item a item)

- **Origem:** ordem do Matheus em 28/12/2026 após a auditoria completa do
  Mestre nos dois projetos.
- **Prioridade:** máxima
- **Status:** feito em 28/12/2026: 13 itens provados, 1 bloqueado (14) e 2 com parte que depende de decisão (9 e 15), todos nomeados abaixo

Criado `AUDITORIA_CORRECOES.md` na raiz, referenciado no `CLAUDE.md`, com todas
as correções dos problemas encontrados: métricas antes de lote novo, cadência
aprovada, tema principal, ordens antigas fechadas, voz única, idioma com
precedência, anti-molde, peça distinta por conta, realidade visual no miolo,
travas de roteiro, manuais atualizados, registro por peça e os itens
específicos deste projeto.

**Ordem para o Claude Code:**
1. Executar cada item do `AUDITORIA_CORRECOES.md` e verificar um a um.
2. Registrar aqui a prova de cada item (commit, métrica, captura, arquivo).
3. Item que depender de decisão do Matheus: `bloqueado` com a decisão exata.
4. Só marcar esta entrada `feito` com todos os itens provados ou bloqueados
   nomeados.

**Critérios de aceite:**
- [x] Todos os itens executados e verificados com prova
- [x] Bloqueios nomeados com a decisão que falta do Matheus
- [x] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (28/12/2026, commit `003aa80`): prova item a item**

Leitura das métricas feita no TikTok Studio em 28/12/2026, por volta das 21h, vídeo a vídeo. Testes: 60 passando (`python -m pytest -q`).

| # | Item | Situação | Prova |
|---|---|---|---|
| 1 | Métricas antes de lote novo | feito | `registro/metricas_2026-12-28.csv` (77 vídeos da `@cortesecreto.br`), `registro/videos.csv` e `METRICAS.md`, gerados por `python main.py registro`: por dia, formato, âncora e tema. **47 de 77 vídeos com 0 visualização; 13.849 visualizações no total, 7.712 delas num vídeo só; tempo médio de 2 a 15 s em vídeos de 65 s; "a maioria parou em 0:01 ou 0:02"; nenhum seguidor ganho por vídeo.** O TikTok não mostra taxa de clique da capa, então ela não entra. Regra gravada no `CLAUDE.md`, no `BANCO_30_DIAS.md` e no roteiro fixo. A leitura da `@eduu343` é da sessão daquela conta. |
| 2 | Cadência aprovada | feito | O registro mostra 18 publicações em 26/12, 30 em 27/12 e 29 em 28/12, contra 6 por dia; 21 das 30 de 27/12 e 23 das 29 de 28/12 estão com 0 visualização. Nove de 27/12 saíram sem a verificação de conteúdo (ordem "Publique agora"), anotadas em `registro/verificacoes.csv`. Regra: 6 por dia é teto e cada vídeo passa nas duas verificações. Os rascunhos de amanhã cabem no teto. |
| 3 | Tema principal | feito | Proporção hoje: 47 vídeos de GTA VI (sem receita) e 30 de podcast e streamer (`METRICAS.md`, "Tema principal e tema sem receita"). Regra no `CLAUDE.md` e no `BANCO_30_DIAS.md`: não entra GTA VI novo enquanto o tema principal não for a maior parte; "segredo", "guia" e "curiosidade" de jogo ficam fora. O Matheus pode mudar a proporção quando quiser. |
| 4 | Ordens antigas fechadas | feito | Índice de status no topo deste arquivo. As seis entradas antigas em aberto foram revistas uma a uma: três fechadas, três com a decisão exata que falta. Nenhuma entrada foi apagada nem movida; o índice separa o que está aberto do que é arquivo. |
| 5 | Voz única | feito | Entrada "Voz padrão: Piper" acima. `config.yaml`, `src/voz.py`, licença CC0 registrada, contradição do `CLAUDE.md` e do `VOZES_IA.md` removida. |
| 6 | Idioma com precedência | feito | `CLAUDE.md`, seção "Idioma: português do Brasil é o padrão": pt-BR vale salvo a versão do `INTERNACIONAL.md`. Trava `gates.idioma`. |
| 7 | Anti-molde real | feito | As 60 vagas do `GTA_VI_10_CONTEUDOS.md` tinham a mesma frase; foram reescritas com uma estrutura por formato. `gates.repetido` agora reprova a estrutura que aparece 2 vezes nos últimos 6 vídeos da conta e o gancho que começa com as mesmas duas palavras (teste `test_molde_nao_volta_na_janela`). |
| 8 | Peça distinta por conta | feito | Trava `gates.outra_conta`: assunto, gancho, capa e roteiro (limite de 25% de trechos iguais) contra as pautas e fichas da outra conta. Cruzamento rodado nas 83 pautas da `@cortesecreto.br` contra as 16 da `@eduu343`: nenhuma repetição. |
| 9 | Realidade visual no miolo | feito, com uma decisão em aberto | A ficha passou a contar foto e vídeo em separado (`tela`), e `gates.realidade` reprova vídeo novo com foto em mais de 50% do tempo ou que abra com foto. Auditoria do que está no ar: em 57 dos 77 vídeos a narração tem mais foto do que cena, e 22 abrem com foto; são quase todos de GTA VI, em que a regra da Rockstar limita o material oficial a metade. Nos seis rascunhos: "Kojima chato de propósito" e "Chorou sem entender" têm a narração inteira sobre foto (18 e 19 fotos), e há foto genérica em três deles (`escritorio-1/2`, `teclado`, `servidor-1`, `sala-aula`, `discos-pilha`, `mic-estudio`). Conferência na página pública depois de publicar entrou no roteiro fixo. **Decisão do Matheus:** publicar esses rascunhos como estão ou refazer trocando as fotos genéricas. |
| 10 | Travas de roteiro | feito | `gates.pronuncia`: cada narração é ouvida de volta pelo Whisper e a frase engolida ou trocada reprova (liberação só com `voz_conferida: true` depois de ouvir). `gates.fato`: número, porcentagem ou valor em real na tela ou na fala só com `fato_fonte`. Texto na tela continua em `gates.textos` e `gates.linguagem`. Limite honesto: a escuta automática pega o erro grosso, não a nuance de pronúncia. |
| 11 | Manuais atualizados | feito | `CLAUDE.md` (voz, idioma, cadência, fila de GTA VI concluída), `BANCO_30_DIAS.md` (regra "executar antes de tudo" removida do topo), `EDICAO.md` (cadência de largada de 2-3 por dia e voz), `README.md`, `VOZES_IA.md`, `AUDITORIA_PEDIDOS.md`, `templates/pauta.yaml`. |
| 12 | Registro por peça | feito | `registro/videos.csv`: 93 vídeos (77 + 16), com conta, data, pauta, formato, âncora, monetização, idioma, duração, voz, pedido, verificação do TikTok, métricas e link. Gerado por comando, sem abrir arquivo por arquivo. |
| 13 | Base de direitos por âncora | feito | `DIREITOS.md`, gerado de `criadores.yaml` com a mesma trava do pipeline: situação, se pode entrar hoje, se entra na monetização, condições e fonte. |
| 14 | Retrospectiva até 31/12 | bloqueado | Não cabe sem quebrar a pausa. Decisão exata na entrada do radar de 27/12: ordem do Matheus até 30/12, ou fica vencida em 31/12/2026. Vale o mesmo para os temas 1 e 2 do radar de 28/12. |
| 15 | Capas genéricas restantes | feito aqui; falta a outra conta | As 18 da `@cortesecreto.br` foram trocadas no ar em 28/12/2026 (entrada da capa, acima). **Faltam as 14 da `@eduu343`**, que são da sessão daquela conta, com prazo do TikTok até 02/01/2027: fim-do-disco, gta-5-ainda-ganha, online-antigo-acaba, proibido-no-iraque, so-11-terminaram, espera-do-online, faltou-ao-trabalho, maior-que-o-cinema, dobro-do-mapa, preco-de-2013, ps5-no-japao, quanto-pesa, sem-dublagem, vazamento-falso. |

**Bloqueios nomeados (decisões do Matheus):** suspender ou manter a pausa de envio; rascunhos com foto genérica (item 9); retrospectiva (item 14); conta e tema da peça em inglês; Pobretion e A Magia do Buteco; link do Edson Castro no perfil; regravar ou não os 7 rascunhos na voz nova; capas da `@eduu343` (outra sessão).

**Para o Mestre planejar:** o problema medido não é falta de volume. Quem vê sai em 1 ou 2 segundos e dois terços dos vídeos não foram distribuídos. O vídeo com melhor retenção foi um corte de podcast com rosto na abertura ("R34 raro mesmo": 15,2 s de média, 8,7% até o fim, 10 curtidas em 68 visualizações); os de GTA VI ficam em 2,9 s de média.


### 2026-12-29 — Sem regra de nicho: leque amplo de temas

- **Origem:** decisão do Matheus em 29/12/2026. GTA VI foi teste/treinamento
  do agente; agora vale tudo com público grande, nos dois projetos.
- **Prioridade:** máxima
- **Status:** feito em 29/12/2026 (manuais corrigidos e fila proposta; a fila espera a aprovação do Matheus)

Criado `TEMAS_AMPLOS.md` na raiz, referenciado no `CLAUDE.md` com prevalência
sobre limites de nicho anteriores. Leque: figuras públicas com fato (ex. Pablo
Marçal, Neymar), futebol, streamers/podcast, jogos, IA, negócios, famosos,
Brasil, ciência e debate com dados. Lei de monetização, direitos, fact-check e
proibição de boato/difamação continuam valendo.

**Ordem para o Claude Code:**
1. Remover/neutralizar travas e filtros de nicho na pipeline e nos manuais,
   registrando onde estavam.
2. Montar a próxima fila pelo leque amplo, com fonte por pauta e peça própria
   por projeto.
3. Relatar aqui com commit e a fila proposta para o Matheus ver.

**Critérios de aceite:**
- [ ] Travas de nicho removidas e registradas
- [ ] Fila ampla proposta com fonte por pauta
- [ ] Status desta entrada atualizado aqui, com commit

**Retorno do Claude Code (29/12/2026):**

1. **Travas de nicho** (corrigido na auditoria da noite de 29/12/2026: **estava errado**. Não há filtro de tema, mas `gates.origem`, `gates.politica` e `gates.conducao` só aceitam vídeo com fala de criador cadastrado; pauta de dado ou documento, como Selic, notas de R$ 100 ou os gols do Neymar, ainda não passa): no código não havia nenhuma (`src/` e `config.yaml` não filtram tema; as travas são de direito, monetização, fato, formato e conta). As regras de nicho estavam nos manuais e foram reescritas no corpo: `CLAUDE.md` (abertura, tabela e regra da "Separação dos projetos", linha "Tema principal" da auditoria de 28/12 e a seção das correções), `BANCO_30_DIAS.md` (linha "Tema principal"), `AUDITORIA_PEDIDOS.md` (ordem das correções) e `AUDITORIA_VIDEOS.md` (cabeçalho). Caiu também a regra que eu tinha posto em 28/12, de não entrar GTA VI novo enquanto fosse a maior parte da conta. Continuam: GTA VI sem receita, lei de monetização, direitos, número com fonte, boato fora.
2. **Fila ampla proposta (para o Matheus aprovar; nenhuma pauta foi produzida).** [P] = número lido na fonte primária; [S] = lido em imprensa que cita a primária, e a pauta só é gravada depois de conferir na primária.

| # | Tema | Título de trabalho | Fato central | Fonte | Situação |
|---|---|---|---|---|---|
| 1 | Futebol | Dois artilheiros, 21 gols cada | Pedro (Flamengo) e Viveros (Athletico-PR) dividiram a artilharia do Brasileirão 2026; CBF, 03/12/2026 | https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/pedro-e-viveros-dividem-artilharia-do-brasileirao-2026 | [P] |
| 2 | Streamers | 23 milhões ao mesmo tempo | Pico de mais de 23 milhões de espectadores simultâneos na CazéTV em Espanha x França (14/07/2026); blog do YouTube | https://blog.youtube/intl/pt-br/news-and-events/como-o-brasil-fez-historia-no-youtube-durante-a-copa-do-mundo-da-fifa-2026/ | [P]; só fotos e números, sem transmissão |
| 3 | Famosos | US$ 977 milhões em três dias | Abertura de "Avengers: Doomsday": US$ 365 mi nos EUA e US$ 977,2 mi no mundo; Disney, 20/12/2026 | https://thewaltdisneycompany.com/news/avengers-doomsday-record-box-office-opening/ | [P]; sem trailer nem cena |
| 4 | Ciência | O primeiro mês acima de 2 °C | Novembro de 2026: 2,05 °C acima de 1850-1900; Copernicus, 12/2026 | https://climate.copernicus.eu/copernicus-november-2026-first-month-record-exceed-2degc-above-pre-industrial-levels | [P] |
| 5 | Jogos (negócio) | US$ 3,79 bilhões em um dia | Estimativa da própria Take-Two para o primeiro dia de GTA VI; comunicado de 20/11/2026 | https://investingnews.com/grand-theft-auto-vi-shatters-entertainment-box-office-records-with-3-79-billion-in-day-one-retail-sales/ | [P] em cópia do comunicado; `monetizacao: nenhuma` |
| 6 | Brasil | O estado que parou de crescer | Estimativas do IBGE de 2026: Roraima +3,01%, Rio Grande do Sul 0,00% | https://agenciabrasil.ebc.com.br/economia/noticia/2026-08/crescimento-populacional-caiu-para-037-em-2026-estima-ibge | [S] |
| 7 | Podcast | O podcast mais ouvido de 2026 | Top 10 do Spotify Brasil: Flow em 7º e Podpah em 10º | https://rollingstone.com.br/entretenimento/os-10-podcasts-mais-ouvidos-no-spotify-brasil-em-2026/ | [S] |
| 8 | Negócios | Selic fecha 2026 em 13,75% | Copom de 8 e 9/12/2026; IPCA de 4,82% em 12 meses | https://www.bcb.gov.br/content/copom/atascopom/Copom283-not20261209283.pdf | [S]; sem recomendação de investimento |
| 9 | Dinheiro | 1 em 50 milhões | Mega da Virada 2026: chance de 1 em 50.063.860 na aposta simples | https://www.cnnbrasil.com.br/economia/seu-bolso/loterias/mega-da-virada-2026-sorteia-maior-premio-da-historia-em-uma-semana-veja-como-apostar/ | [S]; vence em 31/12; aposta pode ter restrição no TikTok |
| 10 | IA | 1,2 bilhão por semana | Usuários semanais declarados pela OpenAI em relatório de 12/2026 | https://cdn.openai.com/pdf/c233b87f-8936-438a-b7c9-62cabb0e02f5/openai-public-benefit-corporation-impact-report.pdf | [S] |
| 11 | Figura pública | Mbappé: dez gols numa Copa | Artilheiro da Copa de 2026 com 10 gols, marca que não aparecia desde 1970 | https://www.opovo.com.br/esportes/2026/07/20/mbappe-confirma-artilharia-da-copa-do-mundo-e-repete-marca-de-56-anos.html | [S]; falta a página da FIFA |
| 12 | Debate com dados | O mínimo ganhou da inflação? | Salário mínimo de R$ 1.743 em 2027 contra R$ 1.621 em 2026 | https://www.cnnbrasil.com.br/economia/governo-publica-decreto-e-novo-salario-minimo-passara-a-valer-a-partir-de-1o-de-janeiro-de-2027/ | [S]; falta o INPC de 12 meses |

   Descartadas por falta de fonte primária ou números divergentes: maior artilheiro da história das Copas, eleição de 2026, artista mais ouvido do Spotify, recuperações judiciais de 2026. Nenhuma foto foi escolhida nem teve licença conferida ainda. A pesquisa foi feita por um agente auxiliar; os números [S] não foram conferidos por mim.
3. **Peça própria por projeto:** a fila acima é só do TikTok; `gates.outra_conta` segue comparando com a `@eduu343`.

- [x] Travas de nicho removidas e registradas (não havia no código; manuais corrigidos)
- [x] Fila ampla proposta com fonte por pauta (espera a aprovação do Matheus)
- [x] Status desta entrada atualizado aqui (commit "Rascunhos regravados na voz Piper e fim das regras de nicho")


### 2026-12-29 — Recriar descrições, bio e logo sem nicho fechado

- **Origem:** ordem do Matheus em 29/12/2026, na sequência da retirada das
  regras de nicho (`TEMAS_AMPLOS.md`).
- **Prioridade:** máxima
- **Status:** bloqueado em parte (29/12/2026): manuais feitos; bio, descrição e foto do perfil esperam o ok do Matheus no chat

**Ordem para o Claude Code:** corrigir tudo que ainda apresenta o canal/conta
como de nicho fechado no TikTok (conta principal e @eduu343):

1. **Descrição do canal/conta:** recriar sem listar só alguns nichos. Texto
   amplo: tudo que o Brasil discute, com fato, número e prova na tela —
   figuras públicas, futebol, jogos, IA, negócios, famosos e o assunto do
   momento. Manter cadência prometida só se for a cadência real aprovada.
2. **Bio curta** (perfil): uma linha ampla, sem nicho fechado, com o formato
   como identidade.
3. **Logo/avatar e banner/capa do canal:** se a arte fala ou mostra só alguns
   nichos (ex.: só jogo, só podcast), recriar arte ampla e legível em
   miniatura, mantendo a identidade visual do canal. Registrar antes/depois.
4. **Descrições padrão de vídeo, hashtags fixas, playlists e destaques:**
   remover o que prende o canal a nicho fechado; playlist por tema continua,
   promessa de canal de um tema só, não.
5. **Manuais e config:** varrer `CLAUDE.md`, manuais e config atrás de texto
   de nicho fechado que contradiga o `TEMAS_AMPLOS.md` e corrigir no corpo.
6. Aplicar nas duas contas/canais do projeto, cada uma com sua identidade,
   sem copiar descrição idêntica entre elas.

**Critérios de aceite:**
- [ ] Descrição, bio, logo/banner recriados e aplicados, com antes/depois
- [ ] Descrições padrão, hashtags, playlists e manuais sem nicho fechado
- [ ] Status desta entrada atualizado aqui, com commit e prova

**Retorno do Claude Code (29/12/2026): feito nos manuais; bloqueado no perfil.**

- **Item 5 (manuais e config), feito:** ver a entrada "Sem regra de nicho" acima. O `config.yaml` não tinha texto de nicho.
- **Item 4 (descrições padrão e hashtags fixas):** o pipeline não tem descrição padrão nem hashtag fixa; cada pauta leva as suas. Playlists e destaques no TikTok ainda não foram olhados.
- **Itens 1 a 3 (descrição, bio, logo e capa do perfil), bloqueados:** mudar perfil é da lista que sempre pede o ok do Matheus no chat (`AUDITORIA_PEDIDOS.md`). Antes: bio "Cortes de podcasts e lives, com contexto e opinião." (26/12/2026). Proposta para a `@cortesecreto.br`: **"O assunto do dia com fato, número e prova na tela."** Alternativa: "O que o Brasil discute, com a prova na tela." A foto do perfil atual não foi conferida; só troco se ela mostrar nicho fechado, e mostro o antes e o depois.
- **Item 6 (`@eduu343`):** é da outra sessão; esta só mexe na `@cortesecreto.br`.
- **O que falta, exato:** o Matheus dizer no chat qual bio aplicar e se a foto do perfil muda.
- **Atualização de 30/12/2026, bio feita** (ordens dele: "Inclua o link no meu perfil do produto" e "Atualize também como foi feito no canal do youtube a descrição"):
  apliquei "O assunto do dia, com número e prova na tela. / Planilha: cakto-rho.vercel.app". Minutos depois a página mostrava "O assunto do dia, com número e prova. /
  Financeiro 2027: cakto-rho.vercel.app", troca que não fui eu que fiz; ficou assim. A foto não prende a um tema só e foi mantida.


### 2026-12-29 — Radar TikTok: notas de R$ 50/100/200, conta dos 500 gols do Neymar e IA Soberano 2

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026), já sob o leque amplo do `TEMAS_AMPLOS.md` (29/12/2026).
  Busca social no Instagram, reels em português de 26 a 29/12/2026,
  ordenados por engajamento, mais conferência web das fontes, comparada
  com as entradas anteriores e com a fila ampla registrada hoje — os três
  temas abaixo não estão nela nem nos radares de 26 a 28/12.
- **Prioridade:** alta para o tema 1 (assunto quente e com desinformação
  circulando; janela de dias), média para os temas 2 e 3. Isto é registro
  de pauta, não ordem de postar fora da cadência/teto do dia e das
  aprovações vigentes; a fila ampla de 29/12 segue aguardando o
  Matheus.
- **Status:** feito em 30/12/2026 (ordem do Matheus: "Crie 10 videos e poste, respeite a ordem de novidades que o muse passa todo dia"); os três temas publicados, links na entrada
  "Dez vídeos na ordem do radar", no fim do arquivo. Exceção: o tema 1 é de finanças e saiu no formato com o produto, com 27,7 s e fora da monetização

**Padrões observados (exemplos):**

1. **"Vão acabar com a nota de R$ 100?" — medo de dinheiro virando debate
   nacional** — o PL 6.814/2026, do deputado Paulo Teixeira (PT-SP),
   apresentado em 22/12/2026, propunha retirar gradualmente as notas de
   R$ 50, R$ 100 e R$ 200. O assunto estourou em vídeo de opinião:
   @eduardofeldberg (Primo Pobre), 27/12, ~41 mil curtidas/~3,5 mil
   comentários: https://www.instagram.com/reel/DhdUOnjhjeB/ ·
   @mendes__babi, 27/12, ~36 mil curtidas/~2,7 mil comentários:
   https://www.instagram.com/reel/Dhc34QARsUo/ · @jornalrazao, 27/12,
   ~12 mil curtidas/~800 comentários:
   https://www.instagram.com/reel/DhdYl-QKMOu/
   O fato que quase ninguém contou: em 27/12/2026 o próprio autor
   anunciou que desistiu da proposta e vai pedir o arquivamento; até a
   conferência de 28/12 a ficha da Câmara registrava só a apresentação,
   sem comissão, sem votação e sem o pedido formal de retirada. As três
   notas somam ~R$ 364,2 bilhões em circulação (dados do Banco Central
   de 18/12/2026 citados na justificativa) e continuam valendo
   normalmente. Ficha oficial:
   https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2668183
   Conferência: https://financaempauta.com.br/2026/12/28/notas-50-100-200-projeto-retirar-circulacao/
   Atenção: parte dos vídeos trata projeto como decisão tomada — nossa
   peça é justamente separar proposta, recuo e o que vale hoje, sem
   endossar nem atacar partido; fato e documento na tela.
2. **Neymar em todo formato, e a conta que muda o tamanho dele** — o nome
   dominou a amostra em formatos que NÃO podemos usar (imagem de
   transmissão/treino de terceiros): @santosfc, 28/12, ~140 mil
   curtidas/~420 comentários (bicicleta em treino):
   https://www.instagram.com/reel/Dhga4XDt0Tl/ · @daznfootball, 27/12,
   ~1,5 milhão de curtidas/~3,3 mil comentários (altinha com Marcelo):
   https://www.instagram.com/reel/DhcxSDpuLtu/ · @tntsportsbr, 28/12,
   ~90 mil curtidas/~470 comentários (gols olímpicos x Messi e CR7):
   https://www.instagram.com/reel/DhgsA07iRyS/ · @sportv, 28/12, ~1,6 mil
   curtidas ("em 2026, Neymar passou dos 500 gols"):
   https://www.instagram.com/reel/DhgT-KCDO8e/
   O fato verificável por trás: em 29/11/2026, contra o Vitória, Neymar
   chegou a 500/501 gols **pela contagem dele**, que inclui jogos não
   oficiais e seleções de base; só em jogos oficiais são 466, segundo a
   conferência publicada. As listas divergem até no total pelo Santos
   (161 ou 162). Fontes:
   https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-neymar-supera-marca-de-500-gols-na-carreira-em-triunfo-do-santos-sobre-vitoria/QV76cYne/
   e https://rntv.com.br/noticia/68083/com-golaco-de-falta-neymar-alcanca-500-gols-na-carreira
   A pauta é o debate com dados — critério muda o número, igual ao
   Coringa x Paulinho — sem um frame de transmissão, treino ou altinha
   de terceiros.
3. **"O Piauí criou a própria IA" — orgulho nacional com letra miúda** —
   o governador Rafael Fonteles apresentou em 26/12/2026 o Soberano 2,
   nova geração da IA do projeto SoberanIA: lê texto e imagem na mesma
   consulta, janela de contexto de 32 mil para 256 mil tokens, base em
   português de 764,4 bilhões de tokens, mais os modelos ASR 2 (voz) e
   Curupira (filtro de conteúdo nocivo). Sinal social: @rafael.fonteles,
   26/12, ~11 mil curtidas/~500 comentários:
   https://www.instagram.com/reel/DhaQnszBW3a/ · @ptpiaui, 26/12, ~1,9
   mil curtidas/~130 comentários:
   https://www.instagram.com/reel/DhaiFLZj3VL/
   A letra miúda, do próprio anúncio: acesso só para órgãos públicos
   contratantes a partir de janeiro de 2027, sem cadastro aberto ao
   público, sem preço, sem número de parâmetros e sem teste independente
   divulgado. Conferência:
   https://www.rotadaia.com.br/modelos/piaui-soberano-2-ia-brasileira-le-imagem-publico-sem-acesso
   Não chamar de "ChatGPT brasileiro" aberto: a tese é promessa x acesso
   real, com os números do governo atribuídos ao governo na tela.

**Descartado nesta rodada (trava de direitos/monetização/fato):** imagem
de transmissão esportiva e de treino do Neymar/CazéTV/TNT (direito de
terceiros, fora — aproveita-se só o debate de números); fofoca de famosos
sem documento (treta de show, romance e crise de casal na amostra);
ranking Ipsos de celebridades influentes repercutido em 29/12, mas
divulgado em setembro de 2026 — velho para pauta de radar; montagem com
música licenciada e corte cru de qualquer conta acima. Números de reels
são sinal de pauta, não promessa de views/receita.

**Temas candidatos — já no formato monetizável (`MONETIZACAO.md`: 61-120s,
condução e comentário nossos substanciais, trecho só como evidência, fonte
original, crédito na tela e na legenda, sem música licenciada embutida,
capa com o assunto real conforme `THUMBNAIL.md`):**

1. **"Vão acabar com as notas de R$ 50, R$ 100 e R$ 200? Não — e o autor
   já recuou"** — condução nossa em três atos com documento na tela: o
   que o PL 6.814/2026 propunha (cronograma de ~3 anos se virasse lei), o
   recuo anunciado em 27/12 e o que vale hoje (nada mudou; ~R$ 364,2
   bilhões dessas notas circulando). Ficha da Câmara e dado do Banco
   Central como evidência visual, pergunta no fecho: nota alta facilita
   crime ou tirar ela pune quem usa dinheiro vivo? Sem tratar proposta
   como lei e sem torcida partidária.
2. **"500 ou 466: qual é o tamanho real do Neymar?"** — tabela nossa na
   tela com as duas contagens (a dele, com não oficiais e base; a só de
   oficiais), distribuição por clube/seleção e o critério dito na
   abertura; condução nossa explicando por que os dois números existem.
   Nenhuma imagem de jogo, treino ou transmissão de terceiros: foto com
   licença conferida ou grafismo nosso com o rosto/assunto real na capa.
   Conferir a divergência 161 x 162 gols pelo Santos na fonte antes de
   gravar; se não fechar, dizer a divergência na peça.
3. **"A IA brasileira que você ainda não pode usar"** — condução nossa
   apresentando o Soberano 2 com os números oficiais atribuídos
   (multimodal, 256 mil tokens de contexto, 764,4 bilhões de tokens em
   português) e o contraste: lançamento feito, porta fechada para o
   público até janeiro de 2027 e só para órgãos contratantes. Tela com
   o anúncio oficial como evidência; nada de prometer teste que não
   existe nem comparar desempenho sem benchmark independente.

**Critérios de aceite:**

- [ ] Nada postado por esta entrada fora da cadência/teto do dia e das
      aprovações vigentes; produção só com liberação do Matheus
- [ ] Cada tema produzido só em 61-120s com condução nossa, trecho como
      evidência, crédito, capa com assunto real e gate de monetização
      aprovado
- [ ] Tema 1 com ficha da Câmara conferida no dia da gravação (status do
      PL e do pedido de arquivamento podem mudar) e linguagem de
      proposta, nunca de lei em vigor
- [ ] Tema 2 sem nenhum frame de transmissão/treino de terceiros e com
      as duas contagens atribuídas às fontes; divergência do total pelo
      Santos resolvida ou dita na peça
- [ ] Tema 3 com números atribuídos ao Governo do Piauí na tela e sem
      afirmar acesso público, preço ou desempenho não divulgados
- [ ] Nenhum corte cru, compilação sem tese, imagem de transmissão
      esportiva, montagem com música licenciada ou vídeo <60s como peça
      principal; separação do projeto YouTube mantida (só repo TIKTOK,
      peça própria se o tema aparecer lá)


### 2026-12-29 — Plano de melhoria do sistema sem perder a monetização

- **Origem:** pergunta do Matheus e aprovação dele em 29/12/2026.
- **Prioridade:** máxima
- **Status:** parcial (29/12/2026): aplicado no pipeline; o ciclo de métrica só se prova com vídeo publicado no molde novo

Criado `MELHORIA_SISTEMA.md` na raiz, referenciado no `CLAUDE.md`: ciclo de
aprendizado fechado, identidade pelo formato, trava de monetização por peça,
cadência aprovada, tema amplo com filtro, internacionalização onde viaja
(cota para monetizável/global primeiro, `sem_receita` por último) e uma frente
de cada vez.

**Ordem para o Claude Code:**
1. Aplicar o plano na operação diária e provar item a item aqui.
2. Registrar a leitura de métricas de cada lote antes do lote seguinte.
3. Item que depender de decisão do Matheus: `bloqueado` nomeando a decisão.

**Retorno do Claude Code (29/12/2026):** auditoria pelo olhar do espectador em
`AUDITORIA_ESPECTADOR.md`, com 12 problemas e a correção proposta. No mesmo dia o Matheus mandou juntar
com as novidades: o molde novo está aplicado e a situação de cada item está nas partes 5 a 7 daquele arquivo.

**Critérios de aceite:**
- [ ] Plano aplicado com prova por item
- [ ] Leitura de métricas registrada por lote
- [ ] Status desta entrada atualizado aqui, com commit


### 2026-12-29 — Escada de internacionalização: legenda, dublagem, conta separada

- **Origem:** verificação pedida pelo Matheus e aprovação dele em 29/12/2026.
- **Prioridade:** alta
- **Status:** parcial (29/12/2026): legenda em inglês em todo vídeo; dublagem e conta separada bloqueadas por falta de demanda de fora (98,8% do Brasil) e pela decisão de conta do Matheus

`INTERNACIONAL.md` atualizado com a escada: 1) legenda + metadados traduzidos
para testar demanda; 2) áudio dublado para converter; 3) canal/conta separada
só com mercado provado. Espanhol e inglês escolhidos por dado do Analytics,
não por chute. Cota prioriza tema global monetizável com retenção provada;
`sem_receita` por último.

**Ordem para o Claude Code:**
1. Ler o Analytics por país/idioma e registrar aqui o sinal de cada idioma.
2. Subir a dublagem (espanhol/inglês) nos vídeos monetizáveis de tema global
   com retenção provada, com voz fixa licenciada por idioma.
3. Medir tempo de exibição e retenção por idioma e relatar aqui.

**Critérios de aceite:**
- [x] Sinal de idioma registrado com dado: em 29/12/2026, `@cortesecreto.br` tem 98,8% dos
      espectadores no Brasil e menos de 1% em cada outro país (EUA, Colômbia, Nicarágua, Portugal).
      Sem demanda estrangeira e sem vídeo com retenção provada, a dublagem espera
- [ ] Dublagem aplicada nos vídeos prioritários, com prova
- [ ] Métrica por idioma registrada aqui
- [ ] Status desta entrada atualizado aqui, com commit


### 2026-12-29 — O que diferencia quem bate milhões (MILHOES.md)

- **Origem:** verificação pedida pelo Matheus e aprovação dele em 29/12/2026.
- **Prioridade:** máxima
- **Status:** parcial (29/12/2026): embalagem, formato da casa e outlier no pipeline; reembalagem bloqueada pelo ok do Matheus; a prova não tem demanda provada

Criado `MILHOES.md` na raiz, referenciado no `CLAUDE.md`: demanda provada
(outlier), embalagem antes do roteiro, gancho que confirma a promessa,
formatos fixos reconhecíveis, satisfação, reembalagem do catálogo e leitura
de outlier.

**Ordem para o Claude Code:**
1. Aplicar na fila e na pipeline: pauta com evidência de demanda, embalagem
   decidida antes do roteiro, formato da casa nomeado por peça.
2. Reembalar vídeos do catálogo com embalagem fraca, com antes/depois.
3. Registrar leitura de outlier de qualquer vídeo 3x acima da média.
4. Provar item a item aqui; decisão do Matheus vira `bloqueado` nomeado.

**Critérios de aceite:**
- [x] Pipeline com embalagem antes do roteiro, provado: campo `embalagem` e `gates.embalagem`
- [x] Formatos da casa definidos e usados, com prova: quatro em `config.yaml`; o vídeo de prova é "verdade ou exagero"
- [ ] Reembalagem do catálogo registrada com métrica: **bloqueado**, trocar capa de vídeo publicado espera o ok do Matheus
- [x] Leitura de outlier: `AUDITORIA_ESPECTADOR.md`, parte 6
- [x] Status desta entrada atualizado em 29/12/2026: feito, menos a reembalagem. A demanda do vídeo de prova é de listas editoriais, não de um vídeo acima da média


### 2026-12-29 — Camadas do salto visual no VISUAL.md

- **Origem:** aprovação do Matheus em 29/12/2026.
- **Prioridade:** alta
- **Status:** parcial (29/12/2026): profundidade, câmera, 3D desenhado, cor, tipografia, passagem e som aplicados; recorte da pessoa real em camadas bloqueado (programa novo); espera o julgamento do Matheus

`VISUAL.md` acrescido das camadas: profundidade/parallax e câmera, cor com
assinatura por formato, tipografia animada, transição com significado,
desenho de som, vídeo de IA com trava, rosto/expressão e primeiro frame como
capa. Aplicar junto do vídeo de prova já ordenado e provar aqui.

**Retorno do Claude Code (29/12/2026):** vídeo de prova `2026-12-28-chorou-sem-entender` refeito no molde novo e aprovado nas
travas, em `saida/revisao` (fica só na máquina; não publicado). Antes e depois: fala original de 18% para 46%, abertura de
foto com narração para 6,8 s da fala real, maior tela parada de 1,1 s para nenhuma acima de 0,7 s, 64,8 s, -14,11 LUFS.
Conferi um quadro por segundo; o som foi medido, não ouvido. Ressalva: 16 s da fala do spoiler já apareceram em
"spoiler-metal-gear" (26/12/2026, 0 visualizações). Camadas aplicadas: câmera que
empurra, cor por formato, título que se monta, som em cada movimento, rosto grande e primeiro quadro com
o momento real. **Bloqueado:** profundidade em camadas e 3D pedem programa novo, que só entra com o ok do
Matheus. (Revisto na mesma noite: profundidade e 3D desenhados saíram com motor próprio; só o recorte da pessoa real pede programa.) Vídeo gerado por IA não foi usado.


### 2026-12-29 — Estudo aprofundado de melhorias (ESTUDO_MELHORIAS.md)

- **Origem:** ordem do Matheus em 29/12/2026 — estudo aprofundado incluindo o
  máximo de melhoria de uma só vez, junto do que já foi achado.
- **Prioridade:** máxima
- **Status:** parcial (29/12/2026): falta música com direito, silêncio planejado e reembalagem; espera o julgamento do Matheus

Criado `ESTUDO_MELHORIAS.md` na raiz, referenciado no `CLAUDE.md`: plano
mestre de pauta/embalagem, roteiro, imagem/animação, áudio, edição,
publicação/leitura e trava de monetização, com ordem de implantação em 5
etapas.

**Ordem para o Claude Code:**
1. Implantar na ordem do estudo, provando cada etapa aqui antes de escalar.
2. Vídeo de prova por etapa para o Matheus julgar.
3. Item que depender de decisão do Matheus: `bloqueado` nomeando a decisão.

**Critérios de aceite:**
- [x] Etapas 1, 2 e 4 implantadas com trava; etapa 3 (áudio) sem música e sem ênfase por palavra; etapa 5 com
      biblioteca e outlier, sem reembalagem (`AUDITORIA_ESPECTADOR.md`, partes 5 e 7)
- [x] Vídeo de prova entregue para julgamento em 29/12/2026: um vídeo só, com todas as etapas juntas, não um por etapa
- [x] Status desta entrada atualizado em 29/12/2026: parcial, espera o julgamento do Matheus


### 2026-12-29 — Nunca estático (NUNCA_ESTATICO.md)

- **Origem:** leitura do Matheus verificada fora e aprovação dele em
  29/12/2026.
- **Prioridade:** máxima
- **Status:** parcial (29/12/2026): provado no vídeo; cenas para os outros temas do mapa ainda não existem; teste de estilo bloqueado pelo Matheus

Criado `NUNCA_ESTATICO.md` na raiz, referenciado no `CLAUDE.md`: nenhuma cena
parada, quatro famílias de movimento, mapa por tema do leque, travas de
qualidade e teste de estilo com o mesmo roteiro.

**Ordem para o Claude Code:**
1. Aplicar na pipeline e provar com vídeo de prova para o Matheus julgar.
2. Rodar o teste de estilo (mesmo roteiro, dois estilos) e registrar o dado.
3. Provar item a item aqui; decisão do Matheus vira `bloqueado` nomeado.

**Critérios de aceite:**
- [x] Vídeo de prova nunca estático, entregue para julgamento em 29/12/2026: nenhuma tela parada por 1 s ou mais, medido
      no vídeo pronto (`gates.movimento`)
- [ ] Teste de estilo registrado com métrica: **bloqueado**, publicar o mesmo roteiro duas vezes na conta é conteúdo
      repetido; o Matheus decide se testamos com roteiros diferentes do mesmo formato
- [x] Status desta entrada atualizado em 29/12/2026: parcial


### 2026-12-29 — Faltas e correções (FALTAS_E_CORRECOES.md)

- **Origem:** pesquisa completa pedida pelo Matheus e aprovação dele em
  29/12/2026.
- **Prioridade:** máxima
- **Status:** parcial (29/12/2026): espera o julgamento do Matheus; os furos abertos estão em `AUDITORIA_CRIACAO.md`, parte 4

Criado `FALTAS_E_CORRECOES.md` na raiz, referenciado no `CLAUDE.md`: 12 faltas
comparadas aos vídeos de IA mais estourados, cada uma com a correção.

**Ordem para o Claude Code:**
1. Corrigir falta por falta, provando cada uma aqui com vídeo de prova ou
   métrica antes de escalar.
2. Item que depender de decisão do Matheus: `bloqueado` nomeando a decisão.

**Critérios de aceite:**
- [ ] 12 correções provadas item a item: em 29/12/2026, 7 feitas (1, 2, 3, 7, 9, 10 e 11) e 5 em parte (4, 5, 6, 8 e
      12), tabela em `AUDITORIA_ESPECTADOR.md`, parte 7. Falta: música com direito, 3D, pauta de comentário e reembalagem
- [x] Status desta entrada atualizado em 29/12/2026: parcial

**Segundo retorno do Claude Code (29/12/2026):** o Matheus reprovou a primeira prova (foto de console sem relação com a
frase). Refeita com a criação mudada de verdade: motor de desenho próprio (`src/desenho.py`, `src/cenas.py`), uma cena por
frase, gesto na palavra ouvida, personagem fixo (o Segredo), caixa em 3D, passagem pela fechadura e trava
`gates.cena_por_frase`. Resultado medido: 64,5 s, 29,6 s de fala original (46%), 34,9 s de cena desenhada, nenhuma foto,
16 frases conferidas uma a uma no quadro, nada parado por 0,5 s ou mais, 72 testes passaram. Estudo completo em `AUDITORIA_CRIACAO.md`. Espera o julgamento do Matheus, inclusive sobre a
tela cheia desenhada, que muda a ordem dele de 26/12 (imagem real o tempo todo). Nada publicado.

**Terceiro retorno do Claude Code (29/12/2026):** ordem do Matheus: tudo sempre no meio da tela (frase, escrita, imagem) e
nada de frase que não faz sentido em inglês. Feito em todo formato, com as travas `gates.centralizado` e `gates.ingles_junto`.

**Quarto retorno do Claude Code (29/12/2026, noite):** auditoria dos furos, por ordem do Matheus, em `AUDITORIA_CRIACAO.md`, parte 4.
Os mais graves estavam no próprio vídeo de prova: a edição mudava o sentido de uma fala do convidado e juntava duas pessoas
como se fossem uma. Refeito: 61,4 s, 23,4 s de fala original (38%), 38,0 s de desenho, -14,21 LUFS. Treze brechas das travas fechadas com teste (66 testes rápidos e 16 de montagem passaram). Seis furos
seguem abertos; o primeiro é que o leque amplo ainda não pode ser produzido sem fala de criador cadastrado. Nada publicado.

**Quinto retorno do Claude Code (30/12/2026):** o Matheus repetiu a correção: o vídeo não pode falar de inglês. Em 29/12 eu tinha entendido
como defeito da legenda traduzida. Versão 4 sem o assunto na narração, na tela e na fala dele, com a trava `gates.assunto_ingles`:
61,7 s, 22,0 s de fala original (36%), 39,7 s de desenho, -14,17 LUFS. A legenda pequena em inglês continua, por ordem dele. Nada publicado.

**Regra nova do Matheus (30/12/2026), produto próprio:** a metade da tela com a planilha Organização Financeira 2027 só entra em vídeo
de finanças (Pix, empresa, bolsa, banco, preço, contas). Teste de tela dividida montado com cenas do vídeo do Pix e a demonstração do
produto; teste feito e formato aprovado. Todo vídeo com o produto leva
comentário nosso fixado com o link, e a tela avisa que ele está no comentário e no perfil. Correção dele: a fala é só do assunto do vídeo, o produto aparece
mudo, só escrito, e a tela já abre dividida, sem capa. Modelo que ele mandou seguir: o Short de teste da sessão YouTube.
Formato aprovado por ele em 30/12/2026, na versão 6 do teste, e obrigatório em todo vídeo de finanças com o produto. Regra completa no `CLAUDE.md`. Nada publicado.

**Primeiro vídeo no formato (30/12/2026), aprovado pelo Matheus e publicado às 09:42:** tema 12 da fila ampla, "O salário mínimo ganhou da inflação, mas perdeu da comida",
32,1 s, em `saida/prova/kit/salario-minimo-v1.mp4` (fora do Git).

- Números conferidos na fonte: R$ 1.743,00 a partir de 1º/01/2027 (Decreto 13.219, de 23/12/2026, lido no Diário Oficial); INPC de 4,89% em 12 meses até
  novembro (série 188 do Banco Central, conta refeita mês a mês); cesta básica de São Paulo a R$ 1.018,49 em novembro de 2026, alta de 21,07% em 12 meses
  (DIEESE/Conab, PDF de 09/12/2026).
- Contas nossas: aumento de R$ 122 (7,53%), sendo R$ 79 de inflação e R$ 43 de ganho real; 1,8 cesta há um ano (R$ 1.518 por R$ 841,23) e 1,7 com o valor novo.
- Fotos baixadas do Wikimedia Commons e usadas: "Carteiradetrabalho" (Marcello Casal Jr/ABr, CC BY 3.0 BR, 529 KB); "Feijão novo e escolhido sign over bagged
  beans" (791 KB), "Pyramids of grapes and plums" (1,9 MB), "Tubs of spices and seasoning mixes" (1,7 MB) e "Egg vendor at a feira livre", só os ovos (1,7 MB),
  todas de Wilfredo Rodríguez, CC0. Foto com rosto reconhecível ou criança ficou de fora, porque a tela tem propaganda.
- Publicação: música e conteúdo sem problema, rótulo de IA e aviso comercial "Sua marca" ligados, em "Todos". Comentário com o link escrito no mesmo minuto.
  **Falta fixar:** o site e o TikTok Studio só oferecem "Excluir"; fixar é no aplicativo do celular, pelo Matheus.
- Link clicável dentro do vídeo (pergunta dele em 30/12/2026): não dá nesta conta. A tela de envio não tem "Adicionar link", a edição do perfil não tem campo de
  site (a conta tem 2 seguidores) e o TikTok Shop lista produto virtual, de baixar, entre os proibidos. O link vai como texto no perfil e no comentário.

| Vídeo | Link |
|---|---|
| salario-minimo-2027 | https://www.tiktok.com/@cortesecreto.br/video/7725076569752079668 |

---

### 2026-12-30 — Dez vídeos na ordem do radar

- **Origem:** ordem do Matheus em 30/12/2026: "Crie 10 videos e poste, respeite a ordem de novidades que o muse passa todo dia".
- **Status:** parcial em 30/12/2026: dez montados e verificados pelo TikTok; cinco publicados (com o do salário mínimo, seis no dia, o teto) e cinco em rascunho para 31/12
- **Ordem usada:** primeiro os três temas do radar de 29/12 (notas, Neymar, IA do Piauí); depois a fila ampla de 29/12, com a Selic antes por ser de finanças.

| Vídeo | Link |
|---|---|
| notas-altas | https://www.tiktok.com/@cortesecreto.br/video/7725097870910770453 |
| 501-ou-466 | https://www.tiktok.com/@cortesecreto.br/video/7725101290342092052 |
| ia-que-voce-nao-usa | https://www.tiktok.com/@cortesecreto.br/video/7725101775040105729 |
| selic-e-cartao | https://www.tiktok.com/@cortesecreto.br/video/7725101878010334485 |
| dois-artilheiros | https://www.tiktok.com/@cortesecreto.br/video/7725102505960688917 |

Em rascunho no TikTok, com música e conteúdo sem problema e o rótulo de IA ligado, nesta ordem: 23-milhoes-ao-vivo, recorde-e-queda, primeiro-mes-de-2-graus,
54-pessoas, podcast-mais-ouvido. **Pendentes de postagem, sem agendamento (ordem do Matheus de 30/12/2026).** Não foram programados: o TikTok pede uma permissão para guardar vídeo agendado, e ela depende do Matheus.

- **Como foram feitos:** `src/dados.py`, gerador novo para pauta de dado ou documento, sem fala de criador; pautas em `pautas/dados/`. Isso fecha o primeiro furo de
  `AUDITORIA_CRIACAO.md`, parte 4. Voz Piper, legenda pequena em inglês, uma pergunta no fim, fonte na tela e na descrição.
- **Produto:** só nos dois de finanças (notas-altas e selic-e-cartao), com "Sua marca" ligada e comentário com o link. **Falta fixar os dois comentários** no celular.
  **Correção no mesmo dia:** não há o que fixar. O TikTok escondeu o comentário com o link nos três vídeos com o produto (salário mínimo, notas-altas e
  selic-e-cartao); reescrito em notas-altas, apareceu e sumiu ao recarregar. Não veio aviso. A causa provável é o filtro de spam, sem prova. A lista de
  comentários filtrados só abre no aplicativo. Com o ok do Matheus ("Pode comentar"), os três
  receberam "A planilha deste vídeo está no link do meu perfil", e os três seguem lá depois de recarregar a página com a conta aberta. Sem conta, o TikTok não
  mostra comentários, então a visão do público não foi conferida. Falta fixar os três no aplicativo: no computador o menu só tem "Excluir".
- **Link clicável:** exige mil seguidores (a conta tem 2) ou Conta Corporativa verificada, que fica fora das Recompensas (Central de Ajuda do TikTok, 30/12/2026).
- **Visualizações cerca de 4 horas depois:** dois-artilheiros 62, selic-e-cartao 53, ia-que-voce-nao-usa 57, 501-ou-466 59, notas-altas 63; salario-minimo-2027 seguia em 0.
- **Fotos:** 71 baixadas com licença livre (CC0, domínio público e CC BY); título, autor, origem, tamanho e licença em `registro/fotos_2026-12-30.csv`. Quadros de Casimiro,
  Podpah e Flow saíram de originais que já estavam no computador, por decisão do Matheus de 26/12/2026.
- **Métricas lidas antes:** `registro/metricas_2026-12-30.csv`, 84 vídeos e cerca de 20.280 visualizações, 17.408 delas em vídeos de 26/12. Dos 6 vídeos de 29/12, 5 estavam
  com zero. O TikTok quase não está distribuindo os vídeos recentes; a causa não foi provada.

### 2026-12-30 — Radar TikTok: Neymar e a Copa de 2030, lei do primeiro emprego e feriados de 2027

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026), já sob o leque amplo do `TEMAS_AMPLOS.md` (29/12/2026).
  Busca social no Instagram, posts em português de 28 a 30/12/2026,
  ordenados por engajamento, mais conferência web das fontes, comparada
  com as entradas anteriores e com a fila ampla de 29/12 — os três temas
  abaixo não estão nela nem nos radares de 26 a 29/12. O salário mínimo
  de R$ 1.743, que também está quente, ficou fora por já ter virado vídeo
  publicado em 30/12 (tema 12 da fila ampla).
- **Prioridade:** alta para o tema 1 (assunto mais forte da amostra e com
  manchete maior que o fato; janela de dias), média para os temas 2 e 3.
  Isto é registro de pauta, não ordem de postar fora da cadência/teto do
  dia e das aprovações vigentes.
- **Status:** pendente

**Padrões observados (exemplos):**

1. **"Neymar vai jogar a Copa de 2030" — a manchete correu mais que a
   fonte** — em 29/12 o nome dominou a amostra: @tntsportsbr, 29/12,
   ~320 mil curtidas/~5,1 mil comentários (a frase atribuída a ele):
   https://www.instagram.com/p/DhjGLrbBv96/ · @cazetv, 29/12, ~230 mil
   curtidas/~4,7 mil comentários:
   https://www.instagram.com/p/DhjJRjQldcD/ · @cazetv, 29/12, ~210 mil
   curtidas/~2,1 mil comentários:
   https://www.instagram.com/p/DhjKf1Glglx/ · @tntsportsbr, 29/12,
   ~160 mil curtidas/~4,7 mil comentários (possível escalação com a volta
   dele): https://www.instagram.com/p/DhjMJ4Mh83t/
   O fato verificável é menor que a manchete: quem falou foi o Craque
   Neto, em vídeo, relatando uma conversa com Neymar — "Neymar falou que
   vai jogar até 2030 e vai jogar a Copa. Vai jogar a quinta Copa". Não
   há, nas fontes conferidas, anúncio do próprio Neymar, do Santos ou da
   CBF. O contraste é o que segura a peça: depois da eliminação para a
   Noruega na Copa de 2026, ele indicou que não disputaria outra Copa,
   mas nunca descartou oficialmente voltar à Seleção. Se chegar a 2030,
   terá 38 anos e será a quinta Copa dele. Conferência:
   https://www.flashscore.com.br/noticias/craque-neto-revela-que-neymar-pretende-disputar-a-copa-do-mundo-de-2030/j7z6DCEk/
   Atenção: tratar relato de terceiro como confirmação do jogador é o
   erro que a nossa peça corrige, sem um frame de transmissão, treino ou
   entrevista de terceiros.
2. **Primeiro emprego virou lei — e o desconto no FGTS virou o debate** —
   a Lei nº 15.601/2026, que cria o contrato de primeiro emprego, foi
   publicada no Diário Oficial em 29/12/2026 e entrou em vigor na mesma
   data, depois de o Congresso derrubar o veto integral ao PL 5.228/2019
   em 17/12. Vale para jovens de 18 a 29 anos sem vínculo formal
   anterior, com contrato de 6 a 24 meses, FGTS de 2%, 4% ou 6% do
   salário conforme o porte do empregador (contra 8% da regra comum) e
   contribuição patronal de 10% fora do Simples Nacional e do MEI
   (contra 20%). Sinal social com polêmica nos comentários:
   @contabilidadefacilitada, 29/12, ~3,5 mil curtidas/~2,8 mil
   comentários: https://www.instagram.com/p/Dhh6qO9pqmI/ ·
   @prof.rondinellycoelho, 29/12, ~4 mil curtidas/~270 comentários:
   https://www.instagram.com/reel/Dhi0YBbSGmM/ · @movimento_vat, 29/12,
   ~2,5 mil curtidas/~53 comentários:
   https://www.instagram.com/p/DhjIMO1DvlG/
   A letra miúda: ainda faltam normas complementares do Ministério do
   Trabalho e o ato do Executivo sobre hipóteses de rescisão, e até
   29/12 não havia orientação oficial localizada sobre o registro no
   eSocial e no FGTS Digital — lei vigente não é contratação automática.
   Conferência:
   https://rafaelmendesadvogados.com.br/blog/lei-15601-contrato-primeiro-emprego-em-vigor
   e https://mundoba.com.br/politica/lei-do-primeiro-emprego-entra-em-vigor-confira-quem-se-aplica/
3. **Feriados de 2027: 10 no papel, 3 caem no sábado** — o Ministério da
   Gestão publicou em 29/12/2026 a Portaria MGI nº 10.334/2026 com o
   calendário oficial de 2027: 10 feriados nacionais e 10 dias de ponto
   facultativo para a administração federal, dois deles só em Brasília
   (4 e 5/01, posse presidencial). Sinal social: @metropoles, 29/12,
   ~7,9 mil curtidas/~54 comentários:
   https://www.instagram.com/p/DhjCQ9TFudU/ · @homeofficeeruim, 29/12,
   ~660 curtidas: https://www.instagram.com/p/Dhiek_whWMA/
   A conta que ninguém fez na amostra: dos 10 feriados nacionais, três
   caem no sábado (1º/05, 20/11 e 25/12); feriadão de sexta ou segunda
   mesmo, só 1º/01 (sexta), 26/03 (sexta) e 15/11 (segunda); 7/09,
   12/10 e 2/11 caem na terça e só viram ponte se houver emenda.
   Carnaval (8 e 9/02) e Corpus Christi (27/05, com emenda em 28/05)
   são ponto facultativo federal, não feriado nacional — para quem é
   CLT, folga depende da empresa e de lei estadual/municipal.
   Conferência oficial:
   https://www.gov.br/gestao/pt-br/assuntos/noticias/2026/dezembro/confira-o-calendario-oficial-de-feriados-nacionais-e-pontos-facultativos-em-2027

**Descartado nesta rodada (trava de direitos/monetização/fato):** salário
mínimo de 2027 (já publicado em 30/12, não duplicar); "maior show solo
pago da história" da Anitta em conta de fã — superlativo sem documento e
esgotamento do Parque Olímpico noticiado em setembro de 2026, velho para
radar (capacidade de 100 mil não é 100 mil ingressos vendidos
confirmados agora); exposição de pessoa comum no caso do banheiro de
academia em Fortaleza; vaquinha/fofoca de ex-BBB sem documento; imagem de
transmissão, treino e entrevista do Neymar de terceiros; repost de trecho
de curso do Pablo Marçal sem fonte primária nem direito de uso; IA
Soberano 2, já registrada no radar de 29/12. Números de reels são sinal de
pauta, não promessa de views/receita.

**Temas candidatos — já no formato monetizável (`MONETIZACAO.md`: 61-120s,
condução e comentário nossos substanciais, trecho só como evidência, fonte
original, crédito na tela e na legenda, sem música licenciada embutida,
capa com o assunto real conforme `THUMBNAIL.md`):**

1. **"Neymar confirmou a Copa de 2030? Quem falou foi o Neto"** —
   condução nossa em linha do tempo com grafismo próprio: eliminação para
   a Noruega e o sinal de fim de ciclo, o relato do Neto em 29/12, e o
   que falta para virar fato (fala do jogador, Santos, CBF, convocação).
   Fecho com a conta da idade: 38 anos, quinta Copa — sonho, teimosia ou
   estratégia? Nenhuma imagem de jogo, treino, transmissão ou entrevista
   de terceiros; foto com licença conferida ou grafismo nosso com o
   assunto real na capa, fonte na tela.
2. **"Primeiro emprego com FGTS menor: oportunidade ou desconto no
   jovem?"** — condução nossa com simulação na tela sobre o piso de
   R$ 1.743: FGTS de 8% são R$ 139,44/mês; a 2%, R$ 34,86; a 4%,
   R$ 69,72; a 6%, R$ 104,58. Quem pode entrar (18 a 29 anos, sem
   vínculo formal), duração de 6 a 24 meses, o que a empresa economiza e
   o que ainda falta regulamentar. Pergunta no fecho sem torcida: a
   porta de entrada vale o direito menor? Sem prometer vaga nem
   contratação imediata.
3. **"2027 tem 10 feriados — mas 3 caem no sábado"** — calendário
   animado nosso, mês a mês, separando feriado nacional de ponto
   facultativo federal: os três sábados perdidos, os três feriadões
   reais, as três terças que dependem de emenda e o Carnaval/Corpus
   Christi que não são feriado para todo mundo. Portaria na tela como
   evidência; nada de prometer folga a quem é CLT.

**Critérios de aceite:**

- [ ] Nada postado por esta entrada fora da cadência/teto do dia e das
      aprovações vigentes; produção só com liberação do Matheus
- [ ] Cada tema produzido só em 61-120s com condução nossa, trecho como
      evidência, crédito, capa com assunto real e gate de monetização
      aprovado
- [ ] Tema 1 sem afirmar confirmação do Neymar, do Santos ou da CBF que
      não exista na fonte no dia da gravação, e sem nenhum frame de
      transmissão/treino/entrevista de terceiros
- [ ] Tema 2 com a Lei nº 15.601/2026 conferida na fonte no dia da
      gravação (regulamentação do MTE, eSocial e rescisão podem sair) e
      simulação refeita se o piso mudar
- [ ] Tema 3 com feriado nacional e ponto facultativo separados na tela
      e sem prometer folga fora da administração federal
- [ ] Nenhum corte cru, compilação sem tese, imagem de transmissão
      esportiva, montagem com música licenciada ou vídeo <60s como peça
      principal; separação do projeto YouTube mantida (só repo TIKTOK,
      peça própria se o tema aparecer lá)


### 2026-12-30 — Correção de pauta: mistério, curiosidade, novidade

- **Origem:** correção do Matheus em 30/12/2026 — temas sem nexo, pequenos,
  perguntas bobas; público quer misterioso, curiosidade, novidade mesmo.
- **Prioridade:** máxima
- **Status:** feito em 30/12/2026

Criado `PAUTA_DESEJO.md` na raiz, referenciado no `CLAUDE.md`: pauta passa na
porta da segurança e na porta do desejo; teste do dedo de dois segundos;
utilidade pública só disfarçada de curiosidade.

**Ordem para o Claude Code:** aplicar o filtro na fila atual — pauta que não
passa no teste do dedo sai da frente ou é refeita como mistério/curiosidade;
provar aqui a fila revisada.

**Retorno do Claude Code (30/12/2026):** filtro aplicado e virou trava (`dados.desejo`). Fila revisada em `FILA_CURIOSIDADE.md`: primeiro emprego e feriados
saíram; dos cinco rascunhos de 31/12, um passa na abertura nova e quatro têm abertura sugerida, sem nada mexido no TikTok.


### 2026-12-30 — Estudo top 50 registrado

- **Origem:** pedido do Matheus em 30/12/2026, após correção de pauta.
- **Prioridade:** máxima
- **Status:** feito em 30/12/2026

Criado `ESTUDO_TOP50.md` na raiz, referenciado no `CLAUDE.md`: zero dos 50
estourados é utilidade pública; padrões com contagem (drama animado 11,
corpo/objeto em 3D 10, mistério sem solução 7, história real absurda 7,
perigo/porta selada 5, "e se" 3).

**Ordem para o Claude Code:** montar a próxima fila a partir dos padrões do
estudo, priorizando corpo/objeto comum em 3D e mistério documentado, com
fonte na tela e sem material de terceiro; provar aqui a fila nova.

**Retorno do Claude Code (30/12/2026):** fila nova em `FILA_CURIOSIDADE.md`, com 12 temas: sete com imagem real livre, quatro que dependem do 3D e um único
que comporta o produto de finanças. Cada tema traz primeira frase, fonte e o que falta conferir. Nada foi produzido nem publicado.


### 2026-12-30 — Auditoria de intro e 3D registrada

- **Origem:** pedido do Matheus em 30/12/2026 — a intro é onde prende.
- **Prioridade:** máxima
- **Status:** feito em 30/12/2026

Criado `INTRO_3D.md` na raiz, referenciado no `CLAUDE.md`: checklists
mensuráveis de intro curto/longo e de 3D, erros fatais proibidos, metas de
retenção (70% aos 3s; 65% aos 0:30).

**Ordem para o Claude Code:** aplicar os checklists como gate de publicação,
registrar retenção 3s/0:30 por peça e provar aqui com vídeo de prova da nova
abertura antes de escalar lote.

**Retorno do Claude Code (30/12/2026):** relatório em `AUDITORIA_INTRO.md`. Aos 3 s, os vídeos bons da conta seguram de 56% a 65% e os fracos, de 12% a 26%;
nenhum chega à meta de 70%. A trava vale a partir de 31/12: completa nos vídeos narrados (`src/dados.py`) e, nos cortes de criador, só o movimento do primeiro
segundo. Motor 3D próprio em `src/tresd3d.py`, sem programa novo; do Blender, espero o ok do Matheus. Prova da abertura em
`saida/prova/2026-12-31-abertura-furo-da-tampa.mp4`, não publicada. Retenção aos 3 s registrada em dez vídeos (`registro/retencao_3s.csv`); 0:30 não se aplica
ao vídeo curto. **Liberado pelo Matheus em 30/12/2026:** 3D em tela cheia na abertura e nas
explicações, imagem real no resto (`molde_novo.tresd_liberado`).

---

### 2026-12-31 — Três primeiros vídeos do padrão base publicados

- **Origem:** ordem do Matheus em 31/12/2026: "Poste o que esta pronto e pendente no formato novo"
- **Prioridade:** alta
- **Status:** feito em 31/12/2026: três publicados na `@cortesecreto.br`, em "Todos", com música e conteúdo sem problema (as duas verificações refeitas antes de
  publicar) e rótulo de IA ligado. Três postagens no dia; o teto é seis.

| Vídeo | Link | Publicado |
|---|---|---|
| furo-da-tampa | https://www.tiktok.com/@cortesecreto.br/video/7725422956779769108 | 31/12/2026, 08:06 |
| livro-que-ninguem-le | https://www.tiktok.com/@cortesecreto.br/video/7725423363790753044 | 31/12/2026, 08:08 |
| ilha-proibida | https://www.tiktok.com/@cortesecreto.br/video/7725423698810850580 | 31/12/2026, 08:09 |

Os seis rascunhos antigos, fora do padrão base, continuam pendentes em `registro/pendentes_postagem.md`. Falta ler a retenção aos 3 s destes três no TikTok Studio.



### 2026-12-31 — Nicho de curiosidades

- **Origem:** decisão do Matheus em 31/12/2026 — vídeo do furo na janela do
  avião viralizou bem; manter curiosidades nos dois projetos.
- **Prioridade:** máxima
- **Status:** parcial em 31/12/2026: fila refeita; produção espera a ordem do Matheus ("sem criar nada por enquanto")

Criado `CURIOSIDADES.md` na raiz, referenciado no `CLAUDE.md`: curiosidade
como formato/filtro principal sobre qualquer tema de público grande.

**Ordem para o Claude Code:** fila nova só de curiosidades nas famílias do
documento, lendo retenção do lote anterior antes do próximo; provar aqui.

**Retorno do Claude Code (31/12/2026):** `FILA_CURIOSIDADE.md` refeita com 16 propostas nas famílias do documento, oito com fonte e imagem mais adiantadas. Do radar de
31/12, que está só no repositório do YouTube, entraram o ornitorrinco e a Lagoa Misteriosa; o Lago Azul ficou em reserva e o jovem da chaminé entrou
por ordem do Matheus ("Pode entrar"), com cuidado por envolver morte. Retenção do lote anterior: 10 a 14 visualizações por vídeo às 08h45, cedo para decidir. Nada foi produzido.
**Fila única (ordem do Matheus, mais tarde em 31/12/2026):** "pode ser a mesma fila de conteudo". A fila daqui passou a ser a do YouTube, na mesma ordem (18 temas), mais 12
que só existiam aqui. Muse: radar de qualquer um dos dois repositórios vale para os dois; o vídeo é que continua próprio.

---

### 2026-12-31 — Três primeiros da fila de curiosidades prontos

- **Origem:** ordem do Matheus em 31/12/2026: "Faça os 3 primeiros e deixe pronto para postar"
- **Prioridade:** alta
- **Status:** feito: prontos em 31/12/2026 e **publicados em 01/01/2027** na `@cortesecreto.br`, por ordem do Matheus ("Pode publicar"), em "Todos", com as duas
  verificações refeitas antes de publicar e rótulo de IA ligado. Três postagens no dia; o teto é seis.

| Vídeo | Link | Publicado |
|---|---|---|
| lagoa-sem-fundo | https://www.tiktok.com/@cortesecreto.br/video/7725808241455811861 | 01/01/2027, 09:01 |
| bicho-costurado | https://www.tiktok.com/@cortesecreto.br/video/7725808517906566421 | 01/01/2027, 09:03 |
| furo-da-panela | https://www.tiktok.com/@cortesecreto.br/video/7725808804260269332 | 01/01/2027, 09:04 |

| Vídeo | Duração | Pauta |
|---|---|---|
| lagoa-sem-fundo | 61,9 s | `pautas/dados/2026-12-31-lagoa-sem-fundo.yaml` |
| bicho-costurado | 61,3 s | `pautas/dados/2026-12-31-bicho-costurado.yaml` |
| furo-da-panela | 61,3 s | `pautas/dados/2026-12-31-furo-da-panela.yaml` |

**Retorno do Claude Code (31/12/2026):** rótulo de IA ligado; música e conteúdo sem problema nos três. O rascunho não guarda o resultado: refazer as duas ao publicar.
Duas cenas 3D novas, a lagoa em corte e a panela. Baixei sozinho 52 imagens livres (54.8 MB), listadas em `registro/fotos_2026-12-31.csv`.
Não achei foto livre da Lagoa Misteriosa: o vídeo usa reconstrução em 3D e fotos da região e de outros mergulhos, com aviso na tela.
Os três publicados de manhã tinham 32, 16 e 32 visualizações às 9h45: cedo para ler a retenção aos 3 s.
**Retenção lida em 01/01/2027, 9h05:** ilha proibida 53% aos 3 s (67 visualizações, média de 14,4 s); furo da tampa 52% (65, 8,2 s); livro Voynich 36% (68, 12,1 s).

---

### 2026-12-31 — Radar TikTok: baleia reconhecida 35 anos depois, usina dentro da montanha, ilha sem moradores, árvore-caixa-d'água e concreto que não seca

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026), já sob o nicho de curiosidades do `CURIOSIDADES.md`
  (31/12/2026), o `PAUTA_DESEJO.md` e a lei do `MONETIZACAO.md`. Busca
  social no Instagram, posts em português de 26 a 31/12/2026 ordenados
  por engajamento, mais conferência web das fontes. Comparado com o
  `MESTRE.md` e com a fila única de 30 temas do `FILA_CURIOSIDADE.md`:
  os cinco temas abaixo não estão nela. O que a amostra repetiu e já
  está na fila ou feito ficou fora: Lagoa Misteriosa (nº 1, pronta em
  rascunho), jovem da chaminé (nº 4) e Lago Azul de Niquelândia
  (reserva, sem fonte). Isto é registro de pauta, não ordem de produzir
  ou postar: produção e postagem seguem a ordem do Matheus, a cadência
  e o teto do dia.
- **Prioridade:** alta para o tema 1 (maior engajamento da amostra e
  número absurdo com documento), média para os temas 2 a 5.
- **Status:** em andamento; temas 1, 2 e 3 **prontos em 01/01/2027**, pendentes de postagem. O 4 é o próximo da fila e o 5 espera fonte técnica. Publicar depende da ordem do Matheus.

**Padrões observados (exemplos):**

1. **A mesma baleia, reconhecida pela cauda 35 anos depois** —
   @fatosdesconhecidos, 30/12/2026, ~32 mil curtidas/~82 comentários,
   foto da cauda em 1985 (Nayarit, México) ao lado da de 2017:
   https://www.instagram.com/p/Dhl3agKlAt6/
   O fato com documento é maior que a foto: a jubarte CRC-10724 foi
   fotografada em Nayarit em 1985 e reidentificada em Los Cabos em
   2020 — 35 anos depois — pelo padrão de manchas e pela lesão na
   cauda, como uma impressão digital; registros de foto-identificação
   a acompanham desde então. Conferência:
   https://www.thetravel.com/same-whale-photographed-35-years-apart-in-north-america/
   Cuidado: a foto de 2017 do post é um dos registros, não "o reencontro
   de 32 anos" como parte da imprensa conta; dizer 1985 → 2020 = 35
   anos, com registros no meio. As fotos da cauda são de terceiros:
   evidência curta e creditada no máximo, nunca a peça; a explicação é
   nossa, em 3D (cauda em corte, padrão de manchas acendendo).
2. **A usina escondida dentro da montanha, com 100 anos** —
   @cnnbrasil, 29/12/2026, ~13 mil curtidas/~73 comentários, a Usina
   Henry Borden na Serra do Mar:
   https://www.instagram.com/reel/DhjKOSnJCVI/
   O segredo é o lugar: além dos tubos que todo mundo vê descendo a
   serra, há uma casa de força subterrânea escavada na rocha — caverna
   de cerca de 120 m de comprimento, 21 m de largura e 39 m de altura,
   com seis geradores, operando desde 1956; a primeira unidade externa
   entrou em 10/10/1926 e o conjunto usa cerca de 720 m de desnível.
   Conferência (EMAE, operadora):
   https://emae.com.br/usina-henry-borden-completa-100-anos-como-estrutura-essencial-para-setor-eletrico/
   Cuidado: 720 m é o desnível aproveitado, não altura de barragem nem
   de cachoeira; largura da caverna diverge entre páginas da própria
   EMAE (21 m × 26 m) — usar a da página técnica ou não citar a largura.
   Imagem da CNN é evidência creditada no máximo; o corte da serra é 3D
   nosso.
3. **A ilha sem moradores onde ninguém pode entrar com metal** —
   @amazoniaurbana_oficial, 27/12/2026, ~5,6 mil curtidas/~160
   comentários, carrossel sobre a ilha de Tatuoca, a meia hora de barco
   de Icoaraci, Belém:
   https://www.instagram.com/p/DhdMxWIiLKe/
   O mistério tem documento: Tatuoca abriga desde 1957 o Observatório
   Magnético do Observatório Nacional, um dos dois do Brasil, numa
   ilha sem moradores nem carros porque qualquer metal interfere na
   medição — não se entra nem com brinco ou cinto com metal. O equador
   magnético cruzou a ilha em 2012/2013 (as fontes divergem no ano).
   Conferência:
   https://serrapilheira.org/no-para-pequena-ilha-se-destaca-na-pesquisa-sobre-o-geomagnetismo-da-terra/
   e https://www.climatempo.com.br/noticia/norte/ilha-na-amazonia-ajuda-a-desvendar-campo-magnetico-da-terra
   Cuidado: "ilha magnética" é apelido de manchete — a ilha não atrai
   metal; ela mede o campo da Terra. Dizer isso na peça é a virada.
4. **A árvore com caixa-d'água de 2.000 litros nas raízes** —
   @piauimeuamor, 26/12/2026, ~1,5 mil curtidas/~80 comentários,
   carrossel "Curiosidade do Piauí" sobre o umbuzeiro:
   https://www.instagram.com/p/DhaWycVpcSf/
   O número tem fonte: as raízes modificadas (xilopódios) do umbuzeiro
   armazenam cerca de 2.000 litros de água e sais minerais, segundo a
   Embrapa Semiárido — é o que atravessa a seca e ainda dá fruto.
   Conferência:
   https://ainfo.cnptia.embrapa.br/digital/bitstream/item/129639/1/ID-45393.pdf
   Cuidado: páginas menores falam em 4.000 litros; ficar com os 2.000
   da Embrapa e dizer "cerca de". Nada de incentivar cavar raiz de
   árvore alheia; a peça é a escala demonstrada em 3D (raiz em corte
   enchendo até a marca de 2.000 L ao lado de uma caixa-d'água comum).
5. **O concreto não seca: ele bebe a água** — @pyonglee, 25/12/2026
   (noite de 25, fora da janela por horas, mantido pelo padrão),
   ~2,3 mil curtidas/~25 comentários, animação 3D de concreto
   endurecendo debaixo d'água:
   https://www.instagram.com/reel/DhZEISlR1KX/
   Família do vídeo que viralizou (objeto comum com segredo): concreto
   endurece por reação química com a água (hidratação), não por secar;
   por isso pilar de ponte pode ser concretado submerso, e secar cedo
   demais enfraquece a peça. Conferência inicial (fraca, ver aceite):
   https://knowledge.integ.life/en/engineering/materials/why-concrete-hardens/
   Cuidado: antes do roteiro, trocar a conferência por fonte técnica
   (ACI, ABCP ou universidade) e abrir a fonte; sem isso o tema não
   entra em produção. Não copiar a animação do reel: 3D nosso, grão de
   cimento reagindo com a água em corte.

**Temas candidatos, já no formato monetizável (condução e comentário
nossos, 61-120s, trecho de terceiro só como evidência creditada, fonte
na tela, intro pelo `INTRO_3D.md`):**

1. "Reconheceram a mesma baleia 35 anos depois — pela cauda" (número
   absurdo + documento; frame 1: cauda em 3D com o padrão acendendo e
   os anos 1985 → 2020 contando na tela).
2. "Tem uma usina inteira escondida dentro desta montanha" (lugar
   proibido/escondido; frame 1: serra em corte 3D abrindo e mostrando
   a caverna com os geradores).
3. "Nesta ilha, é proibido entrar com metal" (lugar proibido +
   mistério documentado; frame 1: ilha em 3D, bússola girando, cinto e
   brinco barrados na porta).
4. "Esta árvore guarda 2.000 litros de água debaixo da terra" (número
   absurdo demonstrado; frame 1: raiz em corte enchendo ao lado de
   caixas-d'água empilhadas até a marca).
5. "O concreto não seca. Ele bebe a água" (objeto comum com segredo;
   frame 1: bloco em 3D submerso endurecendo, água entrando no grão).

**Fora, e por quê:** chave de carro com câmera espiã (@jornadatop,
29/12, ~7,7 mil curtidas/~800 comentários) — desejo alto, mas a peça
viraria vitrine de aparelho de espionagem; fora pela trava de
monetização e de direitos. Fenômeno de Nuremberg de 1561
(@caiofabiodaraujofilho, 26/12, ~5,9 mil curtidas) — o documento
existe, mas a amostra o vende como OVNI com imagem gerada; só entra um
dia como "o panfleto de 1561", sem afirmar nave nenhuma, e não é
prioridade com a fila atual. Limão gigante (@rgottino, 31/12) —
número sem documento nem segredo; pergunta boba pela porta do desejo.

**Critérios de aceite:**

- [ ] Temas 1 a 4 conferidos nas fontes citadas antes do roteiro, com
      a fonte prevista para aparecer na tela; divergências anotadas
      acima respeitadas no texto (35 anos com registros no meio; 720 m
      é desnível; "ilha magnética" é apelido; 2.000 L "cerca de").
- [ ] Tema 5 só entra em produção com fonte técnica (ACI, ABCP ou
      universidade) aberta e registrada aqui; sem isso fica pendente.
- [ ] Nenhuma peça usa foto, vídeo ou animação dos posts citados como
      base; terceiro só como evidência curta e creditada, explicação
      em 3D nosso, capa com o assunto real.
- [ ] Entrada na fila única segue a regra do `FILA_CURIOSIDADE.md`
      (radar novo entra na frente se passar no filtro), sem apagar
      tema existente e sem produzir nem postar sem ordem do Matheus.
- [ ] Ao concluir ou travar cada tema, marcar aqui com data e commit,
      sem apagar esta entrada.

**Retorno do Claude Code (01/01/2027), temas 1 a 3**, por ordem do Matheus ("Pode fazer", para baleia, usina e ilha):

| Vídeo | Duração | Pauta |
|---|---|---|
| baleia-41-anos | 61,3 s | `pautas/dados/2027-01-01-baleia-41-anos.yaml` |
| usina-na-montanha | 63,4 s | `pautas/dados/2027-01-01-usina-na-montanha.yaml` |
| ilha-sem-metal | 61,4 s | `pautas/dados/2027-01-01-ilha-sem-metal.yaml` |

- **Em rascunho na `@cortesecreto.br`**, com rótulo de IA e as duas verificações sem problema. Refazer as duas ao publicar.
- **Baleia: são 41 anos, não 35.** A ficha da CRC-10724 no Happywhale vai de 1985 (Nayarit) a 25/05/2026 (Califórnia), com 41 registros. Os 35 anos eram o par 1985 e 2020.
- **Usina:** as duas bombas de 1932 falharam (Diário do Grande ABC, 20/08/2017). A caverna ter nascido do medo de bomba é dita como lenda: ela só abriu em 1956. A altura do
  salão diverge entre as páginas da EMAE e ficou fora; o vídeo usa só os 120 m de comprimento.
- **Ilha:** a proibição de metal vale para o observatório, não para a ilha toda; o vídeo diz "uma casa onde metal é proibido". O equador magnético passou "por volta de 2012"
  (as fontes dizem 2012 e março de 2013).
- **Imagem:** três cenas 3D novas (cauda, montanha em corte, ilha) e 58 imagens livres baixadas sozinho (54 MB), em `registro/fotos_2027-01-01.csv`. Não há foto livre desta baleia
  nem da caverna: a tela avisa quando a foto é de outra jubarte ou de outra usina. As fotos da casa da ilha são do artigo de 2017, com licença CC BY.
- **Correção em 01/01/2027, depois da auditoria:** os três **não saem como estão**. Há fotos da própria baleia marcadas como domínio público no Happywhale, a confirmar uma a uma.
  Na usina, uma bomba atingiu a sala de controle (São Paulo Antiga) e a EMAE explica a caverna pela encosta difícil (Diário do Litoral). Motivos em `AUDITORIA_ZERO_A_CEM.md`.

**Retorno do Claude Code (02/01/2027), por ordem do Matheus ("Faça tudo"):** os três foram reescritos, remontados e salvos em rascunho novo na `@cortesecreto.br`, com rótulo de IA e as duas
verificações sem problema. **Nada foi publicado.**

| Vídeo | Título | Duração | Pergunta final |
|---|---|---|---|
| baleia-41-anos | Quem arrancou um pedaço da cauda desta baleia? | 63,9 s | Que nome você daria: Banguela ou Guerreira? |
| usina-na-montanha | O que está escondido dentro desta montanha? | 63,9 s | Se você fosse o guia de lá, contaria a lenda ou a verdade? |
| ilha-sem-metal | Nesta casa no Pará, ninguém entra de brinco | 63,1 s | O que você ia esquecer de tirar: brinco, cinto ou aliança? |

- **Baleia:** as fotos agora são da própria CRC-10724, com a licença lida na página de cada uma, e o 3D segue a cauda dela.
- **Usina:** o vídeo conta que as fontes não combinam sobre a bomba de 1932 (a revista Navigator diz que errou; a EMAE, que acertou). O motivo da caverna é o do engenheiro Barros Barreto
  (dissertação na UFABC, 2011): deslizamentos, falta de lugar para mais tubos e custo menor. O 3D tem os 6 geradores e o hidroavião S.55 da foto de 1929.
- **Correção do retorno acima:** a EMAE diverge na largura da caverna (21 ou 26 m), não na altura, que é 39 m em todas as páginas.
- **Ilha:** a foto da casa é a certa, e o 3D não exagera mais o efeito do brinco na bússola. A regra do brinco vem de uma fonte só (Instituto Serrapilheira, 2019).
- **Dúvidas que ficam:** a foto de 1966 da usina está no Commons como domínio público, e essa base pode ser discutida; a foto do deslizamento de 1928, em Santos, mostra buscas depois de uma
  tragédia real e leva aviso na tela.
- **Fotos novas:** 24, cerca de 14,7 MB, em `registro/fotos_2027-01-02.csv`.

---

### 2027-01-01 — Radar TikTok: pão enterrado de 800 anos, 37 anos preso pelo erro, cauda que volta diferente e pérola de 300 anos de mistério

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026), sob o nicho de curiosidades do `CURIOSIDADES.md`
  (31/12/2026), o `PAUTA_DESEJO.md` e a lei do `MONETIZACAO.md`. Busca
  social no Instagram, posts em português de 28/12/2026 a 01/01/2027
  ordenados por engajamento, mais conferência web das fontes. Comparado
  com este `MESTRE.md` e com a fila única do `FILA_CURIOSIDADE.md`
  (R1–R4 + nºs 1–30 + reservas): os quatro temas abaixo não estão nela.
  Isto é registro de pauta, não ordem de produzir ou postar: produção e
  postagem seguem a ordem do Matheus, a cadência e o teto do dia.
- **Prioridade:** alta para o tema 1 (maior engajamento da amostra,
  brasileiro e com artigo na *Science*), média-alta para os temas 2 e 3,
  média para o tema 4.
- **Status:** pendente

**Padrões observados (exemplos):**

1. **O pão enterrado que a ciência chamou de fungo por décadas** —
   @thainaiansen, 31/12/2026, ~71,3 mil curtidas/~311 comentários:
   https://www.instagram.com/reel/DhntRB4qZuN/
   O fato com documento: os "pães-de-índio" da Amazônia, massas escuras
   enterradas no solo, foram descritos nos anos 1970 como micélio de
   fungo; moradores já diziam que era comida. Estudo publicado na
   *Science* em 10/12/2026, com primeiras autoras Laura Furquim e Kelly
   Brandão (MAE-USP), analisou 44 exemplares (13 de escavações, 31
   achados por moradores), achou grãos de amido de batata-mairá,
   mandioca, milho, palmeira e pimenta, e datou seis por carbono-14: o
   mais antigo foi feito entre 1215 e 1435, antes da chegada dos
   europeus. Enterrar era a tecnologia de conservação. Conferência:
   https://consecti.org.br/estudo-revela-tecnologia-indigena-de-ate-800-anos-de-conservacao-de-paes-sob-o-solo-amazonico/
   e https://www.smithsonianmag.com/smart-news/archaeologists-kept-finding-mysterious-doughy-blobs-in-the-amazon-what-they-thought-was-fungus-turned-out-to-be-centuries-old-loaves-of-bread-180990042/
   Cuidado: "800 anos" é o teto do intervalo de datação, não idade
   cravada — dizer "feito entre 1215 e 1435". Só seis dos 44 foram
   datados. "Pão-de-índio" é o nome que as populações locais usam;
   explicar o nome, sem usar como piada. Nada de incentivar comer
   achado enterrado: há ingrediente que exige preparo para não fazer
   mal. Imagem do reel é de terceiros: evidência creditada no máximo;
   a explicação é nossa, em 3D (solo em corte, pão enterrado, amido no
   microscópio).
2. **Preso por 37 anos por uma marca de mordida** —
   @fatosdesconhecidos, 31/12/2026, ~44,8 mil curtidas/~568
   comentários: https://www.instagram.com/p/DhoXdauqF4-/
   O fato com documento: Robert DuBoise foi preso aos 18 anos, em 1983,
   em Tampa (Flórida), condenado em 1985 com base em análise de marca
   de mordida (hoje desacreditada como ciência forense) e depoimento de
   informante de cadeia que depois se retratou; passou quase 37 anos
   preso, parte no corredor da morte. A prova biológica era dada como
   destruída desde 1990, mas lâminas guardadas no instituto médico-legal
   foram achadas em 2020: o DNA o excluiu e ele saiu em agosto de 2020,
   aos 55 anos. Em fevereiro de 2024, Tampa aprovou acordo de US$ 14
   milhões. Conferência:
   https://www.floridainnocence.org/stories-of-freedom-robert-duboise/
   e https://www.forensicmag.com/568262-Robert-DuBoise-Officially-Exonerated-from-Murder-Charge-After-Nearly-37-Years/
   Cuidado de monetização e de respeito: o crime original envolveu
   violência sexual e morte de uma jovem de 19 anos — a peça é sobre o
   erro forense, sem detalhe do crime, sem foto da vítima, sem encenação
   e sem nomear como culpados os homens que o DNA apontou (foram
   acusados; não é nossa sentença). Passar na trava de monetização
   antes do roteiro; se o risco de limitação for alto, o tema espera.
   Foto do post é de terceiros: evidência creditada no máximo; linha do
   tempo 1983 → 2020 e a gaveta da prova em 3D nosso.
3. **A cauda do teiú volta — mas volta outra** — @biologohenrique,
   31/12/2026, ~14,2 mil curtidas/~569 comentários (comentário muito
   acima da média da amostra: sinal de desejo):
   https://www.instagram.com/reel/Dhc6lH8PU8A/
   O fato com documento: o teiú solta a cauda num plano de fratura da
   vértebra para escapar (autotomia) e a cauda destacada continua se
   mexendo; a que regenera não tem as vértebras segmentadas da
   original — cresce sobre um tubo de cartilagem, com escamas e cor
   diferentes, e pode bifurcar se a quebra for parcial (há caso
   científico de seis pontas em *Salvator merianae*). Conferência:
   https://www.scielo.org.ar/pdf/cherp/v30n1/v30n1a03.pdf
   e https://pubmed.ncbi.nlm.nih.gov/25596336/
   Cuidado: a espécie do animal do vídeo não está confirmada — não
   afirmar que é *Salvator merianae*. Nada de incentivar puxar cauda de
   animal: perder a cauda custa locomoção, defesa e reprodução, e
   dizer isso é a virada. O vídeo é reação a material de terceiro:
   nunca usar a imagem como base; teiú e cauda em 3D nosso, corte da
   vértebra acendendo o plano de fratura.
4. **1,7 miligrama de pó resolveu um mistério de 300 anos** —
   @biobiochile, 30/12/2026, ~7,7 mil curtidas/~47 comentários (post em
   espanhol; o estudo é o fato):
   https://www.instagram.com/p/Dhldd1SjUyN/
   O fato com documento: uma pérola natural de 18,83 quilates (3,77 g,
   cerca de 16 mm) foi furada num ponto irregular e 1,7 mg do pó
   entregou DNA de *Nautilus pompilius*, o molusco parente do polvo —
   primeira prova conclusiva de que um cefalópode vivo faz pérola
   natural livre, especulação aberta desde o século XVII. Estudo na
   *Current Biology*, 21/12/2026 (Universidade de Zurique e Instituto
   Gemológico Suíço). Conferência:
   https://www.earth.com/animals/scientists-used-dna-to-prove-a-nautilus-made-a-pearl-a-first-for-any-living-octopus-relative/
   Cuidado: os 300 anos são do mistério, não da pérola — a datação
   situa a formação dela na segunda metade do século XX. Dizer isso na
   peça é o que separa curiosidade de boato. Não prometer valor nem
   preço de pérola. Imagem do post é de terceiros: pérola e nautilo em
   3D nosso, camadas concêntricas abrindo até o DNA.

**Temas candidatos, já no formato monetizável (condução e comentário
nossos, 61-120s, trecho de terceiro só como evidência creditada, fonte
na tela, intro pelo `INTRO_3D.md`):**

1. "A ciência chamou de fungo. Era pão de 800 anos" (mistério
   documentado + história real absurda; frame 1: solo da Amazônia em
   corte 3D abrindo e mostrando o pão enterrado, anos 1215–1435 na
   tela).
2. "Ele ficou 37 anos preso. A prova estava numa gaveta" (história real
   absurda com documento; frame 1: gaveta em 3D abrindo com as lâminas,
   contador 1983 → 2020 correndo).
3. "O teiú perde a cauda e ganha outra — mas não é a mesma" (corpo com
   segredo; frame 1: cauda em 3D soltando no plano de fratura e a nova
   crescendo torta ao lado da original).
4. "Furaram a pérola e acharam o DNA do dono" (objeto com segredo +
   mistério de 300 anos; frame 1: pérola em 3D sendo furada, o pó
   virando a concha espiral do nautilo).

**Fora, e por quê:** desaparecimentos e crimes recentes em andamento
que dominaram a amostra (caso Thays e semelhantes, com dezenas de
milhares de curtidas) — acusação sem documento fechado, dor de família
viva e risco direto de monetização; fora pela trava, mesmo com desejo
alto. Jovem da chaminé (@jumcassini, 29/12, ~23 mil curtidas) confirma
o desejo, mas já é o nº 4 da fila. Ilha da Queimada Grande repetiu em
vários posts e já está no ar. Máscaras de Chumbo repetiu e já é reserva
da fila. Lista genérica de "fatos do corpo" (@ga.meireles, 28/12,
~16,6 mil curtidas) é padrão de formato, não pauta: sem fato único
verificável, não entra. Curiosidades do Grêmio (@gremio, 30/12, ~11 mil
curtidas) valem pelo padrão — converter número absurdo em comparação
visual (voltas na Terra, filmes) —, não como pauta de clube, por
direitos e nicho fechado. Furo da janela do avião e furo da tampa
repetiram em vários posts: já feitos, é a família confirmando, não
novidade.

**Critérios de aceite:**

- [ ] Temas 1, 3 e 4 conferidos nas fontes citadas antes do roteiro,
      com a fonte prevista para aparecer na tela; divergências anotadas
      acima respeitadas no texto (1215–1435 sem cravar 800; espécie do
      teiú do vídeo não afirmada; 300 anos é do mistério, não da
      pérola).
- [ ] Tema 2 só entra em produção depois de passar na trava de
      monetização registrada aqui, sem detalhe do crime, sem foto da
      vítima e sem nomear culpados pelo DNA; se travar, marcar
      `bloqueado` dizendo o risco, sem apagar o tema.
- [ ] Nenhuma peça usa foto, vídeo ou animação dos posts citados como
      base; terceiro só como evidência curta e creditada, explicação
      em 3D nosso, capa com o assunto real.
- [ ] Entrada na fila única segue a regra do `FILA_CURIOSIDADE.md`
      (radar novo entra na frente se passar no filtro), sem apagar
      tema existente e sem produzir nem postar sem ordem do Matheus.
- [ ] Ao concluir ou travar cada tema, marcar aqui com data e commit,
      sem apagar esta entrada.

**Retorno do Claude Code (01/01/2027):** lidos, nenhum em produção. A auditoria do mesmo dia (`AUDITORIA_ZERO_A_CEM.md`, parte 6) sugere pão enterrado e 37 anos preso no meio da
fila, o segundo só depois da trava de monetização, e teiú e pérola na reserva. A ordem da fila espera o Matheus.

### 2027-01-02 — Radar TikTok (reserva, sem furar a fila): Etiópia em 2019, tigresa de 29 filhotes e preguiça gigante no Poço Azul

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026), sob o nicho de curiosidades do `CURIOSIDADES.md`
  (31/12/2026), o `PAUTA_DESEJO.md` e a lei do `MONETIZACAO.md`. Busca
  social no Instagram, posts em português de 31/12/2026 a 02/01/2027
  ordenados por engajamento, mais conferência web das fontes. Comparado
  com este `MESTRE.md` e com a fila única do `FILA_CURIOSIDADE.md`: os
  três temas abaixo não estão nela.
- **Prioridade:** média, como reserva. **Não entra na frente da fila.**
- **Status:** pendente (reserva, sem ordem de produzir ou postar)

**Por que reserva, e não frente da fila:** a fila já está profunda —
27 temas numerados pendentes (nºs 4 a 30), o R4 (umbuzeiro), o concreto
esperando fonte técnica e os 4 temas do radar de 01/01/2027 ainda sem
posição decidida — e os três rascunhos de 01/01 (baleia, usina, ilha)
estão parados pela auditoria, sem correção nem postagem. Empilhar tema
novo na frente agora só aumenta a pilha. Os três abaixo ficam registrados
como reserva: só sobem como troca nomeada por um tema mais fraco da fila,
por decisão do Matheus, ou quando a fila andar. Exceção de janela: o
tema 1 perde força depois de janeiro (o gancho é a virada do ano); se o
Matheus quiser aproveitá-lo, é troca, não acréscimo. Produção e postagem
seguem a ordem dele, a cadência e o teto do dia.

**Padrões observados (exemplos):**

1. **O país que ainda está em 2019 — e tem 13 meses** —
   @fatosdesconhecidos, 01/01/2027, ~49,8 mil curtidas/~742 comentários
   (maior engajamento da amostra):
   https://www.instagram.com/p/DhqI3wTh8br/
   O fato com documento: a Etiópia usa calendário próprio, de 13 meses
   (12 de 30 dias e o Pagume, de 5 ou 6 dias), com ano-novo em 11 ou 12
   de setembro; entrou em 2019 em 11/09/2026 e só chega a 2020 em
   12/09/2027 — diferença de sete a oito anos para o gregoriano, por
   contagem histórica distinta da época do nascimento de Jesus.
   Conferência:
   https://noticias.uol.com.br/internacional/ultimas-noticias/2026/12/30/enquanto-mundo-se-prepara-para-2027-este-pais-ainda-esta-em-2019.ghtm
   Cuidado: não é "atraso" nem erro — é outro calendário, oficial e em
   uso diário; dizer isso é a virada. O tema requenta todo ano-novo: o
   desejo medido é da janela de janeiro, não novidade permanente.
   Imagem do post é de terceiros: evidência creditada no máximo; a
   explicação é nossa, em 3D (dois calendários lado a lado, o 13º mês
   nascendo dos dias que sobram).
2. **A tigresa que teve 29 filhotes e ganhou funeral** —
   @fatosdesconhecidos, 02/01/2027, ~34,7 mil curtidas/~106 comentários:
   https://www.instagram.com/p/DhsVsoaBmsI/
   O fato com documento: Collarwali (T-15), da Reserva de Pench, na
   Índia, teve 29 filhotes em oito ninhadas, 25 até a idade adulta,
   segundo a autoridade nacional de conservação de tigres (NTCA), que
   a homenageou até com selo comemorativo em 2022. Morreu em janeiro de
   2022, com cerca de 16 anos, e foi cremada com ritos e flores pela
   equipe da reserva e moradores. Conferência:
   https://ntca.gov.in/assets/uploads/stripes/Stripes_VOL_13_Issue_3.pdf
   e https://phys.org/news/2022-01-india-farewell-supermum-tiger-collarwali.html
   Cuidado: 29 é o total da vida, em oito ninhadas — nunca "29 de uma
   vez". Sem imagem do corpo como abertura; a peça é o número
   demonstrado (árvore de 29 filhotes em 3D, o colar de 2008 que deu o
   nome) e o funeral entra só como fecho respeitoso, sem encenação.
   Foto do post é de terceiros: evidência creditada no máximo.
3. **A costela de 1,20 m no fundo da água azul** —
   @temciencianissooficial, 01/01/2027, ~5,5 mil curtidas/~54
   comentários: https://www.instagram.com/reel/Dhq04ihAlEn/
   O fato com documento: no Poço Azul, em Nova Redenção (BA), o maior
   sítio paleontológico submerso do Brasil, mergulhadores acharam um
   crânio em 1995 e uma costela de 1,20 m em 1997; em 2005 a equipe de
   Cástor Cartelle retirou fósseis de 14 espécies, entre eles o
   esqueleto quase completo de uma preguiça-gigante
   (*Eremotherium laurillardi*, até ~6 m), extinta há cerca de 11 mil
   anos. Conferência:
   https://www.ige.unicamp.br/terraedidatica/v12_3/PDF12_3/Td-123-2.pdf
   e https://www.atlasobscura.com/places/poco-azul-blue-pool
   Cuidado: como os animais foram parar no fundo é hipótese dos
   pesquisadores (armadilha natural), não fato fechado — dizer assim.
   Não confundir com o Poço Encantado, vizinho. Nada de incentivar
   mergulho em área de fóssil. O reel é de terceiros e já é animação 3D
   do mesmo tema: nunca usar a imagem nem copiar o roteiro; caverna em
   corte e preguiça em 3D nossos.

**Temas candidatos, já no formato monetizável (condução e comentário
nossos, 61-120s, trecho de terceiro só como evidência creditada, fonte
na tela, intro pelo `INTRO_3D.md`):**

1. "O mundo entrou em 2027. Este país ainda está em 2019" (número
   absurdo demonstrado; frame 1: dois calendários em 3D, 2027 de um
   lado, 2019 do outro, e o 13º mês aparecendo).
2. "Esta tigresa teve 29 filhotes. E ganhou um funeral" (história real
   absurda com documento; frame 1: árvore em 3D com 29 filhotes
   acendendo um a um ao lado da mãe).
3. "Acharam uma costela de 1,20 m no fundo desta água azul" (mistério
   documentado + lugar proibido; frame 1: caverna em corte 3D, a
   câmera descendo até o esqueleto da preguiça-gigante).

**Fora, e por quê:** Napoleão saindo andando das conversas
(@fatosdesconhecidos, 01/01, ~33,4 mil curtidas/~593 comentários) —
desejo alto, mas é anedota de temperamento sem documento fechado; fora
pela porta da segurança. A amostra repetiu o que já está na fila, na
reserva ou no ar — Máscaras de Chumbo e Lago Azul de Niquelândia
(reservas), Ilha da Queimada Grande (já feita), pão enterrado da
Amazônia (radar de 01/01) — repetição confirma a família, não é
novidade. OVNI sobre o Sol e "mistério no céu" de Sapopema — boato sem
documento, fora. Caso Thays e crimes recentes em andamento — acusação
sem documento fechado e dor de família viva, fora pela trava, mesmo
com desejo alto.

**Critérios de aceite:**

- [ ] Nenhum dos três entra em produção como acréscimo à fila: só como
      troca nomeada por tema mais fraco, decidida pelo Matheus, ou
      quando a fila andar; registrar aqui a troca, sem apagar tema
      existente.
- [ ] Tema 1, se for aproveitado, só dentro da janela de janeiro de
      2027 com o gancho da virada; fora dela, reavaliar o desejo antes
      de produzir.
- [ ] Temas conferidos nas fontes citadas antes do roteiro, com a fonte
      prevista para aparecer na tela; cuidados acima respeitados no
      texto (calendário próprio, não atraso; 29 em oito ninhadas;
      armadilha do Poço Azul é hipótese).
- [ ] Nenhuma peça usa foto, vídeo ou animação dos posts citados como
      base; terceiro só como evidência curta e creditada, explicação
      em 3D nosso, capa com o assunto real.
- [ ] Ao concluir ou travar cada tema, marcar aqui com data e commit,
      sem apagar esta entrada.

**Retorno do Claude Code (02/01/2027):** lido. Os três ficam na reserva, como o Mestre pediu: nenhum entrou na fila nem em produção.

---

## Modelo de nova entrada (para o Mestre)

**Retorno do Claude Code (2026-12-26, branch `feat/pipeline-cortes`):**

- Modelos em `templates/formatos.yaml`: `noticia` (exige link do fato), `frase` (fala fixa no topo), `momento`, `top` (critério dito, contagem e comentário em cada item) e `comunidade` (exige registro do consentimento).
- Vídeos de prova com material sintético, todos em 1080x1920 e aprovados no gate:

| Modelo | Duração | Nossa narração | Volume |
|---|---|---|---|
| comunidade | 65.2 s | 57% | -14.2 LUFS |
| frase | 64.6 s | 58% | -14.23 LUFS |
| momento | 65.2 s | 57% | -14.19 LUFS |
| noticia | 67.8 s | 60% | -14.2 LUFS |
| top | 65.2 s | 72% | -14.2 LUFS |

- Ficam só na máquina (`saida/prova`); `python tests/prova.py` gera de novo.
- Retenção e compartilhamento por modelo: sem dados, nada foi publicado ainda.

### AAAA-MM-DD — Título curto

- **Origem:** de onde veio (ideia do Matheus, radar do Mestre, post que ele mandou)
- **Prioridade:** alta | média | baixa
- **Status:** novo

**O que fazer:** descrição objetiva, já decidida.

**Critérios de aceite:**

- [ ] item verificável
