# Auditoria do zero a 100 da `@cortesecreto.br`

01/01/2027, pedido do Matheus: "Audite completamente procurando falhas, analise para melhorar efeitos, 3D, roteiro, tudo que abrange o roteiro, linguagem, tudo".
Base: os nove vídeos do padrão novo (seis no ar, três em rascunho), o código, as regras, a fila e as métricas lidas hoje. Um auditor por área, e um segundo tentou
derrubar cada falha. A lista completa, com lugar, conferência e correção, está em `registro/auditoria_2027-01-01.csv`. As notas são julgamento, não medida.

## 1. Notas

| Área | Nota | O que mais pesa |
|---|---|---|
| Fatos | 66 | um erro no ar (veneno da jararaca-ilhoa) e dois nos rascunhos |
| Linguagem | 62 | a voz erra número feminino: "dois mil cobras", "quarenta e um vezes" |
| Direitos e monetização | 58 | licenças em ordem; a conta está longe de poder receber |
| Imagem na tela | 53 | foto de outra coisa no lugar do assunto; faixa cinza; foto ampliada demais |
| Abertura | 48 | 53% ainda assistindo aos 3 s, no conjunto, contra a meta de 70% |
| Roteiro | 47 | nove vídeos com o mesmo esqueleto e a resposta cedo demais |
| Tema, título e capa | 47 | o próximo da fila é o mais fraco do radar |
| Áudio | 46 | pausas iguais, sem som de fundo, efeito que some no celular |
| Efeitos e ritmo | 44 | um movimento só: zoom de 15% em todas as fotos |
| Código e travas | 44 | `main.py` quebrado e reprovação que não reprova |
| 3D | 43 | aparência de plástico, mata em escamas, rocha em blocos |
| Distribuição | 38 | 65 a 118 visualizações; nenhum vídeo pediu para seguir |
| Regras | 38 | regras demais, que se contradizem e que o padrão novo não confere |

**Média: 50.** O que já está bom: voz no primeiro instante, texto desde o primeiro quadro, crédito e fonte na tela, licença livre nas fotos conferidas, 61 a 65 s,
legenda que acompanha a palavra. O tempo assistido subiu: entre vídeos de público parecido, a mediana foi de 8,4 s no molde antigo para 14,7 s no novo.

## 2. Números de hoje

| Vídeo | Visualizações | Aos 3 s | Aos 10 s | Tempo médio | Até o fim |
|---|---|---|---|---|---|
| Lagoa sem fundo | 118 | 67% | 35% | 16,1 s | 3,7% |
| Bicho costurado | 73 | 49% | 33% | 18,3 s | 2,6% |
| Furo da panela | 70 | 50% | 39% | 14,9 s | 5,2% |
| Livro | 68 | 36% | não lido | 12,1 s | 6,7% |
| Ilha proibida | 67 | 53% | não lido | 14,4 s | 7,5% |
| Furo da tampa | 65 | 52% | não lido | 8,2 s | 1,3% |

Amostra pequena: serve de direção, não de prova. A maior perda é nos 3 primeiros segundos; a segunda, entre 3 e 10 s.

## 3. Os três rascunhos não saem como estão

> Corrigidos e remontados em 02/01/2027. O texto abaixo é das versões de 01/01/2027.

**Baleia**
- A abertura mostra a cauda inteira; aos 25 s o vídeo diz que falta quase um lado. Conferido nos quadros.
- O desenho 3D não é o da baleia real, num vídeo cuja tese é que cada cauda é única. A real é quase toda branca, com borda preta.
- A voz diz "quarenta e um vezes". O texto "registros desta baleia" aparece sobre outra baleia.
- Nenhuma imagem é dela. O Happywhale marca fotos dela como domínio público (CC0), entre elas 26/01/2017 e 25/05/2026. Confirmar a licença na página de cada uma e a
  resolução. A de 1985 não pode: é de uso não comercial.

**Usina**
- "As duas falharam" está errado ou, no mínimo, contestado: o São Paulo Antiga, com jornal de 6/8/1932, diz que uma bomba atingiu a sala de controle. Conferido.
- "Ninguém provou" o motivo da caverna também cai: um funcionário da EMAE explicou ao Diário do Litoral que era caro e difícil pôr mais tubos na encosta. Conferido.
- A tela diz 6 geradores e o 3D mostra 4. A parte de fora é de 1926 e a da caverna, de 1956: o roteiro mistura as duas.
- A resposta ("é uma usina inteira") sai aos 2,8 s. As fotos de 8,5 a 11 s só mostram árvore e neblina.

**Ilha sem metal**
- "O aparelho anota a cada segundo" mostra um cabo queimado por raio, e o teste de 2015 mostra a casa errada.
- O brinco do 3D é prateado e gira a bússola uns 60 graus. Prata não puxa ímã, e a mudança medida lá foi mínima.
- Falta o nome da fotógrafa que pede crédito obrigatório (Márcia do Carmo, MTur).

## 4. O que já está no ar

- **Ilha proibida:** "o veneno dela ficou mais forte" é desmentido pela própria Agência Fapesp citada no vídeo: o da jararaca do continente também é mais letal em ave.
  A voz ainda diz "dois mil cobras".
- **Furo da tampa:** a morte do garoto em 2007 aparece sobre a mão de um adulto real, sem aviso, e a fonte não diz se aquela tampa tinha furo.
- **Lagoa:** a escada é da Bélgica e um mergulhador é do Japão, sem aviso. Não há foto da própria lagoa.
- **Furo da panela:** mostra a espátula com "DERRETE" e a marca de 210 °C visível, e não avisa que cabo de metal esquenta.
- **Bicho costurado:** o corte da pele para procurar a costura é contado por revista, não pelo relato do próprio cientista.
- Proposta: um comentário de correção na ilha. Apagar ou refazer, só por ordem do Matheus.

## 5. Ordem de conserto

**A. Erro que volta se não for travado**
1. Número feminino na voz (`src/core/fala.py`) e conferência que enxergue isso.
2. `main.py conferir`, `produzir` e `aprovar` quebram com `aprovado_em` (`src/pipeline.py:150`).
3. `src/dados.py` reprova e mesmo assim grava o vídeo: sair com erro e guardar o motivo na ficha.
4. Aviso obrigatório em foto que não é do lugar, do bicho ou da pessoa de que se fala.
5. Foto ampliada: avisar acima de 2 vezes, parar acima de 2,5. Hoje 58 de 199 planos passam de 2.

**B. Roteiro e linguagem**
1. De 3 a 10 s, continuar a cena da abertura; endereço e ficha técnica ficam para depois.
2. Segurar a resposta e abrir uma segunda dúvida quando ela chegar. Nos três modelos, o miolo mais fraco é o do furo da tampa.
3. Trocar o esqueleto: hoje quase todos fecham com "Para mim, o mais..." e quatro terminam com a mesma pergunta ("você entraria?" ou "você desceria?").
4. Dizer uma frase em voz alta antes de gravar: nada de frase telegráfica nem "ele" sem dono.
5. Fato do gancho e da virada com duas fontes, uma delas primária.

**C. Tela e efeitos**
1. Degradê suave no lugar das faixas cinza.
2. Título maior, branco, com uma palavra na cor do vídeo. O da baleia ocupa 26% da largura.
3. Foto clara quando entra o número; rótulo junto com o número, não antes.
4. Zoom com foco no assunto e 3 ou 4 aproximações rápidas por vídeo, na palavra-chave. Círculo que acompanha a foto.
5. Menos texto junto: hoje são até oito ao mesmo tempo.

**D. Som**
1. Duas ou três pausas de 0,45 a 0,60 s antes da revelação. Hoje 204 de 210 pausas têm 0,22 s.
2. Efeito de número que se ouça no celular; som no segundo zero; menos sopro repetido.
3. Desligar o ajuste automático de volume por frase da voz.

**E. 3D**
1. Tirar o véu de luz que deixa tudo com cara de plástico (`base.glsl:33`) e regular a luz por cena.
2. Ruído sem emenda: some o bloco quadrado na rocha e nos continentes.
3. Mata, mar e metal refeitos; textura de foto real CC0 em rocha e copa.
4. Movimento ligado à palavra dita, não só ao primeiro segundo.
5. Quantidades do desenho iguais às da fala.

**F. Publicação**
1. Contar o teto de seis em 24 horas corridas. Com até 9 nesse prazo, 17 de 21 vídeos passaram de 50 visualizações; com 10 ou mais, 12 de 74.
2. Alternar o pedido final: os 95 vídeos registrados pediram comentário e nenhum pediu para seguir.
3. O arquivo enviado tem 1,1 Mb/s, contra 5,7 do original, por causa do limite de 10 MB do envio pelo navegador. Procurar um envio sem essa perda.

### Situação em 02/01/2027

- **A, B, C, D e E: feitos** no código e nas pautas da baleia, da usina e da ilha, com testes em `tests/test_abertura.py`, `test_fala_som.py` e `test_tresd.py`. Os campos novos
  da pauta estão em `templates/pauta_dados.md`.
- **Conferido por máquina, não por ouvido:** a voz foi ouvida de volta pelo transcritor e os efeitos foram medidos. Falta alguém escutar os três num celular.
- **F1 e F3: não feitos.** O teto em 24 horas corridas ainda é contado à mão, e o envio pelo navegador continua limitado a 10 MB. **F2** espera o Matheus.
- **Ainda visível no 3D:** parede do túnel lisa demais na usina e árvores com recorte duro na borda do corte da montanha.
- As notas da parte 1 são do dia 01/01 e não foram refeitas.

## 6. Temas

Dos quatro temas do Muse de hoje: o pão enterrado e os 37 anos preso ficam no meio da fila (o segundo só depois da trava de monetização); teiú e pérola, na reserva.
Proposta de abrir a fila com temas de sinal mais alto, no lugar do umbuzeiro: o homem que pulou do avião com o dinheiro (D.B. Cooper), o músculo que pode faltar no braço, o
buraco mais fundo do mundo (Kola). Novos, com fonte lida: o avião da Varig que sumiu em 1979, o galo que viveu 18 meses sem cabeça, o cozinheiro vivo no navio afundado e
o piloto que ficou do lado de fora do avião. A fila não foi mexida: a ordem espera o Matheus, e antes de cada roteiro é preciso ter imagem livre do próprio assunto.

## 7. O que só o Matheus decide

1. Comentário de correção na ilha proibida.
2. Nova ordem da fila.
3. Música ou som de fundo: nenhum vídeo tem, e os manuais pedem. Mostrar com e sem antes de decidir.
4. Pedido para seguir em parte dos vídeos, no lugar do pedido de comentário.
5. Link da planilha na bio: as regras das Recompensas citam informação de contato comercial no perfil. Não está claro se um site conta. Hoje não atrapalha; rever
   antes de pedir a entrada, que exige 10 mil seguidores e 100 mil visualizações em 30 dias.
6. Programa 3D novo (Blender), se o motor próprio não chegar lá.

## 8. Ideias descartadas pela segunda conferência

- Obrigar a resposta só depois dos 18 s: vem de poucos vídeos e reprovaria peças que seguraram bem.
- Transição de pacote, camadas recortadas à mão e chiado gerado como trilha.
- Aplicar a cauda de outra jubarte no 3D: seria erro de fato.
- Concluir teste com quatro vídeos de cada lado: com cerca de 70 visualizações, é acaso. Somar por lote.
