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

---

## Modelo de nova entrada (para o Mestre)

### AAAA-MM-DD — Título curto

- **Origem:** de onde veio (ideia do Matheus, radar do Mestre, post que ele mandou)
- **Prioridade:** alta | média | baixa
- **Status:** novo

**O que fazer:** descrição objetiva, já decidida.

**Critérios de aceite:**

- [ ] item verificável
