# MESTRE.md — Ponte do Mestre com o Claude Code (TikTok)

Este arquivo é mantido pelo **Mestre** (agente pessoal do Matheus) via GitHub. Ele alimenta este repositório com temas de **podcast, jogos e cortes estourados de streamers**, para o Claude Code enxergar automaticamente na próxima sessão, sem o Matheus copiar e colar nada.

**Como funciona**

- O `CLAUDE.md` na raiz manda o Claude Code ler este arquivo no início de toda sessão (depois de `git pull`) e resumir os itens `novo`/`pendente`/`executar` para o Matheus.
- Cada entrada tem data, origem, prioridade, status e critérios de aceite. Status: `novo`, `pendente`, `executar`, `feito`, `bloqueado`, `descartado` (só o Matheus descarta).
- Ao concluir, o Claude Code marca `feito` com data, resumo e commit/PR. Ao travar, `bloqueado` dizendo o que falta. **Nunca apagar entradas.**
- **Separação:** este repo é só TikTok (podcast/jogos/cortes de streamers). O canal do YouTube (tecnologia/IA/jogos/negócios) vive no repositório YOUTUBE, com radar próprio. Não misturar pautas entre os dois.
- **Direitos:** corte é conteúdo de terceiros. Nada de repostar corte cru de outro perfil; matéria-prima é a live/episódio original, com edição e valor próprios, crédito na tela e na legenda, respeitando a política de cortes de cada criador. Detalhes no `CLAUDE.md`.

---

## Entradas

### 2026-12-26 — Radar inicial: podcast, jogos e cortes de streamers

- **Origem:** pedido do Matheus ao Mestre em 26/12/2026, ao criar este repositório. Busca em reels em português das últimas ~2 semanas, ordenados por engajamento, com foco em Coringa como exemplo.
- **Prioridade:** alta
- **Status:** pendente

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

- [ ] Pipeline definido: fonte original (live/episódio) → seleção → edição própria → legenda → crédito → publicação, sem repostar corte de terceiros
- [ ] Lista de criadores/podcasts monitorados e a política de cortes de cada um registrada aqui
- [ ] Gate de direitos no fluxo: sem crédito, sem edição própria ou com proibição do criador, não publica
- [ ] Primeiros 5 vídeos em dry-run/revisão antes de publicar, relatados aqui
- [ ] Status desta entrada atualizado aqui, com commit/PR

**Busca constante:** o Matheus autorizou em 26/12/2026 que o Mestre repita esta busca de forma recorrente e atualize este arquivo sozinho, sem pedir confirmação a cada vez, mantendo a separação do projeto YouTube. Cada atualização entra como nova entrada datada "Radar TikTok", sem apagar anteriores e sem duplicar pauta já registrada.


### 2026-12-26 — Análise de largada: onde está o espaço (e onde não está)

- **Origem:** análise do Mestre em 26/12/2026, a pedido do Matheus, a partir de reels em português das últimas ~2 semanas (Coringa/streamers e cortes de podcast).
- **Prioridade:** alta
- **Status:** executar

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
- [ ] Criadores/podcasts âncora e políticas de cortes registrados aqui
- [ ] Pipeline com gate de direitos funcionando (sem crédito/edição própria, não publica)
- [ ] 10 primeiros vídeos em revisão relatados aqui
- [ ] Nenhuma pauta do projeto YouTube misturada aqui, e vice-versa
- [ ] Status desta entrada atualizado aqui, com commit/PR


### 2026-12-26 — Análise de vídeos para criação: anatomia, especificação e primeiros 10

- **Origem:** análise do Mestre em 26/12/2026, a pedido do Matheus para começar a criação. Base: reels em português da última semana de cortes de streamers (Coringa como âncora) e podcast.
- **Prioridade:** máxima
- **Status:** executar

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
- [ ] Políticas de cortes dos âncoras registradas aqui
- [ ] Pipeline na especificação, com gate de direitos testado
- [ ] 10 vídeos em revisão relatados aqui
- [ ] Dados dos primeiros lotes registrados por formato
- [ ] Separação do projeto YouTube mantida
- [ ] Status desta entrada atualizado aqui, com commit/PR


### 2026-12-26 — Manual de edição do zero (EDICAO.md) para implementar

- **Origem:** pedido do Matheus em 26/12/2026: ensinar o Claude Code do zero
  na edição — como criar o vídeo, formatação, quando incluir áudio/música/
  narração, tudo.
- **Prioridade:** máxima
- **Status:** executar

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
- [ ] Templates e pipeline implementados conforme o `EDICAO.md`
- [ ] Testes de padrão e gate de direitos rodando
- [ ] 1 vídeo de prova por formato em revisão, relatado aqui
- [ ] Status desta entrada atualizado aqui, com commit/PR


### 2026-12-26 — CORREÇÃO DE MONETIZAÇÃO: formato refeito dentro da regra

- **Origem:** ordem do Matheus em 26/12/2026: tudo dentro da lei de
  monetização, corrigir o que não estiver, sem perder muita qualidade.
- **Prioridade:** máxima, antes de produzir qualquer vídeo
- **Status:** executar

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
- [ ] Pipeline e testes no padrão do `MONETIZACAO.md`
- [ ] Vídeos de prova no formato monetizável relatados aqui
- [ ] Nenhum corte cru na fila de publicação
- [ ] Status desta entrada atualizado aqui, com commit/PR


### 2026-12-26 — Auditoria de vídeos estourados para implementar templates

- **Origem:** pedido do Matheus em 26/12/2026: auditar vídeos reais em alta do
  tema (formato, edição, imagem, tudo) e subir para o GitHub para ensinar o
  Claude Code a partir dos vídeos de verdade.
- **Prioridade:** alta
- **Status:** executar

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
- [ ] Templates implementados conforme a auditoria e a lei de monetização
- [ ] Vídeo de prova por template em revisão, relatado aqui
- [ ] Status desta entrada atualizado aqui, com commit/PR

### 2026-12-26 — Radar TikTok: Casimiro/CazéTV e Free Fire lideram a semana

- **Origem:** radar recorrente do Mestre (autorizado pelo Matheus em
  26/12/2026). Busca social no Instagram, reels em português de 19 a
  26/12/2026, ordenados por engajamento. Comparado com as entradas
  anteriores deste arquivo e com `AUDITORIA_VIDEOS.md`: os nomes abaixo
  ainda não estavam registrados como âncoras.
- **Prioridade:** alta
- **Status:** pendente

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

- [ ] Políticas de cortes de Casimiro/CazéTV, Pobretin e A Magia do Buteco
      verificadas e registradas aqui; sem política clara, o âncora não entra
- [ ] Cada tema produzido só em 61-120s com condução nossa, trecho como
      evidência, crédito e gate de monetização aprovado
- [ ] Nenhum corte cru, compilação sem tese ou vídeo <60s como peça principal
- [ ] Separação do projeto YouTube mantida (só repo TIKTOK)


### 2026-12-26 — Banco de 30 dias e nova cadência padrão

- **Origem:** ordem do Matheus em 26/12/2026.
- **Prioridade:** máxima
- **Status:** executar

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
- [ ] Status desta entrada atualizado aqui, com commit/PR


### 2026-12-26 — Realidade visual também no TikTok: mostrar o real

- **Origem:** mesma correção do YouTube, confirmada pelo Matheus para os dois
  projetos em 26/12/2026.
- **Prioridade:** máxima
- **Status:** executar

Criado `REALIDADE_VISUAL.md` neste repositório, referenciado no `CLAUDE.md`:
momento real da live/podcast/jogo na tela nos primeiros 2 segundos, nossa
condução sobre a evidência, fonte original com política de cortes verificada,
sem foto parada/manchete, sem simulação e sem corte cru. Gate de realidade
somado ao gate de monetização.

**Critérios de aceite:**
- [ ] Templates e roteiros no padrão do `REALIDADE_VISUAL.md`
- [ ] Vídeos de prova relatados aqui, com commit/PR
- [ ] Status desta entrada atualizado aqui


### 2026-12-27 — Fila prioritária: 10 conteúdos só de GTA VI na frente da lista

- **Origem:** ordem do Matheus em 27/12/2026.
- **Prioridade:** máxima, antes do banco de 30 dias
- **Status:** executar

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

---

## Modelo de nova entrada (para o Mestre)

### AAAA-MM-DD — Título curto

- **Origem:** de onde veio (ideia do Matheus, radar do Mestre, post que ele mandou)
- **Prioridade:** alta | média | baixa
- **Status:** novo

**O que fazer:** descrição objetiva, já decidida.

**Critérios de aceite:**

- [ ] item verificável
