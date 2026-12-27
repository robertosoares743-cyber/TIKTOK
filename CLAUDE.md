# CLAUDE.md — Projeto TikTok (cortes e temas virais)

Sistema de conteúdo vertical curto para TikTok em pt-BR, alimentado pelo **Mestre** (agente pessoal do Matheus) com temas de **podcast, jogos e cortes estourados de streamers** (ex.: Coringa). Este repositório é separado do projeto YouTube e o conteúdo dos dois **não se mistura** (ver separação abaixo).

## Ponte com o Mestre — LEIA EM TODA SESSÃO

O Mestre registra neste repositório, no arquivo **`MESTRE.md`** na raiz, os temas, cortes e formatos em alta que ele pesquisa, com data, origem, prioridade, status e critérios de aceite.

Protocolo obrigatório no início de **toda** sessão do Claude Code neste projeto:

1. Rode `git pull` (ou avise o Matheus se houver conflito/alterações locais que impeçam) para enxergar a versão mais recente do `MESTRE.md`.
2. Leia o `MESTRE.md` inteiro e identifique os itens com status `novo`, `pendente` ou `executar`.
3. Antes de qualquer outra tarefa, mostre ao Matheus um resumo curto do que há de novo/pendente, em ordem de prioridade.
4. Itens marcados `executar` são ordem do Matheus: implemente seguindo os critérios de aceite. Itens `pendente` aguardam aprovação dele.
5. Ao concluir, atualize o status no `MESTRE.md` para `feito`, com data, o que foi feito e o commit/PR. Se travar, marque `bloqueado` dizendo exatamente o que falta.
6. Nunca apague entradas do `MESTRE.md`. O Mestre lê os status para saber o que já foi feito sem o Matheus repetir.

## Separação dos projetos (não confundir)

| | Este projeto (TIKTOK) | Projeto YOUTUBE (Império em Jogo) |
|---|---|---|
| Plataforma | TikTok, vertical curto | YouTube, vídeo longo + Shorts |
| Tema | Podcast, jogos, cortes de streamers, cultura de live | Tecnologia, IA, jogos e negócios |
| Formato | Corte editado, reação, compilação comentada, tema do momento | Documentário/análise com roteiro e visual próprios |
| Fonte de pauta | Radar de cortes/podcasts/streamers do Mestre neste repo | Radar Instagram do Mestre no repo YOUTUBE |

Regra: pauta de corte de streamer/podcast **não** entra no canal do YouTube, e pauta de documentário de IA/negócios **não** entra aqui. Se uma ideia parecer servir aos dois, ela fica no projeto onde nasceu; o outro só recebe se o Mestre registrar lá separadamente.

## Trava de direitos e monetização (não negociável)

Corte de streamer e de podcast é conteúdo de terceiros. Sem cuidado, isso derruba monetização e gera strike/remoção no TikTok. Regras:

- **Nunca repostar corte cru** de outro perfil de cortes. A matéria-prima é a live/episódio original, e o vídeo precisa ter edição e valor próprios: seleção, contexto, legenda, comentário/reação, ritmo. Corte idêntico ao de outra conta é conteúdo reutilizado.
- **Crédito sempre:** streamer/podcast e plataforma de origem na tela e na legenda.
- **Respeitar a política de cada criador/podcast** sobre cortes. Se um criador proíbe ou pede remoção, para de usar e registra aqui. Na dúvida, não publica.
- **Sem música licenciada** fora da biblioteca do TikTok; sem trecho de TV/filme/jogo como base do vídeo.
- **Sem exposição de dados pessoais** (telefone vazado, endereço), sem humilhação/assédio a pessoa comum, sem conteúdo que o TikTok restringe por idade se a conta busca monetização.
- **Boato de fofoca não é fato:** tema de podcast/streamer entra como entretenimento e opinião, nunca como notícia confirmada sem fonte.
- Segredos só em `.env`/Secrets, nunca no Git. Custos e cotas de API respeitados e registrados.

## Auditoria de vídeos estourados (referência de forma)

Antes de criar formatos/templates, leia o `AUDITORIA_VIDEOS.md`: auditoria de vídeos reais em alta do tema (formato, edição, imagem, texto, áudio), o que copiar da forma, o que está fora da lei de monetização e os templates traduzidos para o projeto. Copiar forma, nunca material de terceiros.
## Monetização e edição: leitura obrigatória (prevalece sobre tudo)

Antes de produzir qualquer vídeo, leia e siga o `MONETIZACAO.md` (lei de
monetização: nada de corte cru ou edição leve; 61-120s com condução e
comentário nossos, trecho de terceiro só como evidência, gate aprovado) e o
`EDICAO.md` (manual de edição: formatação, zonas seguras, layouts, legenda,
matriz de áudio, montagem, pipeline e checklist), corrigido pela prevalência
do `MONETIZACAO.md`. Instrução anterior em conflito com isso está revogada.

## Banco de 30 dias e cadência padrão

Cadência padrão deste projeto: **6 postagens/dia (180 vídeos)**. O banco de pautas dos próximos 30 dias está em `BANCO_30_DIAS.md`, com regras de fura-fila por tema quente e de tema compartilhado com o outro projeto (mesmo assunto, peça diferente, nunca o mesmo material). Siga o banco, marque itens feitos e registre métricas conforme o arquivo.

## Realidade visual: mostrar o real (obrigatório)

Leia e siga o `REALIDADE_VISUAL.md` antes de produzir: o momento real da live,
do podcast e do jogo na tela nos primeiros 2 segundos, com nossa condução
sobre a evidência. Nunca ilustração genérica, foto parada com manchete,
simulação ou corte cru. Em conflito, o `MONETIZACAO.md` prevalece.

## Fila prioritária GTA VI

Antes do banco de 30 dias, execute a fila de 10 conteúdos só de GTA VI em `GTA_VI_10_CONTEUDOS.md` (60 vídeos de GTA VI (6/dia por 10 dias, 61-120s com condução própria)), dentro do `MONETIZACAO.md` e do `REALIDADE_VISUAL.md`.
