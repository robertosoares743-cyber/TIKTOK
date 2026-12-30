# Auditoria pelo olhar de quem assiste

29/12/2026, pedido do Matheus: "pensando como um usuário que assiste meus vídeos", com mais profissionalismo e cruzando com o que o Muse mandou. Conta: `@cortesecreto.br`.

**Status:** diagnóstico pronto. Em 29/12/2026 o Matheus mandou juntar a correção com as novidades do Muse; o que foi aplicado está na parte 5. Nenhum vídeo publicado foi alterado.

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

Depois da auditoria o Muse enviou, no mesmo dia, `MILHOES.md`, `VISUAL.md` (com as camadas), `ESTUDO_MELHORIAS.md`, `NUNCA_ESTATICO.md` e `FALTAS_E_CORRECOES.md`, todos com status executar. Eles confirmam os achados e estão nas partes 5 e 7.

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

## 5. O molde novo: o que entrou e o que não entrou

Vale para pauta com data a partir de 30/12/2026, nas duas contas, ou com `molde_novo: true`. Pauta antiga continua como era.

| Pedido | Origem | Situação |
|---|---|---|
| Abrir na fala real, 2 a 8 s, com som | auditoria 1; `ESTUDO` B6 | feito, com trava (`gates.conducao`, `gates.abertura`) |
| Fala original em ao menos 35% | auditoria 3 | feito, com trava |
| Embalagem antes do roteiro: promessa, demanda com link, formato da casa | `MILHOES.md` 1, 2 e 4 | feito, com trava (`gates.embalagem`); a trava confere que há link, não se a demanda é real |
| Sombra roxa trocada por faixa leve atrás da legenda | auditoria 4 | feito |
| Ampliação de no máximo 2 vezes | auditoria 5 | feito, com trava (`gates.enquadre`) |
| Título de cada parte aparece e sai; sem linha de progresso | auditoria 8 | feito |
| Legenda maior (76 px) | `ESTUDO` C17 | feito |
| Ideia explicada em animação; número que se move | `VISUAL.md` 1 | feito: cinco animações em `BIBLIOTECA_VISUAL.md`, uma obrigatória por vídeo |
| Elemento fixo da casa | `VISUAL.md` 4 | feito para a `@cortesecreto.br` (a fechadura); a `@eduu343` precisa do dela |
| Cor por formato, título que se monta, câmera que empurra devagar, troca em até 4 s | `VISUAL.md`, camadas | feito |
| Desenho de som próprio | auditoria 12; `ESTUDO` D23 | feito |
| Voz com pausa e velocidade variadas | `ESTUDO` D20 | feito dentro do que a voz permite; ênfase numa palavra só, a Piper não faz |
| 2 ou 3 hashtags | `ESTUDO` F29 | feito, com trava |
| Profundidade em camadas (parallax) e 3D | `VISUAL.md` 3 e camadas | não feito: recortar a pessoa do fundo e fazer 3D pedem programa novo, que só entra com ok do Matheus |
| Trava automática de rosto cortado e texto sobre rosto | auditoria 5 e 6 | não feito: pede um programa de detecção de rosto; por ora entrou na lista de confirmação de quem aprova |
| Música como tensão | `ESTUDO` D22 | não feito: falta trilha com direito registrado |
| Reembalar o catálogo | `MILHOES.md` 6 | espera o ok: mexe em vídeo já publicado. Primeiras: "Azul-petróleo", "Expulso da creche", "Que ego é esse", "Pedra de ataque" |

## 6. Leitura dos nossos vídeos acima da média

A média da conta é de cerca de 260 visualizações por vídeo; quase tudo vem de três.

| Vídeo | Visualizações | Tempo médio | O que tem de diferente |
|---|---|---|---|
| Melhor ano dos games | 14 mil | 3,5 s | disputa com contagem regressiva; pergunta que qualquer jogador responde ("1998 ganha de 2026") |
| Oito mil capturas (Flow) | 2.890 | 6,0 s | número grande e tema de IA |
| Portal da usina (GTA VI) | 1.376 | 2,6 s | mistério de um jogo em alta; sem receita |

Leitura: os três têm tema largo e um número ou disputa no título. Nenhum segurou o público, então o que se aproveita é o tema e a embalagem, não a abertura. O próximo do banco deve ser um "debate com placar". São só três casos; é pista, não regra.

## 7. As 12 faltas (corrigido no mesmo dia: ver `AUDITORIA_CRIACAO.md`)

O Matheus reprovou a primeira prova: foto de console enquanto a voz falava do jogo. A tabela abaixo descreve aquela primeira prova. As linhas 1, 2, 3 e 5 mudaram: personagem fixo, cena desenhada por frase, tempo ouvido em cada palavra e passagem pela fechadura.

### As 12 faltas do `FALTAS_E_CORRECOES.md` e o `NUNCA_ESTATICO.md`, item a item

"Feito" quer dizer: está no código e aparece no vídeo de prova. Efeito em visualização nenhum item tem ainda, porque nada foi publicado.

| Falta | Situação | Onde |
|---|---|---|
| 1. Personagem ou elemento fixo | feito para a `@cortesecreto.br`: a fechadura, em todo quadro. Personagem desenhado não existe; é decisão de identidade do Matheus | `animacao.fechadura` |
| 2. Movimento | feito: cena e foto com câmera andando, animação obrigatória, desenho que se traça; o vídeo pronto é medido e tela parada por mais de 1 s reprova. 3D não feito | `gates.movimento`, tipo `desenho` |
| 3. Sincronia palavra e cena | feito nas animações: cada elemento entra na palavra que o nomeia (`animacao.na`). O tempo da palavra é calculado pela posição na frase, com erro de fração de segundo. A troca de fotos ainda é por tempo, não por palavra | `animacao.tempos` |
| 4. Áudio com direção | feito em parte: pausa e velocidade variam por frase e há som em cada movimento. Ênfase em palavra e música não | `voz.py`, `sons.py` |
| 5. Passagem com significado | feito em parte: corte seco com som, sem transição de pacote. Cena que se transforma na seguinte não foi feita | `editor.py` |
| 6. Interação | feito em parte: a pergunta final é obrigatória e sai do assunto do vídeo. Pauta vinda de comentário é rotina semanal e ainda não começou | `gates.cta` |
| 7. Linguagem | feito: frase de até 18 palavras; número com fonte já era trava. Virada e gancho escrito por último ficam com quem escreve | `gates.roteiro` |
| 8. Embalagem | feito nas pautas novas; reembalar o catálogo espera o ok | `gates.embalagem` |
| 9. Formato reconhecível | feito: quatro formatos, cada um com a sua cor | `molde_novo.formatos_casa` |
| 10. Leitura de outlier | feito uma vez (parte 6); repete a cada lote. O gráfico de retenção por forma ainda não foi lido | parte 6 |
| 11. Volta ao começo | feito: a última frase precisa retomar uma ideia do gancho | `gates.roteiro` |
| 12. Som e legenda | legenda grande e versão em inglês feitas; música com direito registrado não | `config.yaml` |

Teste de estilo do `NUNCA_ESTATICO.md` (mesmo roteiro, dois estilos): bloqueado. Só dá dado publicando as duas versões, e duas peças com o mesmo roteiro na mesma conta são conteúdo repetido, que a nossa trava reprova. Decisão do Matheus: testar os dois estilos em roteiros diferentes do mesmo formato, ou abrir exceção.
