# Vozes de IA gratuitas para narração — análise do Mestre

2026-12-28. Critério: grátis de verdade, pt-BR bom, baixar e usar na automação
sem mensalidade — e licença que não ameace a monetização.

> **O que vale hoje:** a voz dos dois projetos é a Piper `pt_BR-faber-medium`, por decisão do Matheus em 2026-12-28 (seção final). O ranking abaixo é a análise que veio antes da decisão e fica como histórico: a recomendação de Kokoro não está em uso.

## Ranking

1. **Kokoro-82M (recomendado para produção)** — Apache-2.0 (código e pesos),
   uso comercial liberado, roda em CPU, sem limite. Vozes pt-BR: `pm_alex` e
   `pm_santa` (masculinas), `pf_dora` (feminina). Qualidade boa e ritmo
   regular; é a escolha para narrar em volume nos dois projetos.
2. **Azure Speech, camada gratuita (oficial Microsoft)** — vozes neurais
   pt-BR (Francisca, Antonio, Thalita), 0,5 milhão de caracteres/mês grátis,
   uso comercial pelos termos. É a rota oficial das vozes que todo mundo
   conhece dos vídeos virais.
3. **Gemini TTS (AI Studio)** — qualidade boa, vozes expressivas, cota
   gratuita diária pequena por conta; serve para peças-chave, não para volume.
4. **Piper (local, offline)** — rápido e sem limite, mas qualidade pt-BR
   inferior e licença por voz (conferir o dataset de cada voz antes de uso
   comercial). Amostra gerada: voz faber.
5. **edge-tts — só rascunho.** É o atalho não oficial para as vozes da
   Microsoft que aparece em todo tutorial; sem termos de uso comercial.
   Não usar em vídeo monetizado: trocar pela rota oficial Azure.

## Fora da lista

- ElevenLabs grátis: sem licença comercial (só plano pago).
- XTTS-v2 e F5-TTS: licença não comercial.
- Clonar voz de pessoa real sem consentimento: proibido nos projetos.
- Voz de TikTok/CapCut embutida: presa à plataforma e aos termos dela.

## Regras de uso nos projetos

- Uma voz fixa por canal/conta (identidade), variação de ritmo e pausa por
  roteiro; nunca a mesma leitura robótica em molde.
- Roteiro escrito para ser falado: frases curtas, números por extenso quando
  a leitura tropeça, pausa marcada antes do número/virada.
- Divulgar uso de IA quando a plataforma pedir; voz sintética não finge ser
  pessoa real nem especialista.
- Registrar no pacote de cada vídeo: motor, voz e licença.

## Voz padrão decidida pelo Matheus (2026-12-28)

**Piper, voz `pt_BR-faber-medium`** é a voz padrão de narração deste projeto,
decidida pelo Matheus após ouvir a amostra gerada pelo Mestre. Toda narração
nova usa esta voz, com variação de ritmo e pausa por roteiro. Troca de voz só
com decisão nova do Matheus registrada no `MESTRE.md`. Antes do primeiro uso
comercial em escala, registrar no pacote a licença do dataset da voz faber.

### Registro da licença e da implantação (Claude Code, 2026-12-28)

- **Voz:** `pt_BR-faber-medium`, baixada do repositório oficial `rhasspy/piper-voices` (63 MB). O cartão do modelo, guardado em `vozes/MODEL_CARD_faber.txt`, aponta os dados em https://github.com/OHF-Voice/voice-datasets com **licença CC0**: uso comercial e edição liberados, sem exigência de crédito.
- **Programa:** `piper-tts` 1.9.3, GPL-3.0. A GPL vale para o programa, não para o áudio que ele gera; o programa não é redistribuído por nós.
- **Onde está ligado:** `config.yaml` (`voz.motor: piper`), `src/voz.py`. Cada vídeo grava na ficha `voz: {motor, voz, licenca}`.
- **Inglês (INTERNACIONAL.md):** `en_US-joe-medium`, mesma origem, dados em CC0 (`vozes/MODEL_CARD_joe.txt`). A `en_US-ryan` foi descartada por ser CC BY-NC-SA (uso não comercial).
- **Antes disso:** os 77 vídeos publicados até 28/12/2026 usaram Supertonic F2 (pacote MIT). Não houve edge-tts em nenhum vídeo nem no código.
- **Rótulo de IA:** continua ligado em toda publicação com narração sintética.
