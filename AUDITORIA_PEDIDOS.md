# Auditoria de pedidos e erros (base de todo pedido)

Feita em 26/12/2026 a pedido do Matheus, sobre toda a sessão do dia 1 do
`@cortesecreto.br`. Vale como **base de todo pedido**: é lida no início de toda
sessão, junto com o `MESTRE.md`, e consultada antes de qualquer entrega.

Como usar:

1. Pedido novo é conferido contra as **ordens vigentes** (parte 1). Se bater de
   frente com uma delas, vale a mais nova, e a mudança é registrada aqui.
2. Antes de entregar, passar pela **lista de erros** (parte 2) e pelo
   **roteiro fixo** (parte 3).
3. Correção nova do Matheus ou erro novo meu entra aqui no mesmo dia. Nada é
   apagado: o que deixar de valer fica marcado como revogado, com data.

## 1. Ordens vigentes do Matheus

| Tema | Ordem, nas palavras dele | Na prática | Onde está travado |
|---|---|---|---|
| Quem manda na pauta | "As entradas são do Muse, ele que vai te passar os temas e forma de video"; "siga a risca"; "Muse esta constantemente atualizando regras no github, fique de olho" | `git fetch` antes de cada etapa, não só no começo. O que o Muse publicar entra e corrige o que já existe. | `CLAUDE.md` (ponte com o Mestre), memória |
| Base de forma | "Utilize como base a forma ensinada no repositório youtube, porem, respeitando as ideias do muse"; "Utilize a mesma [voz] que o repositório youtube usa" | Mesma voz e mesmo cuidado do projeto YouTube; o conteúdo dos dois nunca se mistura. | `CLAUDE.md`, `EDICAO.md` |
| Conta e navegador | "Voce deve abrir claude in chrome no perfil Matheus Senff"; depois: "O nome é cortesecreto.br e nao mais matheus senff" | Claude in Chrome no perfil logado em `@cortesecreto.br`. Conferir a conta na tela antes de agir. Aprovação registrada como `--por "cortesecreto.br"`. | memória |
| Monetização | "vamos fazer tudo dentro da lei de monetização, corrija caso algo nao esteja nessa regra"; "precisa entrar na regra pra um dia conseguir monetizar" | 61 a 120 s, condução nossa em pelo menos 40%, trecho de terceiro curto e como prova, rótulo de IA ligado, as duas verificações do TikTok antes de publicar. | `MONETIZACAO.md`, `src/gates.py` |
| Podcast | "PODCAST NAO DEVE TER VOZ DA IA EM CIMA"; "Inclua voz da IA antes do video, uma intro rapida" | A voz sintética só entra entre os trechos e sobre imagem em que ninguém está falando: quem ouve, plano aberto ou foto do assunto. Toda narração de podcast leva cartela. | `gates` (condução "tela"), testes |
| Idioma | "tudo sempre em portugues, publico é PT BR" | Narração, legenda, capa, descrição e hashtags em português do Brasil. Só nome próprio fica em outra língua. | `CLAUDE.md`, `gates` |
| Imagem | "Todo e qualquer tipo de conteudo [...] deve ter imagem real" | Imagem real do começo ao fim, trocando em até 4,5 s. Arte criada só por cima da imagem real. | `CLAUDE.md`, `gates.imagem_real` |
| Roteiro | "conteudo de cada um deve ser estourado, algo com roteiro" | Momento real nos 2 primeiros segundos; contexto rápido, trecho, nossa leitura, consequência, pergunta ligada à cena. | `REALIDADE_VISUAL.md` |
| **PAUSA (em vigor)** | "Pause o envio automatico ate segunda ordem" (27/12/2026) | Nenhum vídeo é enviado, publicado nem salvo como rascunho, em nenhuma conta, até ele mandar voltar. Suspende a linha "Postagem" abaixo. Item `executar` do `MESTRE.md` e cadência diária não derrubam a pausa. Conferir se uma conta nova abre não é ordem para postar nela. **Exceção de 28/12/2026:** "10 videos e poste automatico" libera dez vídeos novos na `@eduu343`, publicados sem aprovação um a um; os dez saíram e a exceção acabou. **Reforço de 28/12/2026:** "Cancele as automações dessa sessão, volta somente quando eu pedir". Nada roda nem é retomado por minha conta: só volto a criar lote ou postar com pedido novo dele. **Terceira exceção, 28/12/2026:** "crie 10 videos e poste" liberou dez vídeos na `@cortesecreto.br`; saíram e a exceção acabou. **Quarta exceção, 28/12/2026:** "crie os 4 videos que faltam e poste" liberou as quatro últimas vagas de GTA VI na mesma conta; saíram, a fila fechou em 60 de 60 e a pausa voltou. **Quinta exceção, 28/12/2026:** "crie o vídeo do Coringa ou Paulinho e poste" e "deixe 20 videos da fila pronto" com "Quando pronto pode postar" liberam esse debate e vinte vídeos do banco na `@cortesecreto.br`; 15 no ar e 6 em rascunho pelo limite diário de verificações. Só estes 21. O cancelamento das automações vale para a sessão da `@eduu343` ("Cancelei na outra sessão pois é vinculada a outra conta, aqui continue"). | esta auditoria, `MESTRE.md`, memória |
| Uma conta por sessão | "Essa sessão posta somente para matheus senff, no caso, cortes secretos, por isso é outra sessão" (28/12/2026) | A sessão da `@cortesecreto.br` só posta nela; a `@eduu343` tem sessão própria. Se o @ da tela for outro, não troco de conta: paro e aviso. | esta auditoria, `MESTRE.md`, memória |
| Fonte do repositório | "Não estou atualizando mais local, somente github" (28/12/2026) | O que vale é o GitHub: `git fetch` dos dois repositórios antes de começar e antes de enviar. | esta auditoria, memória |
| Capa | Ordem que o Muse registrou em 28/12/2026: capa com o assunto real, nunca foto genérica | Vídeo de GTA VI tem capa e primeiro quadro do próprio GTA VI; streamer, o rosto dele. Texto de até 4 palavras, grande, visto em miniatura antes de publicar. | `THUMBNAIL.md`, `gates.capa_real` |
| Conta `@eduu343` | "Agora vamos trabalhar com a conta do edu"; "Mesma coisa do cortesecreto" (27/12/2026) | Mesmos temas, regras, travas e ritmo da `@cortesecreto.br`, com vídeos novos: nenhum vídeo sai nas duas contas. A pauta leva `conta: "@eduu343"`, que define a marca e as cores gravadas no vídeo. A frase não diz se a pausa acabou: monto e aprovo, e só publico depois que ele liberar. Primeiro lote liberado em 27/12: "Pode publicar os seis quando ficarem prontos". Segundo lote em 28/12: "10 videos e poste automatico". Ele não citou a conta; segui na `@eduu343`, a que está em trabalho. | `config.yaml`, `src/pipeline.py` |
| Marca "Pausa na Fase" | "crie nome, banner e foto de perfil que condiz com o canal, atualize"; "Pixel aceso youtube e pausa na fase tiktok" (27/12/2026) | Nome, símbolo e cores da conta `@eduu343`, em `marca/pausanafase/`. Foto já está no TikTok. O nome (até 02/01/2027) e o @ estão travados pelo próprio TikTok: trocar assim que liberar e atualizar `config.yaml`. | `config.yaml`, `marca/pausanafase/` |
| Postagem | "Faça postagem sozinho"; "Pode postar tudo conforme fique pronto"; "Siga a regra do github e poste a quantidade diária"; "Mantenha no ar" | Passou nas travas e eu vi o vídeo: publico sem perguntar. Não despublico nada sem ordem. | memória, `BANCO_30_DIAS.md` |
| Descrição | "A descrição voce incluiu no canal e não no video, corrija"; "Tire da bio e inclua uma descrição generica porem clean" | Texto do vídeo vai no campo Descrição do envio. A bio do perfil é genérica e só muda a pedido. | esta auditoria |
| Repositórios | "Toda e qualquer alteração deve ser atualizada em ambos os repositórios"; "repasse as atualizações do muse [...] para o outro repositório" | Cada commit vai para `origin` e `roberto`. No início da sessão, `git push roberto origin/main:main`. Nunca `--force`. | `CLAUDE.md` |
| Juntar ao principal | "Não precisa de PR, só merge"; "Faça merge automatico" | Quando ele mandar juntar, junto o ramo direto no `main` pelo `git` local, sem PR e sem formulário, e envio o `main` aos dois repositórios. Antes: `git fetch`, juntar o `main` novo no ramo e rodar os testes. | `CLAUDE.md` |
| GTA VI | "utilize a mesma ideia da sessão youtube que pegou cenas reais disponibilizadas pela propria rockstar" | Só material oficial baixável, no máximo metade do vídeo, sem som do jogo, e o vídeo nunca monetiza. | `CLAUDE.md`, `gates.oficial` |
| Criadores | "Quero outro criador"; "Ta liberado, pode criar dois do coringa, 2 do casimiro, 1 do podpah e um do flow"; "É decisão minha" | Coringa, Casimiro, Podpah e Flow entram por decisão dele, sem autorização escrita deles. Qualquer outro nome sem política pública: perguntar antes. | `criadores.yaml` (`decisao_do_dono`) |
| Downloads | "Pode baixar" (quatro vezes, uma para cada lote) | Cada lote novo de download pede o ok dele, com nome, origem e tamanho. O ok de um lote não vale para o seguinte. | esta auditoria |
| Downloads liberados | "tudo o que for liberado sem perder monetização voce pode baixar automatico" (27/12/2026) | Material de licença livre (domínio público, CC0, CC BY) e de criador com autorização pública de cortes desce sem perguntar, e eu aviso depois com nome, origem, tamanho e licença. A linha de cima segue valendo para o resto: Rockstar, criador em `decisao_do_dono` ou não verificado, campeonato e licença duvidosa. | `CLAUDE.md` |
| Voz única | Ordem que o Muse registrou em 28/12/2026: voz padrão Piper `pt_BR-faber-medium` nos dois projetos. Substitui "a mesma voz do repositório youtube" (Supertonic F2) | Toda narração nova sai na Piper faber; licença CC0 registrada; a ficha grava motor, voz e licença. | `config.yaml`, `src/voz.py`, `VOZES_IA.md` |
| Pedido final | Ordem do Muse em 28/12/2026 (`CTA_INSCRICAO.md`): um pedido só por vídeo, com motivo, depois da entrega | `pergunta` (comentar) ou `cta` (seguir/compartilhar), falado como última frase e na tela. Nunca na abertura, nunca "se inscreve", nunca "mais conteúdo". | `gates.cta` |
| Inglês | Ordem do Muse em 28/12/2026 (`INTERNACIONAL.md`) | Peça separada com `idioma: en`, só em tema que viaja, voz licenciada, textos traduzidos e `.srt`. Português continua o padrão. Conta que publica: decisão do Matheus. | `gates.idioma` |
| Correções da auditoria | "faça toda a auditoria aqui dentro com o que o muse passou, correções e inclusões sozinho, merge automatico" (28/12/2026) | Métrica antes de lote; teto de 6 por dia com as duas verificações; tema principal (caiu em 29/12/2026, ver `TEMAS_AMPLOS.md`); peça distinta por conta; registro por vídeo; número só com fonte. | `AUDITORIA_CORRECOES.md`, `registro/`, `gates` |
| Esta auditoria | "Faça uma auditoria completa nos erros e pedidos que fiz, suba tudo no github e aqui de forma que voce utilize isso como base para todo pedido" | Este arquivo, citado no `CLAUDE.md` e na memória. | `CLAUDE.md`, memória |
| Legenda em inglês | "Inclua uma legenda pequena que nao incomode o brasileiro, quero em todos os videos, independente do tipo de video, quero que pegue publico de fora" (29/12/2026) | Todo vídeo em português leva uma segunda legenda em inglês, pequena, logo abaixo da legenda em português. Cada trecho da pauta tem o campo `en` com a tradução do bloco. | `gates.legenda_en`; `legenda_en_desde` e `texto.en_tamanho` no `config.yaml` |
| Falar de inglês no vídeo | "Verifique as frases avisando que em ingles não faz sentido, isso não deve acompanhar o video" (29/12/2026); "Voce ainda fala de ingles no video" (30/12/2026) | Narração, tela e fala original não comentam inglês, idioma nem tradução. Não mexe na legenda pequena em inglês, que é outra ordem. | `gates.assunto_ingles` |
| Produto financeiro na tela | "essa metade mostrando o produto financeiro deve aparecer somente em videos que tem haver com o conteudo, ex. pix, empresa, bolsa, etc, tudo que tenha a ver com finanças"; "tem que ter um inicio mostrando que é realmente um produto e tenho pra vender, porem, sem parecer demais um marketing"; "Inclua um comentário e fixe com o link do produto sempre no shorts, avise no video que o link esta no comentário e no perfil"; "o video deve comentar somente sobre o video do canal [...] retire o banner no inicio, desde o começo deve ficar dividido, toda a informação e instrução do produto e como adquirir deve aparecer somente visual sem fala, é como uma propaganda"; "retire o R$27"; "Quero igual o que a sessão youtube fez"; "retire isso" (a linha "publicidade • números de exemplo"); "Inclua na descrição o link no perfil e na regra que todo video que tenha a propaganda do financeiro voce escreve o comentário automatico"; "Aprovo o formato"; "Inclua esse formato sempre como regra"; "Verifique se é possível incluir um link direcionavel no click no vídeo" (não é, nesta conta) (30/12/2026, substitui a abertura falada e a capa) | Produto só em vídeo de finanças; metade vídeo, metade produto, em movimento, dividida desde o primeiro quadro, sem capa antes. A fala é só do assunto do vídeo; produto, preço e link aparecem só escritos. Descrição com "link no perfil". Em toda publicação, eu escrevo e fixo o comentário com o link, sem perguntar de novo. Fora das Recompensas e com o aviso comercial do TikTok. | `CLAUDE.md` (sem trava no código ainda) |

## 2. Erros da sessão e a regra que evita cada um

### Corrigidos pelo Matheus (os mais graves: ele precisou repetir ou corrigir)

| Erro | O que aconteceu | Regra |
|---|---|---|
| Perfil errado no Chrome | Abri o navegador fora do perfil dele; ele corrigiu duas vezes, a segunda com imagem. | Antes da primeira ação no navegador, conferir na tela que a conta é `@cortesecreto.br`. Se não for, parar e avisar. |
| Descrição no lugar errado | Pus o texto do vídeo na bio do canal. | Texto de vídeo só no campo Descrição do envio. Ler o campo de volta depois de digitar. Perfil da conta só muda com pedido explícito. |
| Voz de IA sobre quem fala | Montei podcast com a narração por cima do convidado. | Virou trava: em podcast a narração só corre sobre imagem sem fala. O vídeo errado não foi postado. |
| Nome antigo | Continuei usando "Matheus Senff" depois da troca. | Nome e conta valem a última ordem: `cortesecreto.br`. |
| PR que ele não queria | Ofereci e abri o formulário de PR; ele precisou dizer duas vezes que era só juntar. | Juntar ao `main` é merge direto. PR só se ele pedir com essa palavra depois de 27/12/2026. |
| Regra nova sem eu ver | Ele avisou mais de uma vez que o Muse tinha publicado. | `git fetch` antes de cada etapa e sempre que ele citar o GitHub. |

### Achados por mim na conferência (antes de publicar)

| Erro | O que aconteceu | Regra |
|---|---|---|
| Crédito errado | A ficha dizia `@CazeTV` e `@coringa`; os vídeos são de `@CasimiroMiguel` e `@LOUDCoringa`. | O crédito é o canal de onde o vídeo saiu. Conferir pela URL da fonte, não pelo nome do criador. |
| Fato errado no roteiro | Escrevi que era "o último carro"; ele tinha dito que iria "até trinta no máximo". | Cada afirmação da narração é conferida na transcrição do original antes de montar. O que foi deduzido fica marcado como dedução. |
| Arquivo enviado pela metade | Subi o vídeo antes de a compressão terminar (8,7 de 9,7 MB). O TikTok mostrou duração zero. | Só enviar depois que o comando terminou. Conferir duração e tamanho do arquivo final antes do envio. |
| Comando morto pelo limite de tempo | Um limite curto matou um download que estava descendo bem e uma compressão. | Tarefa longa roda em segundo plano, sem limite curto. Esperar o aviso de término da tarefa certa. |
| Aviso de outra tarefa | Tomei o fim de uma tarefa pelo fim de outra. | Conferir o identificador da tarefa e o arquivo de saída antes de seguir. |
| Abertura escura | A cartela escureceu o rosto no primeiro segundo. | Vídeo de live não leva cartela na primeira narração. |
| Enquadramento | Rosto cortado, plano sem ninguém, trecho quase preto, imagem borrada de transição. | Ver a tira de quadros do vídeo inteiro e a capa antes de aprovar. Medir a posição do rosto no quadro original, não no olho. |
| Capa fraca | Rosto virado ou cortado, texto vago, capa com 5 palavras. | Capa com rosto de frente, até 4 palavras, vista em tamanho pequeno. |
| Imagem parada | Uma imagem ficou 4,6 s e a trava reprovou. | Contar as imagens de cada narração: uma a cada 3 ou 4 s. |
| Legenda | Ajuste automático trocou palavras vizinhas; nomes e gírias vieram errados. | Legenda revisada palavra a palavra contra o som. Correção por tempo exato, nunca por aproximação. |
| Palavrão no original | Havia palavrão em quatro dos originais. | Cortar fora do trecho e ouvir o vídeo final por transcrição antes de aprovar. |
| Vídeo de terceiro dentro da live | O streamer assistia a uma gravação de outra pessoa. | Só a reação dele entra. Vídeo de terceiro e transmissão esportiva ficam fora. |
| Defeitos do editor | Número do item anterior na cartela seguinte; fonte acabando antes da narração; selo errando um quadro; faixas cinza; aviso na tela errada. | Todo defeito achado vira correção no editor com teste, não remendo no vídeo. |
| Fotos reprovadas | `kratos.jpg` e `gta4-06.jpg` não serviram. | Não usar as duas. Foto só com licença livre e crédito. |
| Estrutura repetida (27/12) | Duas listas de cinco blocos ficaram uma atrás da outra e a trava reprovou a segunda. | Montar e aprovar em ordem que alterne o formato ou o número de blocos. Conferir a pauta de novo depois de cada aprovação. |
| Crédito em outro alfabeto (27/12) | Duas fotos livres tinham o nome do autor em caracteres chineses, que a letra do vídeo pode não ter. | Antes de gerar a pauta, ler o nome do autor no registro. Se não estiver em alfabeto latino, trocar a foto. |
| Rosto errado para o nome (27/12) | Quase usei a foto do presidente da Take-Two num bloco que cita outra executiva. | Foto de pessoa só entra quando a narração fala dela. |
| Capa afirma mais que o roteiro (28/12) | A capa dizia "Faltou para jogar" e o próprio vídeo avisa que ninguém provou a causa. | A capa segue o que o roteiro prova. Se o fato é dúvida, a capa é pergunta. |
| Transcrição do conferente (27/12) | A transcrição ouviu "Testudo" no lugar de TechTudo e inventou palavras depois do fim. | A transcrição serve para achar erro de som. O texto certo é o do roteiro: comparar os dois antes de aprovar. |
| Rosto de anônimo junto de um nome (27/12) | Num vídeo já montado, a foto de jogadores anônimos entrava bem na hora em que a narração citava um streamer pelo nome, e outra aparecia quando o texto falava de uma criadora. Quem assiste acharia que eram eles. Peguei na tira de quadros, troquei as fotos e montei de novo. | Em bloco que cita alguém pelo nome ou pela função, só entra foto da própria pessoa ou imagem sem rosto. Na tira de quadros, ler a legenda de cada foto com rosto. Foto de pessoa comum também não fica na tela enquanto a legenda fala de golpe, crime ou erro. |
| Bloco com imagem de menos (27/12) | Um bloco da pauta tinha imagens de menos para o tempo da narração: uma foto ficaria 5,0 s na tela e a montagem foi reprovada no meio da fila. O `conferir` da pauta não mede isso, só a produção. | Antes de pôr na fila, contar as imagens de cada bloco contra a duração da narração (nenhuma passa de 4,5 s). Mexeu no texto de um bloco, refazer a conta. |
| Rosto de personagem junto do nome de outra pessoa (27/12) | No vídeo do álbum, a imagem da Lucia ficava na tela enquanto a narração dizia que a Anitta faz a voz de uma médica do jogo. Quem assiste entenderia que a Lucia é a personagem da Anitta. Peguei na tira de quadros, troquei por uma cena da cidade, montei e revisei de novo. | A regra do rosto vale também para personagem: rosto de personagem só entra quando a frase fala dele. Frase sobre outra pessoa ou outro papel leva cenário, objeto ou a foto da própria pessoa. |
| Três vídeos com a mesma estrutura no lote (27/12) | Três pautas do lote tinham a mesma assinatura (`noticia` com seis blocos). A trava compara com o último aprovado tanto no `produzir` quanto no `aprovar`, então dois deles seguidos seriam reprovados. | Antes de montar, listar a assinatura de cada pauta do lote e definir a ordem de aprovação que intercala as iguais. Só aprovar a primeira das repetidas depois que todas as repetidas estiverem montadas. |
| Foto deitada (30/12) | A foto de abertura do Neymar entrou de lado: o arquivo guardava a rotação numa marca que o editor não lê. Refeita antes de publicar. | Foto baixada é gravada já em pé, e a abertura é vista na tira de quadros. |
| Perfil de outra pessoa num quadro (30/12) | Um quadro da live do Casimiro mostrava a página de perfil de terceiro. Trocado antes de publicar. | Quadro de live só entra depois de visto em tamanho grande, sem tela de terceiro. |
| Selo e título sobre o rosto (30/12) | Em dois vídeos o texto cobria rostos na foto. Mudei o texto e a foto. | Texto grande nunca sobre rosto; conferir em cada foto do vídeo, não só na capa. |
| Abertura vazia (30/12) | O vídeo do juro abria num gráfico ainda sem barras. | O primeiro quadro já traz foto real e a frase do gancho. |

### Do ambiente (não são erro de conteúdo, mas custaram tempo)

| Situação | Regra |
|---|---|
| Computador a 100% por outra sessão (projeto YouTube) | Não mexer nos processos da outra sessão. Montagens em fila, navegador com poucas abas. |
| Página do TikTok travada, digitação interrompida no meio | Digitar a descrição em partes e ler o campo de volta. Página travada: fechar e abrir outra, nunca repetir clique às cegas. |
| Aba fora do grupo da sessão | Pedir a lista de abas de novo antes de agir. |
| YouTube pediu verificação de robô; Wikimedia e GitHub pediram para ir devagar | Nunca contornar com login, cookie ou resolução de verificação. Pausa longa e nova tentativa; se não der, avisar que ficou pendente. |
| API do GitHub respondeu 404 no repositório | Usar o `git` local, que tem o acesso. |
| Pedido de PR abre formulário para ele confirmar | PR só existe depois que ele confirma. Não dizer que foi criado antes disso. |
| Testes de vídeo não cabiam no tempo com o computador carregado | Rodar os testes lentos separados e em paralelo, em segundo plano. Nunca pular. |
| Caixa "Tem certeza que deseja sair?" logo depois de clicar em Publicar (27/12) | Clicar em Cancelar e conferir a lista de conteúdo. Nunca clicar em Publicar de novo sem ver a lista: o vídeo pode já ter subido. |
| Duas sessões mudaram o mesmo canal do YouTube ao mesmo tempo (27/12): esta pôs "Pausa na Fase" e a do YOUTUBE pôs "Pixel Aceso" por cima | O canal do YouTube é da sessão YOUTUBE; esta só mexe no TikTok. Antes de mudar conta compartilhada, ver o que a outra sessão está fazendo. Achou mudança que não é minha: parar, não sobrescrever. |
| TikTok recusa qualquer @ novo na `@eduu343`, até um nome aleatório (27/12) | É trava da conta, não do nome. O campo com erro trava o botão Salvar: recarregar a página e salvar só o resto. |
| Encadeei abrir a página de envio no mesmo lote de ações do clique em Publicar (27/12, vídeo 11): a caixa de saída apareceu e a navegação seguiu por cima dela. O vídeo tinha subido, uma vez só, mas podia ter se perdido | O clique em Publicar é sempre a última ação do lote. Só abro outra página depois de ver o vídeo novo na lista de conteúdo. |
| A verificação de conteúdo do TikTok falhou sozinha (27/12, vídeo 15): depois de uns 10 minutos apareceu "Algo deu errado. Tente de novo mais tarde". | Não publicar sem o resultado. Clicar em "Tentar novamente" e esperar as duas verificações darem "Nenhum problema encontrado". Se falhar de novo, salvar como rascunho e avisar o Matheus. |
| Opção "Remix" vem marcada em alguns envios (27/12) | Abrir "Exibir mais" em todo envio e desmarcar. O vídeo tem material de terceiros e não é nosso para liberar. "Reutilização de conteúdo" fica desmarcada. |
| Verificação de conteúdo do TikTok leva de segundos a mais de dez minutos (27/12) | Esperar o "Nenhum problema encontrado" das duas verificações antes de publicar. Usar a espera para revisar o vídeo seguinte. |
| Vídeo recém-publicado aparece como "Conteúdo sob análise", visível só para a conta (27/12) | É a análise do TikTok. Conferir a lista minutos depois: tem de passar para "Todos". Se não passar, avisar o Matheus. |
| Limite diário de verificações de conteúdo do TikTok (27/12): depois de cerca de 24 envios no dia, a "verificação de conteúdo simples" passou a responder "Você atingiu o limite de verificações para hoje. Tente novamente amanhã." A de música continuou funcionando. | Contar os envios do dia. Passou de 20, avisar o Matheus antes de montar lote novo para o mesmo dia. Ao bater no limite: não publicar, deixar cada vídeo pronto como rascunho (descrição, capa, rótulo de IA, verificação de música) e publicar quando o limite renovar. Publicar sem a verificação de conteúdo só com ordem do Matheus. |
| Busca do campo de envio do vídeo não achou nada com a frase "Selecionar vídeo" (27/12) | Procurar pelo campo de arquivo do envio de vídeo (tipo `file`). O campo de "Carregar capa" muda de referência de um envio para o outro: buscar de novo em cada vídeo e nunca reaproveitar a referência anterior. |
| A verificação de conteúdo falhou duas vezes seguidas no mesmo vídeo (27/12, vídeo 21) | Aplicada a regra: rascunho salvo e aviso ao Matheus. Não tentar uma terceira vez no mesmo envio. |
| Publiquei com a opção "Remix" marcada (27/12, vídeo 30, quem-faz-a-voz), mesmo com a regra acima mandando desmarcar: vi a tela e não agi. Depois de publicado, nem a edição do TikTok Studio nem a página do vídeo no computador mostram essa opção. | Conferir "Remix" no mesmo olhar do rótulo de IA, antes do clique em Publicar. Ela não aparece em todos os envios; quando aparecer, desmarcar. Avisar o Matheus do que ficou. |
| A guia abriu no outro perfil do Chrome (27/12), e o Matheus corrigiu de novo. Os nomes "Browser 1" e "Browser 2" trocam entre si quando a conexão cai. | Antes de abrir a primeira guia, listar os navegadores e escolher pelo identificador que começa com `95a516af`, nunca pelo nome. Depois, ver na tela a conta `@cortesecreto.br`. |
| O mesmo perfil do Chrome (`95a516af`) passou a abrir outra conta (27/12): o TikTok agora entra como `@eduu343` e o YouTube Studio no canal "edu santos" (`@edusantos-g2l`), porque o Matheus conectou as contas do segundo repositório ali. | O identificador do perfil não prova mais a conta. Antes de cada envio, abrir `tiktok.com/profile` e ler o @ na tela; no YouTube, ler o nome do canal no Studio. Conta diferente da conta do pedido: parar e avisar o Matheus, nunca trocar sozinho. |
| A lista do TikTok Studio às vezes carrega zerada ("Publicações 0", "Rascunhos 0") (27/12) | É falha de carregamento, não perda de vídeo. Recarregar antes de concluir qualquer coisa e antes de clicar. |
| Só as visualizações das Análises não dão o total do momento (27/12) | As Análises vão até o dia anterior. Para o total de agora, somar vídeo a vídeo na lista de conteúdo, rolando até o fim e conferindo que a quantidade lida bate com o total de publicações. |
| Capa genérica (28/12): 32 das 64 capas aprovadas mostravam console, disco, prédio ou dinheiro, e não o GTA VI. | A trava `gates.capa_real` exige imagem do próprio jogo na capa e no primeiro quadro. As capas antigas da conta foram trocadas pela edição do TikTok Studio. |
| Foto que não combina com a fala (28/12): uma sala de aula infantil ilustrava um professor de Nova York. | Ler cada narração ao lado das fotos dela antes de montar. |
| Voz ambígua em preço (28/12): "dez parcelas" soou como "desde parcelas" e valores ditos sem "reais" viraram outros números na transcrição. | Preço falado com "reais" por extenso e frase começando por verbo ou artigo, não pelo número. |
| Navegador travado durante a montagem (28/12): com dois vídeos sendo montados, a página do TikTok não respondia. | Montar tudo primeiro e só depois usar o navegador para publicar. |
| Capa com arma ao lado do nome de pessoa real (28/12): a primeira capa do vídeo do Zuckerberg mostrava a Lucia armada. Trocada antes de montar. | Vídeo que cita pessoa real não leva arma na capa, no primeiro quadro nem ao lado do nome. |
| Fachada de uma loja enquanto a fala citava outra (28/12): foto da GameStop no relato sobre a Best Buy. Vídeo remontado antes de aprovar. | Relato ou crítica a uma empresa nunca leva a marca de outra na tela: usar a própria ou imagem neutra. |
| Campo para trocar capa de vídeo já publicado não aparecia (28/12). | Em "Editar capa", remover a capa antiga no "x" da miniatura; só então surge o campo "Carregar capa". Limite do TikTok: uma edição por dia e só nos 7 dias depois de publicar. |
| Dois vídeos novos repetiam assunto e trecho de vídeos já publicados (28/12): "Neblina de Silent Hill" e "Apaga e faz de novo". Trocados antes de postar. "Star Fox no cartucho" saiu com cerca de 7,7 s de trecho igual ao de "neblina-silent-hill", com outro assunto. | Antes de escrever, comparar o assunto e os segundos do trecho com todas as pautas já publicadas daquele episódio. |
| Câmera deslizando entre duas pessoas (28/12): em "Que ego é esse", publicado, cerca de 4 s mostram a cama e o painel no lugar do Chico Moedas. O enquadramento andava aos poucos de um ponto ao outro. Troca autorizada pelo Matheus em 28/12/2026 ("Pode trocar"): a versão corrigida está em rascunho no TikTok Studio. Quando ela passar nas duas verificações, apagar o vídeo 7724425916205534465 e publicar a nova. | Episódio com duas câmeras leva corte seco no `foco`: dois pontos com menos de 10 ms entre eles. Conferir o trecho com pelo menos três quadros por segundo antes de aprovar. |
| O limite diário de verificações do TikTok voltou a aparecer (28/12), depois de 29 publicações na conta no mesmo dia. | Contar com isso em lote grande: publicar primeiro os mais importantes e avisar que o resto pode virar rascunho. |
| Clique no botão errado no TikTok Studio (29/12): a página rolou diferente e o clique que ia ligar a verificação de música caiu em "Salvar rascunho". Nada foi publicado; o rascunho só foi salvo de novo. | Tirar a foto da tela antes de cada clique em chave ou botão de publicar; nunca reaproveitar a posição de outra tela. Publicar fica sempre em chamada separada, depois de ver as duas verificações na foto. |

## 3. Roteiro fixo de todo pedido

**Antes de começar**

- [ ] `git fetch origin`; se houver novidade, `git pull` e `git push roberto origin/main:main`.
- [ ] Ler `MESTRE.md` (itens `novo`, `pendente`, `executar`) e esta auditoria.
- [ ] Conferir o pedido contra as ordens vigentes. Dúvida sobre direito de uso: perguntar.
- [ ] Métricas lidas antes de lote novo: `registro/metricas_AAAA-MM-DD.csv`, `python main.py registro`, `METRICAS.md`.
- [ ] Âncora conferida no `DIREITOS.md`; tema dentro do posicionamento (podcast, streamer, cultura de live).

**Antes de montar**

- [ ] Criador liberado em `criadores.yaml`; crédito igual ao canal da fonte.
- [ ] Cada frase da narração conferida no original; fato externo com fonte na pauta.
- [ ] Trechos sem palavrão, sem vídeo de terceiro, sem transmissão esportiva.
- [ ] Legenda revisada; `conferir` passou.
- [ ] Pedido final único (`pergunta` ou `cta`) como última frase da narração; número na tela ou na fala só com `fato_fonte`.
- [ ] Gancho, capa e roteiro diferentes dos da outra conta; molde diferente dos últimos vídeos.

**Antes de aprovar**

- [ ] Tira de quadros do vídeo inteiro e capa vistas.
- [ ] Capa com o assunto real (`THUMBNAIL.md`), lida em miniatura; primeiro quadro também mostra o assunto.
- [ ] Som do vídeo final ouvido por transcrição.
- [ ] Assinatura diferente da do último aprovado.

**Antes de publicar**

- [ ] Pausa de envio suspensa pelo Matheus.
- [ ] O @ na tela é o da conta do pedido (`@cortesecreto.br` ou `@eduu343`), lido em `tiktok.com/profile` naquela hora. O perfil do Chrome sozinho não prova a conta.
- [ ] No máximo 6 publicações no dia.
- [ ] Envios do dia contados: perto de 24, a verificação de conteúdo do TikTok para até o dia seguinte.
- [ ] Arquivo de envio completo (duração e tamanho conferidos).
- [ ] Descrição lida de volta no campo; capa enviada; rótulo de IA ligado; "Remix" desmarcado se aparecer.
- [ ] As duas verificações do TikTok com "Nenhum problema encontrado".

**Depois**

- [ ] Link conferido como "Todos"; abas fechadas.
- [ ] Página pública do vídeo aberta: capa, primeiro quadro e descrição conferidos fora do Studio.
- [ ] Verificação anotada em `registro/verificacoes.csv` quando não foi a padrão; `python main.py registro`.
- [ ] `MESTRE.md` e `BANCO_30_DIAS.md` atualizados, sem apagar nada.
- [ ] Testes rodados; commit; `git push origin <ramo>` e `git push roberto <ramo>`.

## 4. O que sempre pede o ok do Matheus

- Baixar arquivo novo que não seja liberado sem perder monetização (dizer nome, origem e tamanho). O que é liberado desce sozinho desde 27/12/2026: ver "Downloads" no `CLAUDE.md`.
- Usar criador que não esteja liberado, ou foto sem licença clara.
- Mudar perfil, bio ou configuração da conta.
- Apagar ou despublicar vídeo.
- Qualquer coisa que as regras do Muse e uma ordem dele deixem em conflito.

Nunca faço, nem com ordem: digitar senha, resolver verificação de robô, usar
`--force`, pôr segredo no Git.

## 5. Registro de mudanças

| Data | Mudança |
|---|---|
| 26/12/2026 | Primeira versão, sobre o dia 1 (18 vídeos publicados). |
| 27/12/2026 | Ordem nova: juntar ao `main` sem PR. Ramo `feat/pipeline-cortes` juntado ao `main` nos dois repositórios, já com a fila prioritária de GTA VI que o Muse publicou no mesmo dia. |
| 27/12/2026 | Ordem nova: download automático do que é liberado sem perder monetização. Antes, todo lote pedia o ok. |
| 27/12/2026 | Fila prioritária de GTA VI em execução: registro por vídeo em `GTA_VI_10_CONTEUDOS.md`. Todo vídeo de GTA VI sai com `monetizacao: nenhuma` e a ficha passou a gravar `sem_receita` (`src/pipeline.py`). Entraram 4 achados de conferência e 4 do ambiente (estrutura repetida, crédito em outro alfabeto, rosto errado para o nome, transcrição do conferente; caixa de saída, Remix, demora da verificação, "Conteúdo sob análise"). Primeiro lote baixado sozinho pela regra nova: 54 fotos do Wikimedia Commons (domínio público, CC0 e CC BY), 35 MB, registradas em `fontes/fotos/fotos.json`. |
| 27/12/2026 | Segundo lote da fila de GTA VI: mais dez vídeos publicados, 20 de 60. Entraram 2 achados de conferência (rosto de anônimo junto de um nome, bloco com imagem de menos) e 2 do ambiente (Publicar é a última ação do lote; verificação do TikTok que falha pede nova tentativa). |
| 27/12/2026 | Terceiro lote da fila de GTA VI: dez vídeos aprovados, um publicado (21 de 60) e nove em rascunho no TikTok por causa do limite diário de verificações de conteúdo. Entraram 2 achados de conferência (rosto de personagem junto do nome de outra pessoa, três vídeos com a mesma estrutura no lote), 3 do ambiente (limite diário de verificações, busca do campo de envio, verificação que falha duas vezes) e um item no roteiro fixo (contar os envios do dia). Lote baixado sozinho: 19 fotos do Wikimedia Commons (domínio público, CC0 e CC BY), cerca de 9,4 MB, registradas em `fontes/fotos/fotos.json`. |
| 27/12/2026 | Ordem do Matheus ("Publique agora"): os nove rascunhos de GTA VI foram publicados só com a verificação de música, porque a de conteúdo seguia no limite diário; 30 de 60 no ar. A ordem vale para estes nove; a regra das duas verificações continua para os próximos. Entraram 4 linhas do ambiente (Remix marcado, perfil do Chrome pelo identificador, lista zerada, total de visualizações) e "Remix" no roteiro fixo. |
| 27/12/2026 | Ordem do Matheus: envio automático pausado até segunda ordem. Ele vai conectar o TikTok e o YouTube da conta do segundo repositório (`robertosoares743-cyber`), e eu confiro se tudo abriu. Conferido no dia: não havia tarefa agendada nem fila de envio rodando neste projeto. |
| 27/12/2026 | Contas do segundo repositório conferidas sem postar nada: TikTok `@eduu343` e YouTube "edu santos" (`@edusantos-g2l`), as duas com a página de envio abrindo. No YouTube, os recursos intermediários (vídeo com mais de 15 minutos e miniatura personalizada) aparecem como "Qualificado", ainda não "Ativado". A pausa continua. |
| 27/12/2026 | Trabalho na `@eduu343` iniciado, no mesmo modelo da `@cortesecreto.br`. O editor passou a gravar no vídeo o @ da conta da pauta e recusa conta desconhecida. |
| 27/12/2026 | Marca "Pausa na Fase" criada para a `@eduu343`: foto trocada no TikTok; nome e @ esperam o TikTok liberar. O vídeo dessa conta leva o nome da marca, não o @, porque o @ vai mudar. Dez fotos livres baixadas do Wikimedia Commons (Bagdá, Londres, Paris e Blu-ray), registradas em `fontes/fotos/fotos.json`. |
| 27/12/2026 | O Matheus liberou a publicação do primeiro lote da `@eduu343` (seis vídeos de GTA VI). A liberação vale só para estes seis; para o resto, a pausa continua. |
| 27/12/2026 | Primeiro lote da `@eduu343` publicado: seis vídeos de GTA VI, todos com as duas verificações do TikTok sem problema. Links em `GTA_VI_10_CONTEUDOS.md` (36 das 60 vagas usadas). Um deles foi remontado antes de sair, porque a foto de um homem real aparecia junto do nome de um jogador citado (erro já listado acima). |
| 28/12/2026 | Segundo lote da `@eduu343` publicado: dez vídeos de GTA VI, todos com as duas verificações do TikTok sem problema. Links em `GTA_VI_10_CONTEUDOS.md` (46 das 60 vagas usadas). A exceção "10 videos e poste automatico" acabou aqui; a pausa continua. Dois foram remontados antes de sair: num, a fala "Teve fã que desconfiou" soava como outra palavra; no outro, a capa afirmava "Faltou para jogar" e o roteiro diz que ninguém provou isso, então virou pergunta. Entrou a regra de que a capa não afirma mais que o roteiro. No envio, a página travou uma vez no meio da descrição e duas etiquetas não entraram (`#preco` e `#dublagem`): ler a descrição de volta antes de seguir. Lote baixado sozinho: 15 fotos do Wikimedia Commons (domínio público, CC0 e CC BY), cerca de 8,6 MB, registradas em `fontes/fotos/fotos.json`. |
| 28/12/2026 | Ordem do Matheus: automações da sessão canceladas, volta só quando ele pedir. Conferido no dia: nenhuma tarefa agendada, nenhum processo e nenhuma outra sessão ligada a esta rodando. |
| 28/12/2026 | Terceiro pedido do dia, na `@cortesecreto.br`: dez vídeos de GTA VI publicados (56 das 60 vagas) e a regra de capa do Muse aplicada, com trava nova, auditoria das 64 capas e troca das genéricas desta conta. Relatório em `MESTRE.md`. |
| 28/12/2026 | Quarto pedido do dia, na `@cortesecreto.br`: as quatro vagas que faltavam de GTA VI publicadas, fila completa em 60 de 60. |
| 28/12/2026 | Quinto pedido do dia, na `@cortesecreto.br`: "Coringa ou Paulinho" publicado e vinte vídeos do banco prontos, 14 no ar e 6 em rascunho pelo limite diário de verificações. Todos os publicados passaram nas duas verificações do TikTok, com o rótulo de IA ligado. O Matheus autorizou baixar seis episódios ("Pode baixar os seis"); saíram dois: Casimiro com Chico Moedas (26/09/2026, 308 MB; eu tinha anunciado 156 MB) e Podpah Rango Brabo 151 (22/12/2026, 487 MB), ambos por decisão do dono, sem licença livre. Os outros quatro (um do Coringa e três de Flow e Casimiro) pararam na verificação de robô do YouTube e não insisti. |
| 29/12/2026 | Ordem do Matheus: "Regrave com as ultimas atualizações do muse no repositório". Os 7 rascunhos foram regravados na voz Piper e passaram pelas travas novas (campo `regravada` na pauta); nada foi enviado ao TikTok. Entraram as duas ordens do Muse de 29/12: regras de nicho retiradas dos manuais (`TEMAS_AMPLOS.md`) e fila ampla proposta; bio e foto do perfil esperam o ok dele. Erro novo: pus duas cenas sem olhar o quadro e uma mostrava vídeo de terceiro na tela do streamer; regra: cena nova só entra depois de ver o quadro daquele segundo, e a aprovação vem depois da conferência, nunca antes. Depois, com o "Pode trocar" dele: os 7 regravados subiram como rascunho (descrição, capa e rótulo de IA) e os 7 rascunhos antigos foram apagados; 77 publicações e 7 rascunhos na conta, nada publicado. |
| 28/12/2026 | Correções da auditoria completa do Muse. Voz trocada para Piper `pt_BR-faber-medium`; pedido final único com trava; peça em inglês com trava e voz própria; travas novas de molde, de peça repetida entre contas, de foto no corpo do vídeo, de número sem fonte e de frase trocada pela voz; registro por vídeo (`registro/videos.csv`, `METRICAS.md`, `DIREITOS.md`). Erro registrado: nove vídeos de 27/12 saíram sem a verificação de conteúdo e o dia teve 30 publicações, cinco vezes a cadência; a regra agora é teto de 6 por dia e métrica lida antes de cada lote. |
| 29/12/2026 | Ordens do Matheus: "Pode publicar", legenda pequena em inglês em todo vídeo e "Faça tudo o que precisa sem pedir permissão". Métricas lidas antes do lote. Seis vídeos publicados na `@cortesecreto.br` (teto do dia), todos com as duas verificações e o rótulo de IA: "Que ego é esse" regravado (sem a legenda em inglês, saiu antes da ordem) e cinco já com ela. O "Que ego é esse" antigo foi apagado. "Chorou sem entender" ficou em rascunho para o dia seguinte. Regra nova no pipeline: campo `en` por trecho e `gates.legenda_en`. Erro novo registrado: clique no botão errado por posição reaproveitada. |
| 29/12/2026 | Pedido do Matheus: auditoria como espectador, com mais profissionalismo. Resultado em `AUDITORIA_ESPECTADOR.md`. Erro meu achado: vídeos de hoje aprovados com rosto cortado, legenda sobre a boca e capa ruim, contra regra já escrita. Regra: antes de aprovar, olhar a capa em miniatura e um quadro a cada 2 s; se um rosto estiver cortado ou coberto, reprova. |
| 29/12/2026 | Ordem do Matheus: auditar, melhorar e atualizar com base em tudo o que o Muse enviou no dia (`MILHOES.md`, `VISUAL.md`, `ESTUDO_MELHORIAS.md`, `NUNCA_ESTATICO.md`, `FALTAS_E_CORRECOES.md`). Molde novo no pipeline com trava, obrigatório em pauta a partir de 30/12, e um vídeo de prova. Nada publicado. Erros meus achados na conferência da prova: gente mexendo a boca sob a nossa voz e nomes da animação fora do quadro; regra: olhar um quadro por segundo de toda peça que estreia uma animação. |
| 29/12/2026 | Correção do Matheus: "Vejo uma falha grave de utilizar fotos de fundo quando a IA começa a falar de algo sem sentido, não incluiu as melhorias novas" e ordem de estudar a fundo o que o Muse enviou e "incluir de verdade na forma que cria". Erro meu: tratei os planos como travas e enfeite e chamei de feito; a foto entrava por tempo, sem ligação com a frase. Regra: toda frase da narração tem na tela o que ela diz (`gates.cena_por_frase`), foto solta reprova, e antes de mostrar o vídeo leio cada frase olhando o quadro daquele segundo. Estudo em `AUDITORIA_CRIACAO.md`. O envio ao TikTok foi parado antes de começar. |
| 29/12/2026 | Correção do Matheus: "Verifique as frases avisando que em ingles não faz sentido, isso não deve acompanhar o video, inclua como regra trabalhar sempre centralizado ao meio, frase, escrita, imagem". Erros meus: frase embaralhada na tela para dizer que ele não entendia inglês; legenda em inglês repartida por tempo, que corria fora da fala; textos 70 pontos à esquerda. Regra: nada ilegível na tela, uma frase em inglês para cada frase dita (`gates.ingles_junto`) e tudo em x = 540 (`gates.centralizado`); rosto no meio, conferido com a linha do meio. |
| 29/12/2026 | Ordem do Matheus: "Faça uma auditoria completa procurando furo com base nos ensinos de hoje, com foco principal no que o muse incluiu no repositório". Resultado em `AUDITORIA_CRIACAO.md`, parte 4. Erros meus, os mais graves: cortei o começo de uma frase do convidado e ela passou a responder outra coisa; juntei a fala de duas pessoas como se fosse uma; repeti fala já publicada sem medir; escrevi que não havia trava de nicho no código, e há. Regra: antes de montar, ler na fonte a frase inteira e ver quem fala em cada corte; fala repetida tem limite (`gates.fonte_repetida`); "feito" só com prova no vídeo ou no código. |
| 30/12/2026 | Correção do Matheus: "Voce ainda fala de ingles no video, verifique o por que". Causa: em 29/12 ele pediu para tirar as frases que avisam do inglês e eu entendi como defeito da legenda traduzida e do texto embaralhado; consertei os dois e deixei o assunto no roteiro (duas frases da narração, duas placas na tela e a fala do convidado). Regra: o vídeo não fala de inglês, idioma nem tradução (`gates.assunto_ingles`), e, quando a correção dele aceita mais de uma leitura, confiro todas no vídeo antes de dizer que está feito. |
| 30/12/2026 | Ordem do Matheus: dez vídeos na ordem das novidades do Muse. Cinco publicados e cinco em rascunho, por causa do teto de 6 por dia. Gerador novo para pauta sem fala de criador (`src/dados.py`). Entraram 4 achados de conferência. O agendamento do TikTok pede uma permissão, que só ele dá. |
