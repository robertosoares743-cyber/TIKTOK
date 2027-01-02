# CLAUDE.md — Projeto TikTok (cortes e temas virais)

Sistema de conteúdo vertical curto para TikTok em pt-BR, alimentado pelo **Mestre** (agente pessoal do Matheus) com **qualquer tema de público grande** (leque do `TEMAS_AMPLOS.md`, decisão do Matheus em 29/12/2026): figuras públicas com fato, futebol, streamers e podcast, jogos, IA, negócios, famosos, Brasil, ciência e debate com dados. Este repositório é separado do projeto YouTube: o tema pode ser o mesmo, a **peça nunca** (ver separação abaixo).

## Ponte com o Mestre — LEIA EM TODA SESSÃO

O Mestre registra neste repositório, no arquivo **`MESTRE.md`** na raiz, os temas, cortes e formatos em alta que ele pesquisa, com data, origem, prioridade, status e critérios de aceite.

Protocolo obrigatório no início de **toda** sessão do Claude Code neste projeto:

1. Rode `git pull` (ou avise o Matheus se houver conflito/alterações locais que impeçam) para enxergar a versão mais recente do `MESTRE.md`.
2. Leia o `MESTRE.md` inteiro e identifique os itens com status `novo`, `pendente` ou `executar`.
3. Antes de qualquer outra tarefa, mostre ao Matheus um resumo curto do que há de novo/pendente, em ordem de prioridade.
4. Itens marcados `executar` são ordem do Matheus: implemente seguindo os critérios de aceite. Itens `pendente` aguardam aprovação dele.
5. Ao concluir, atualize o status no `MESTRE.md` para `feito`, com data, o que foi feito e o commit/PR. Se travar, marque `bloqueado` dizendo exatamente o que falta.
6. Nunca apague entradas do `MESTRE.md`. O Mestre lê os status para saber o que já foi feito sem o Matheus repetir.

## Auditoria de pedidos e erros — LEIA EM TODA SESSÃO

Ordem do Matheus em 26/12/2026: o `AUDITORIA_PEDIDOS.md` é a **base de todo pedido**. Ele reúne as ordens vigentes dele, cada erro já cometido com a regra que o evita, o roteiro fixo de conferência e o que sempre pede o ok dele.

1. Leia o arquivo inteiro no início da sessão, logo depois do `MESTRE.md`.
2. Confira cada pedido novo contra as ordens vigentes e siga o roteiro fixo antes de montar, aprovar e publicar.
3. Correção nova do Matheus ou erro novo entra no arquivo no mesmo dia, com a regra que evita repetir. Nada é apagado.

## Dois repositórios, sempre iguais

Ordem do Matheus em 26/12/2026: toda alteração vai para os **dois** repositórios.

- `origin`: `https://github.com/Matheus-Senff/TIKTOK.git` (é onde o Mestre/Muse publica).
- `roberto`: `https://github.com/robertosoares743-cyber/TIKTOK.git` (cópia completa).

1. No início da sessão, depois do `git pull`, repasse o que o Muse publicou: `git push roberto origin/main:main`.
2. A cada commit, envie o ramo para os dois: `git push origin <ramo>` e `git push roberto <ramo>`.
3. Nunca use `--force`. Se o segundo repositório recusar por ter mudança própria, pare e avise o Matheus.
4. Computador novo: `git remote add roberto https://github.com/robertosoares743-cyber/TIKTOK.git`.
5. Juntar ao `main` (ordem do Matheus em 27/12/2026): merge direto pelo `git` local, sem PR. Antes, `git fetch`, juntar o `main` novo no ramo e rodar os testes; depois, enviar o `main` aos dois repositórios.

## Downloads: o que baixo sozinho e o que pede ok

Ordem do Matheus em 27/12/2026: tudo o que for liberado sem perder monetização pode ser baixado sem perguntar.

**Baixo sozinho** o material que pode entrar em vídeo com `monetizacao: recompensas` e passa nas travas:

- Foto, vídeo ou áudio em domínio público, CC0 ou CC BY (as mesmas licenças que `gates.imagem_real` aceita).
- Episódio que o próprio canal marcou como Creative Commons, conferido episódio por episódio.
- Episódio ou live de criador com autorização pública de cortes em `criadores.yaml` (`permitida` ou `com_condicoes`), dentro das condições dele.

**Continua pedindo o ok**, com nome, origem e tamanho:

- Material oficial de empresa, como as cenas da Rockstar: é liberado, mas o vídeo fica fora da monetização.
- Criador em `decisao_do_dono` ou `nao_verificada`, e criador cuja autorização depende de campeonato.
- Licença que não esteja clara na página de origem. Na dúvida, pergunto.

Limites que valem sempre:

1. Só imagem, vídeo e áudio. Programa, instalador e script nunca entram nesta regra.
2. Nunca uso login, cookie nem resolvo verificação de robô para conseguir baixar.
3. Depois de cada lote baixado sozinho, registro nome, origem, tamanho e licença na pauta e aviso o Matheus.
4. Só o Matheus amplia esta lista. Em sessão nova, confirmo uma vez no início se a liberação continua valendo.

## Separação dos projetos (não confundir)

| | Este projeto (TIKTOK) | Projeto YOUTUBE (Império em Jogo) |
|---|---|---|
| Plataforma | TikTok, vertical curto | YouTube, vídeo longo + Shorts |
| Tema | Leque amplo do `TEMAS_AMPLOS.md` (sem nicho desde 29/12/2026) | O mesmo leque, em peça própria |
| Formato | Corte editado, reação, compilação comentada, tema do momento | Documentário/análise com roteiro e visual próprios |
| Fonte de pauta | Radar de cortes/podcasts/streamers do Mestre neste repo | Radar Instagram do Mestre no repo YOUTUBE |

Regra (revista em 29/12/2026, `TEMAS_AMPLOS.md`): o tema não separa mais os projetos; o que separa é a peça. Um assunto pode sair nos dois, cada um com roteiro, título, capa e material próprios, nunca o mesmo vídeo. **A fila de conteúdo pode ser a mesma nos dois** (ordem do Matheus em 31/12/2026: `FILA_CURIOSIDADE.md`). A regra antiga, que proibia pauta de corte no YouTube e pauta de IA e negócios aqui, caiu.

## Trava de direitos e monetização (não negociável)

Corte de streamer e de podcast é conteúdo de terceiros. Sem cuidado, isso derruba monetização e gera strike/remoção no TikTok. Regras:

- **Nunca repostar corte cru** de outro perfil de cortes. A matéria-prima é a live/episódio original, e o vídeo precisa ter edição e valor próprios: seleção, contexto, legenda, comentário/reação, ritmo. Corte idêntico ao de outra conta é conteúdo reutilizado.
- **Crédito sempre:** streamer/podcast e plataforma de origem na tela e na legenda.
- **Respeitar a política de cada criador/podcast** sobre cortes. Se um criador proíbe ou pede remoção, para de usar e registra aqui. Na dúvida, não publica.
- **Sem música licenciada** fora da biblioteca do TikTok; sem trecho de TV/filme/jogo como base do vídeo.
- **Sem exposição de dados pessoais** (telefone vazado, endereço), sem humilhação/assédio a pessoa comum, sem conteúdo que o TikTok restringe por idade se a conta busca monetização.
- **Boato de fofoca não é fato:** tema de podcast/streamer entra como entretenimento e opinião, nunca como notícia confirmada sem fonte.
- Segredos só em `.env`/Secrets, nunca no Git. Custos e cotas de API respeitados e registrados.

### Exceção: material oficial de jogo (GTA VI)

Ordem do Matheus em 26/12/2026: vídeo de GTA VI usa as cenas reais que a própria Rockstar oferece para baixar em https://www.rockstargames.com/VI/media, como no projeto YouTube.

- A [política da Rockstar](https://support.rockstargames.com/articles/7bNaeoMFTV0iUDGhStTXvz/policy-on-posting-copyrighted-rockstar-games-material) só aceita vídeo de fã **que não gera dinheiro** e não estraga a história. Na pauta: `criador: rockstar` e `monetizacao: nenhuma`. Quando a conta entrar nas Recompensas, estes vídeos ficam de fora.
- Trechos curtos, sem o som do jogo, com a origem na tela e no máximo metade do vídeo. O resto é foto real de licença livre. A voz e a leitura são nossas.
- Nada da história ou do final, vazamento, trapaça ou mod. Rótulo do que é jogo e do que é vida real quando houver comparação.
- As travas estão em `gates.oficial`, `gates.pagamento` e `gates.imagem_real`. Se a Rockstar pedir a remoção, o vídeo sai.

### Exceção: Coringa, Casimiro, Podpah e Flow

Decisão do Matheus em 26/12/2026: usar estes quatro **sem autorização escrita deles**. Não achei regra pública de cortes de nenhum; o risco de remoção ou aviso no TikTok é da conta e ele assumiu.

- Em `criadores.yaml` eles ficam com `politica: decisao_do_dono` e `ordem: {por, em}`. Isso **não** é autorização do criador, e só o Matheus pode pôr outro nome nesse estado.
- Trecho curto como prova, com a nossa condução e crédito na tela e na descrição. Nada de transmissão esportiva nem vídeo de terceiro que eles estejam assistindo.
- Se um deles pedir remoção, o vídeo sai, ele volta a ficar bloqueado e isso é registrado aqui.

## Auditoria de vídeos estourados (referência de forma)

Antes de criar formatos/templates, leia o `AUDITORIA_VIDEOS.md`: auditoria de vídeos reais em alta do tema (formato, edição, imagem, texto, áudio), o que copiar da forma, o que está fora da lei de monetização e os templates traduzidos para o projeto. Copiar forma, nunca material de terceiros.
## Monetização e edição: leitura obrigatória (prevalece sobre tudo)

Antes de produzir qualquer vídeo, leia e siga o `MONETIZACAO.md` (lei de
monetização: nada de corte cru ou edição leve; 61-120s com condução e
comentário nossos, trecho de terceiro só como evidência, gate aprovado) e o
`EDICAO.md` (manual de edição: formatação, zonas seguras, layouts, legenda,
matriz de áudio, montagem, pipeline e checklist), corrigido pela prevalência
do `MONETIZACAO.md`. Instrução anterior em conflito com isso está revogada.

## Idioma: português do Brasil é o padrão

O público é brasileiro (ordem do Matheus em 26/12/2026). Narração, legenda, gancho, cartela, capa, descrição, hashtags, bio e respostas saem **em português do Brasil**. Só ficam em outra língua os nomes próprios, como título de jogo, estúdio e evento. Havendo palavra em português, use a em português: análise em vez de "review", jogos em vez de "games". Fala original em outra língua só entra com legenda em português.

**Precedência (auditoria de 28/12/2026):** português do Brasil vale para toda peça, salvo a versão em outro idioma feita pelo `INTERNACIONAL.md`. Essa versão é uma peça separada (`idioma: en` na pauta), só em tema que viaja, com voz licenciada, todos os textos traduzidos e legenda revisada; a trava é `gates.idioma`. Corte de streamer brasileiro não ganha versão em inglês. Em qual conta a peça em inglês é publicada é decisão do Matheus e ainda está em aberto.

**Legenda pequena em inglês em todo vídeo (ordem do Matheus em 29/12/2026):** para pegar público de fora sem incomodar o brasileiro, todo vídeo em português, de qualquer formato, leva uma segunda legenda em inglês, pequena e discreta, logo abaixo da legenda em português. Na pauta, cada trecho leva o campo `en` com a tradução daquele bloco (da nossa narração ou da fala original); a trava é `gates.legenda_en` e vale para pauta datada ou regravada a partir de `legenda_en_desde` no `config.yaml`. A legenda em português continua sendo a principal; narração, título, capa e descrição seguem em português.

## Imagem real em todo vídeo

Todo vídeo, de qualquer formato, mostra **imagem real do começo ao fim** (ordem do Matheus em 26/12/2026): cena do episódio ou da live, ou foto real do assunto. Tela só com arte criada (fundo liso, cartela, desenho) não segura o público e não entra sozinha: título, legenda e cor da marca vão **por cima** da imagem real.

- **Em teste desde 29/12/2026:** na nossa narração, a imagem precisa mostrar o que a frase diz (correção do Matheus). Sem imagem real daquilo, o `NUNCA_ESTATICO.md`, do Muse, pede desenho demonstrativo, e a prova usa cena desenhada em tela cheia (`cenas`). Isso muda a ordem de 26/12 acima, então só vira regra se o Matheus aprovar. O vídeo continua abrindo na fala real, com ao menos 35% de original.
- **3D liberado (ordem do Matheus em 30/12/2026, "Libero o 3D"):** cena 3D nossa em tela cheia pode entrar na abertura e nas explicações; no resto do vídeo, imagem
  real, em pelo menos metade do tempo. Vale para o 3D de `src/tresd3d.py`, que muda a ordem de 26/12 só nesses pontos. O desenho chapado em tela cheia (`cenas`)
  segue esperando o ok dele. Travas: `molde_novo.tresd_liberado` e `tresd_max`.
- Na pauta, cada narração leva `imagens`: fotos (`foto`, `url`, `autor`, `licenca`) ou cenas do original (`em`). A imagem troca em até 4,5 s e nunca fica parada.
- Foto só com licença que libere uso comercial e edição (domínio público, CC0 ou CC BY), com crédito na tela e na descrição. Imagem feita por IA não conta como real.
- Em podcast, a nossa voz não corre sobre quem está falando: use foto do assunto, plano aberto ou quem está ouvindo.

## Banco de 30 dias e cadência padrão

Cadência padrão deste projeto: **até 6 postagens/dia (180 vídeos)**. O banco de pautas dos próximos 30 dias está em `BANCO_30_DIAS.md`, com regras de fura-fila por tema quente e de tema compartilhado com o outro projeto (mesmo assunto, peça diferente, nunca o mesmo material). Siga o banco, marque itens feitos e registre métricas conforme o arquivo.

Regras da auditoria de 28/12/2026:

- **Métrica antes de lote novo:** ler as métricas no TikTok Studio, salvar em `registro/metricas_AAAA-MM-DD.csv`, rodar `python main.py registro` e ler o `METRICAS.md` antes de produzir ou publicar lote.
- **6 por dia é teto**, e cada vídeo passa nas duas verificações do TikTok. Sem a verificação de conteúdo, o vídeo espera o dia seguinte; publicar sem ela só com ordem expressa do Matheus, anotada em `registro/verificacoes.csv`.
- **Tema:** sem nicho desde 29/12/2026 (`TEMAS_AMPLOS.md`). Caíram a regra de tema principal e o congelamento de GTA VI. GTA VI continua sem receita (`monetizacao: nenhuma`). Curiosidade só entra verificável, com fonte.
- **Peça distinta por conta:** nenhum roteiro, título ou capa se repete entre `@cortesecreto.br` e `@eduu343` (`gates.outra_conta`).
- **Um registro por vídeo:** `registro/videos.csv` (conta, duração, formato, voz, pedido final, verificação, métricas e link). Direitos por âncora: `DIREITOS.md`.

## Realidade visual: mostrar o real (obrigatório)

Leia e siga o `REALIDADE_VISUAL.md` antes de produzir: o momento real da live,
do podcast e do jogo na tela nos primeiros 2 segundos, com nossa condução
sobre a evidência. Nunca ilustração genérica, foto parada com manchete,
simulação ou corte cru. Em conflito, o `MONETIZACAO.md` prevalece.

## Fila prioritária GTA VI (concluída em 28/12/2026)

A fila de 60 vídeos de GTA VI do `GTA_VI_10_CONTEUDOS.md` terminou: 60 de 60 publicados. Ela não vem mais na frente de nada; a pauta volta ao `BANCO_30_DIAS.md` e aos radares do `MESTRE.md`.

## GTA VI é só alcance, fora da monetização (decisão do Matheus, 2026-12-27)

Mesma regra já registrada no YouTube: conteúdo de GTA VI neste projeto é pauta
de **alcance**, não de receita. A Rockstar/Take-Two só tolera uso não comercial
do material, então vídeo de GTA VI **não entra no Creator Rewards** nem é
contado como peça monetizável do banco. A fila de 60 vídeos de GTA VI (concluída em 28/12/2026) valeu
como alcance e crescimento de conta; a monetização é carregada pelo
resto do banco (podcast, streamers e jogos com liberação comercial).
Marcar cada vídeo de GTA VI como `sem_receita` no registro e nunca misturar
material de GTA em peça que se pretende monetizar.

## Thumbnail e foto do vídeo (obrigatório)

Leia e siga o `THUMBNAIL.md`: a capa mostra o assunto real do vídeo,
reconhecível em 1 segundo em miniatura — GTA VI com imagem de GTA VI, IA com a
tela real, streamer com o rosto real. Foto genérica ou sem relação com o tema
está proibida; nenhum vídeo publica sem passar no teste de miniatura.

## Voz de narração (obrigatório)

**Uma voz só: Piper `pt_BR-faber-medium`**, decidida pelo Matheus em 2026-12-28
para os dois projetos. Toda narração nova usa esta voz; troca só com decisão
nova dele registrada no `MESTRE.md`.

- Está em `config.yaml` (`voz.motor: piper`). O modelo fica em `vozes/`, fora
  do Git: `python -m piper_tts.download_voices pt_BR-faber-medium --data-dir vozes`.
- Licença registrada em `VOZES_IA.md` e em `vozes/MODEL_CARD_faber.txt`: dados
  da voz em CC0. A ficha de cada vídeo grava motor, voz e licença.
- O `VOZES_IA.md` guarda a análise das outras vozes (Kokoro, Azure) só como
  histórico: nenhuma delas é usada. edge-tts nunca entra em vídeo.
- Os vídeos publicados até 28/12/2026 saíram com a voz anterior (Supertonic
  F2); ela fica no código só para remontar pauta antiga.
- O pipeline ouve cada narração de volta e reprova a frase engolida ou trocada
  (`gates.pronuncia`).

## Internacionalização (obrigatório)

Leia e siga o `INTERNACIONAL.md`: legenda revisada e áudio em inglês (depois
espanhol) nos temas que viajam, com título/descrição/thumbnail traduzidos,
voz com licença comercial e medição por idioma. Sem promessa de multiplicador:
o dado do YouTube é +25% do tempo de exibição fora do idioma principal, em média.

## CTA de inscrição/seguidor (obrigatório)

Na pauta, o pedido é `pergunta` (comentar) ou `cta` (seguir ou compartilhar),
dito como última frase da narração e mostrado na tela; a trava é `gates.cta`
e a ficha grava o tipo e o segundo em que ele é falado.

Leia e siga o `CTA_INSCRICAO.md`: um pedido só por vídeo, com motivo concreto
ligado ao próximo conteúdo, depois de entregar valor, falado e na tela; nunca
no começo, nunca genérico. Medir inscritos/100 views e retenção no ponto do CTA.

## Correções da auditoria de 2026-12-28 (obrigatório)

Leia e execute o `AUDITORIA_CORRECOES.md` item a item, verificando cada
correção com prova registrada no `MESTRE.md`. Métricas antes de lote novo,
cadência aprovada, voz única, peça distinta por conta. O item de tema principal foi substituído pelo `TEMAS_AMPLOS.md` em 29/12/2026.

## Temas amplos, sem regra de nicho (decisão do Matheus, 2026-12-29)

Leia e siga o `TEMAS_AMPLOS.md`: as regras de nicho caíram nos dois projetos;
vale tudo que tenha público grande (figuras públicas com fato, futebol,
streamers/podcast, jogos, IA, negócios, famosos, Brasil, ciência, debate com
dados), com peça própria em cada projeto. Continuam valendo lei de
monetização, direitos, fact-check e proibição de boato/difamação. Onde este
arquivo ou outro manual limitar tema por nicho, esta decisão prevalece.

## Plano de melhoria sem perder monetização (obrigatório)

Leia e siga o `MELHORIA_SISTEMA.md`: métricas antes de lote novo, identidade
pelo formato, trava de monetização por peça, cadência aprovada, tema amplo com
filtro, internacionalização onde viaja, uma frente de cada vez.

## O que diferencia quem bate milhões (obrigatório)

Leia e siga o `MILHOES.md`: demanda provada, embalagem antes do roteiro,
gancho que confirma a promessa, formatos fixos reconhecíveis, satisfação,
reembalagem do catálogo e leitura de outlier.

## Estudo aprofundado de melhorias (plano mestre, obrigatório)

Leia e siga o `ESTUDO_MELHORIAS.md`: pauta/embalagem, roteiro, imagem/
animação, áudio, edição, publicação/leitura e trava de monetização, na ordem
de implantação dele.

## Nunca estático (obrigatório)

Leia e siga o `NUNCA_ESTATICO.md`: nenhuma cena parada, movimento com função
em todo o vídeo, desenho demonstrativo e 3D quando não há imagem real.

## Faltas e correções (obrigatório)

Leia e siga o `FALTAS_E_CORRECOES.md`: as 12 faltas comparadas aos vídeos de
IA mais estourados, cada uma com a correção, provadas item a item.

## Molde novo (a partir de 30/12/2026)

Reúne `VISUAL.md`, `MILHOES.md`, `ESTUDO_MELHORIAS.md`, `NUNCA_ESTATICO.md` e `FALTAS_E_CORRECOES.md` no pipeline: bloco
`molde_novo` do `config.yaml`, modelo em `templates/pauta.yaml` (vídeo de dado ou documento: `templates/pauta_dados.md`) e animações em `BIBLIOTECA_VISUAL.md`. Vale para pauta com data a
partir de 30/12/2026 ou com `molde_novo: true`. O que entrou e o que falta está em `AUDITORIA_ESPECTADOR.md`, partes 5 a 7.

## Cena por frase (obrigatório)

Leia e siga o `AUDITORIA_CRIACAO.md` (a tela cheia em desenho chapado espera o ok do Matheus; o 3D foi liberado em 30/12/2026): a ordem de criação, a cena que nasce de cada frase, o personagem fixo e a conferência
frase por frase antes de mostrar o vídeo ao Matheus. Trava: `gates.cena_por_frase`.

## Tudo no meio da tela (obrigatório)

Ordem do Matheus em 29/12/2026: trabalhar **sempre centralizado ao meio**, com frase, escrita e imagem. Vale para todo formato.

- Texto, legenda, crédito, marca e capa em x = 540, o meio da tela; `zona` com margens iguais. Trava: `gates.centralizado`.
- Imagem real com o rosto de quem fala no meio; com duas pessoas, o meio entre elas. Conferir com a linha do meio antes de mostrar.
- Cena desenhada com personagem e objeto principal no meio.
- A legenda em inglês traduz só o que está sendo dito naquele momento, uma frase para cada frase, com sentido em inglês. Trava: `gates.ingles_junto`.
- Texto que não se lê, embaralhado ou de enfeite não entra em vídeo.
- **O vídeo não fala de inglês** (ordem do Matheus em 29/12/2026, repetida em 30/12/2026): nem a nossa narração, nem a tela, nem a fala original comentam inglês, idioma ou tradução. A legenda pequena em inglês continua. Trava: `gates.assunto_ingles`.

## Padrão base dos vídeos (rígido)

Ordem do Matheus em 30/12/2026, sobre o furo da tampa, o livro Voynich e a ilha proibida: "Os 3 videos ficaram perfeitos, utilize como base
rigida para seguir esse padrão, intro que da curiosidade ganha o usuario". Todo vídeo novo parte deles. Modelos: `pautas/dados/2026-12-31-furo-da-tampa.yaml`,
`2026-12-31-livro-que-ninguem-le.yaml` e `2026-12-31-ilha-proibida.yaml`, montados por `src/dados.py`.

- **Abertura:** primeira frase de até 10 palavras que abre uma dúvida, já com movimento; voz até 0,5 s, primeira frase até 3,1 s, primeira troca de imagem
  até 3,1 s e a virada até 6,5 s. Título na tela com a mesma dúvida. Sem saudação, contexto ou marca antes.
- **Tema:** segredo, mistério, perigo ou proibição de verdade, com fonte lida. O que é lenda ou não foi provado é dito como tal.
- **Imagem:** a foto real do que a frase diz, trocando sempre, com círculo ou selo no ponto que importa. 3D nosso só na abertura e na explicação.
- **Texto:** frase de até 18 palavras, legenda em português com a palavra dita em destaque, legenda pequena em inglês, fonte e crédito na tela, tudo no meio.
- **Tamanho e fim:** 61 a 65 s e uma pergunta só, na última frase e na tela.
- Vídeo de finanças com o produto mantém a tela dividida (abaixo) e segue esta abertura. Corte de criador continua abrindo na fala real, com a mesma curiosidade.

## Sem agendamento: "pendente de postagem" (obrigatório)

Ordem do Matheus em 30/12/2026: "O que ainda não foram postados deixe como pendente postagem, não agendamento, isso vira regra, por enquanto
não vamos trabalhar com agendamento".

- Vídeo pronto e não publicado tem o status **pendente de postagem**. Nada é agendado no TikTok nem em tarefa automática, e nenhum texto promete dia de publicação.
- Ele fica salvo como rascunho no TikTok Studio, com descrição, rótulo de IA e as duas verificações, e só sai quando o Matheus mandar.
- A fila única está em `registro/pendentes_postagem.md`. O rascunho expira em 60 dias; avisar antes disso.

## Produto próprio na metade da tela: só em vídeo de finanças (obrigatório)

Ordem do Matheus em 30/12/2026: a metade da tela com o produto financeiro dele (planilha Organização Financeira 2027) aparece
**somente** em vídeo cujo assunto seja dinheiro: Pix, empresa, bolsa, banco, preço, dívida, contas do dia a dia, tudo de finanças.

- Jogo, streamer, podcast, futebol, famosos e qualquer tema sem ligação com finanças ficam sem o produto. Na dúvida, não entra.
- **Produto só no visual, sem fala** (correção dele em 30/12/2026): a narração e a legenda falam somente do assunto do vídeo do canal.
  Nome, uso, preço, link e como comprar aparecem escritos na metade do produto, como uma propaganda muda.
- Tela dividida desde o primeiro quadro, sem capa nem abertura antes: metade vídeo, metade produto, as duas em movimento.
- A metade do produto mostra o tempo todo que o link está no comentário fixado e no perfil. Sem a linha
  "publicidade • números de exemplo" (ele mandou tirar em 30/12/2026): o aviso de publicidade é o do próprio TikTok, sempre ligado.
- **Modelo, aprovado pelo Matheus em 30/12/2026 ("Aprovo o formato"):** o Short de teste da sessão YouTube (`short_teste_v3`, ordem dele em 30/12/2026: "Quero igual o que a sessão youtube fez").
  Vídeo em cima; faixa preta com a legenda; faixa roxa fixa com o nome do produto e onde está o link, **sem o preço**; título da etapa;
  planilha em movimento; no fim, o toque na conta, o link do perfil e o comentário fixado. Tudo com a marca `@cortesecreto.br`.
- **Sempre este formato** (ordem dele em 30/12/2026: "Inclua esse formato sempre como regra"): todo vídeo de finanças com o produto sai
  assim, sem variar. Mudança só com ordem nova dele. Medidas na tela de 1080x1920, de cima para baixo:
  - 0 a 900: vídeo do assunto, com cenas e gráficos próprios daquele tema.
  - 900 a 1020: faixa preta com fio dourado, legenda em português com a palavra dita em dourado e a legenda pequena em inglês.
  - 1020 a 1165: faixa roxa fixa, "Organização Financeira 2027" e "link no comentário e no perfil".
  - 1165 a 1270: título da etapa em preto no branco. De 1270 até o fim: a planilha em movimento.
  - Etapas: Para onde vai o seu dinheiro, Anote cada gasto, Todos os gastos do mês, Veja quanto sobrou, Compare com o planejado,
    Planilha, guia, checklist e vídeo, 1. Toque no nome da conta, 2. Abra o link do perfil, Ou copie do comentário fixado.
  - Referência: versão 6 do teste, em `saida/prova/kit/` (fora do Git), com a montagem em `saida/prova/kit/fonte/monta5.py`.
- **Comentário automático e fixado** (ordem dele em 30/12/2026): em todo vídeo com a propaganda do produto financeiro, logo depois de
  publicar eu mesmo escrevo o comentário e fixo, sem perguntar de novo. Texto (aprovado em 30/12/2026): `A planilha deste vídeo está no link do meu perfil`.
  Sem o comentário fixado, a publicação não está terminada. Pelo computador só aparece "Excluir" (conferido em 30/12/2026): escrevo o
  comentário e peço ao Matheus para fixar no aplicativo do celular.
  **Nunca pôr o endereço no comentário:** o TikTok esconde (conferido em 30/12/2026: sumiu dos três vídeos e, reescrito num deles, sumiu de novo).
  Depois de comentar, ver o aviso "Comentário publicado", recarregar a página e conferir se ele ficou.
- **Link clicável no perfil:** o TikTok só libera com mil seguidores ou Conta Corporativa verificada, pelo aplicativo. Conta corporativa não
  entra nas Recompensas (Central de Ajuda, lida em 30/12/2026). Trocar o tipo de conta é decisão do Matheus.
- **Descrição com o link no perfil** (ordem dele em 30/12/2026): toda descrição de vídeo com o produto leva a linha
  `Planilha Organização Financeira 2027: link no perfil.`, depois do texto do assunto e antes dos créditos.
- A ordem vale para o comentário e a descrição. Publicar o vídeo continua dependendo do ok dele e das duas verificações do TikTok.
- Vídeo com o produto fica fora das Recompensas (`MONETIZACAO.md`) e sai com o aviso de conteúdo comercial do TikTok ligado.
- O corte de criador não divide tela com o produto: só material nosso ou de licença que aceite anúncio.
- Ainda não há trava no pipeline: o formato é montado à parte e a conferência do tema é feita antes de montar.

## Correção de pauta (obrigatório)

Leia e siga o `PAUTA_DESEJO.md`: mistério, curiosidade e novidade de verdade;
teste do dedo de dois segundos; tema pequeno e pergunta boba proibidos.

## Estudo top 50 (obrigatório na pauta)

Leia e siga o `ESTUDO_TOP50.md`: padrões dos 50 vídeos estourados; título sem
mistério, segredo, número absurdo, perigo, dilema ou "e se" não é pauta.

## Intro e 3D (gate obrigatório)

Leia e siga o `INTRO_3D.md`: frame 1 em movimento, primeira palavra até 0,5s
no curto, promessa até 15s no longo; peça que falha no checklist não publica.

Números da conta, trava e motor 3D próprio (`src/tresd3d.py`): `AUDITORIA_INTRO.md`. Vale para pauta com data a partir de 31/12/2026. Fila de temas em
vigor: `FILA_CURIOSIDADE.md`. Ler a retenção aos 3 s no TikTok Studio e anotar em `registro/retencao_3s.csv` junto com as métricas.

## Auditoria do zero a 100 (01/01/2027)

Leia a `AUDITORIA_ZERO_A_CEM.md` antes de montar ou publicar vídeo de curiosidade: erros no ar, motivo de os três rascunhos estarem parados e ordem de conserto.

## Nicho de curiosidades (obrigatório)

Leia e siga o `CURIOSIDADES.md`: curiosidade é o formato/filtro principal;
tema que não vira mistério/segredo/número absurdo fica fora.
