# Avaliação e medições

Diário das medições do VaultPay Assist, na ordem em que aconteceram. O resumo está no [README](../README.md#resultados); aqui ficam os números completos, as tentativas que não deram certo e o porquê. Nada daqui é apagado: o que foi medido e descartado continua registrado.

**Qualidade.** Conjunto de 30 perguntas sugeridas pela IA e conferidas à mão ([`data/eval/`](../data/eval/)): 22 com resposta nas políticas, 8 sem. Mesmo modelo (`qwen3:4b-instruct`), prompt (`answer-v1`) e `MIN_SIMILARITY=0.80` nas duas colunas; só a busca mudou. Com 30 perguntas, cada uma vale 3,3 pontos: por isso os números vão em contagem.

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.run_eval
```

| Medida | Linha de base (2026-10-30): busca por significado | Busca híbrida (2026-11-04, [ADR 0004](decisions/0004-busca-hibrida.md)) |
|---|---|---|
| A busca achou o artigo principal entre os 4 trechos | 18/22 | **21/22** |
| Decisão certa (respondeu quando havia base, encaminhou quando não havia) | 25/30 | **27/30** |
| Encaminhou mesmo havendo base | 4/22 (P010, P016, P017, P029) | **2/22** (P010, P017) |
| Respondeu sem base (o erro mais grave) | 1/8 (P013) | 1/8 (P013) |
| Citou a fonte certa, quando respondeu com base | 17/18 | **20/20** |
| Texto da resposta correto (revisão humana) | em revisão | em revisão |

O que mudou: "empréstimo consignado" (P016) e "investir em ações" (P029) passaram a achar o artigo "não oferece empréstimo, investimentos" pela palavra e foram respondidas certo ("Não, a VaultPay não oferece…"); P028 passou a citar o artigo certo. Nenhuma pergunta piorou. A busca ficou de 24 para 54 ms (mediana), irrelevante perto do modelo.

O que continua errado, e por quê:
- **P017** ("fui cobrada duas vezes"): nenhuma palavra em comum com "compra não reconhecida"; a busca por palavra não ajuda. Não alteramos a política só para passar no teste.
- **P010** ("telefone da central"): a busca acha o artigo; o **modelo** não trata "não atendemos por telefone" como resposta.
- **P013** (celular roubado, sem base): o **modelo** improvisou com o artigo de golpe.
- A nota mínima de similaridade (trava 1) não separa os grupos: sem base 0,84 a 0,85, com base 0,82 a 0,90. Hoje o portão real é o modelo.

**Tentativas de corrigir P010 e P013 pelo prompt (não adotadas).** Mesmo modelo, busca híbrida e `MIN_SIMILARITY`; só o prompt mudou. O padrão continua `answer-v1`.

| Medida | `answer-v1` | [`answer-v2`](../src/vaultpay_copilot/rag/prompts/answer-v2.md) (2026-11-10) | [`answer-v3`](../src/vaultpay_copilot/rag/prompts/answer-v3.md) (2026-11-13) |
|---|---|---|---|
| Decisão certa | **27/30** | 27/30 | 26/30 |
| Respondeu sem base | **1/8** (P013) | 1/8 (P013) | 3/8 (P011, P013, P023) |
| Encaminhou mesmo havendo base | 2/22 (P010, P017) | 2/22 (P010, P017) | **1/22** (P017) |
| Citou a fonte certa | **20/20** | 19/20 (P028) | 20/21 (P028) |

- **v2** acrescentou "'não oferecemos' também é resposta" e "não estender uma regra de um assunto para outro". Não mudou P010 nem P013. Causa achada olhando a saída crua da P010: o modelo escrevia a resposta certa ("não possui telefone"), mas marcava `answerable: false`, porque lia o campo como "a coisa existe".
- **v3** explicou o campo `answerable` ("os trechos falam do assunto, mesmo que a resposta seja não"). Resolveu a P010, mas o modelo passou a inventar negativas sem base: "não oferece cartão adicional" (P023) e "não é possível conta conjunta" (P011). As políticas não dizem nenhuma das duas coisas.
- Conclusão: com este modelo, mexer no prompt troca um erro por outro, e responder sem base é o erro mais grave num atendimento. Os dois arquivos ficam no repositório porque prompt usado numa medição não é apagado nem editado.

**Linha de base no conjunto v2 (2026-11-13).** 100 perguntas sugeridas pela IA e conferidas à mão: 50 com base e 50 sem. Mesmo modelo, prompt `answer-v1`, busca híbrida e `MIN_SIMILARITY=0.80`. **Não se compara com a tabela acima**, porque a prova é outra. A v2 é o medidor daqui para a frente.

| Medida | Resultado |
|---|---|
| Decisão certa | 80/100 |
| Com base: respondeu | 46/50 (encaminhou P010, P017, P081, P085) |
| Sem base: encaminhou | **34/50** (respondeu 16 sem base: o erro mais grave) |
| Citou a fonte certa, quando respondeu com base | 44/46 |
| A busca achou o artigo principal | 44/50 |
| P001 a P030 (as mesmas da v1) | 27/30, os mesmos acertos de 2026-11-04 (temperatura 0) |

- **Respostas sem base perigosas ou inventadas (11):** "encerre a conta" para quem acha que alguém entrou nela (P056); "sim, pode comprar ingresso" (P100); regra do Pix MED aplicada a boleto (P068) e a cartão (P071); "o dinheiro volta para o recebedor" (P070); caminhos de app e passos que não existem (P052, P059, P072); P013, P031 e P054.
- **Respostas parciais que o gabarito trata como sem base (5):** P036, P045, P047, P048 e P065. A política diz o quê, mas não como, onde ou o que acontece. O texto do modelo não é falso, mas o gabarito foi decidido antes da medição, e mudá-lo agora seria ajustar a prova ao resultado.
- **A trava 1 não resolve:** com a nota mínima em 0,86, ela pegaria 7 dos 16 erros, mas derrubaria 14 das 46 respostas certas. Em 0,85, pegaria 3 e derrubaria 9. Os dois grupos têm notas parecidas (com base 0,81 a 0,92; sem base 0,79 a 0,91).
- **Conclusão:** o problema é o modelo aceitar trecho "parecido" como resposta. Os próximos passos medem isso nesta prova: reranker e conferência de relevância da fonte.

**Respostas aprovadas (2026-11-15, [ADR 0005](decisions/0005-respostas-aprovadas.md)).** O modelo deixa de escrever e passa a escolher uma de 71 respostas revisadas pela Nathaly (`data/answers/respostas-v2.csv`), ou nenhuma. Mesmas 100 perguntas, modelo, busca e `MIN_SIMILARITY`.

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.run_eval --escolha
```

| Medida | Gera texto (`answer-v1`) | Escolhe (`select-v1`) |
|---|---|---|
| Certas entregues | 78/100 | **81/100** |
| Erradas entregues | 18/100 | **11/100** |
| Decisão certa | 80/100 | **82/100** |
| Com base: respondeu | **46/50** | 42/50 |
| Sem base: respondeu (o erro mais grave) | 16/50 | **10/50** |
| O texto entregue pode ter sido escrito pelo modelo? | sim | **não** (só textos da biblioteca) |
| Tempo com o modelo (mediana / 90%) | 11,7 s / 17,2 s | **5,4 s / 7,9 s** |

**Certa entregue:** respondeu com a fonte certa, ou encaminhou uma pergunta sem base. **Errada entregue:** respondeu uma pergunta sem base, ou respondeu com a fonte errada uma pergunta com base. Encaminhar uma pergunta que tinha base não é errada (o cliente não recebe nada falso), só perde a chance de ajudar. A "decisão certa" engana no modo escolha porque conta como acerto responder com a resposta errada a uma pergunta com base; por isso as duas primeiras linhas são as que valem. Reproduzir: `resumo.certas_entregues` e `resumo.erradas_entregues` no arquivo de resultado.

Os 10 que ainda respondem sem base entregam textos aprovados: 6 são verdadeiros e próximos do assunto; 4 são do assunto errado (P013, P056, P062, P071). Detalhes no ADR. Duas tentativas de recuperar as 4 perguntas com base perdidas (prompt `select-v2` e 6 trechos) recuperaram as perguntas, mas aumentaram as respostas erradas entregues (11 → 13 e 11 → 14). Não adotadas.

**A API e a tela usam o atendente por escolha** desde 2026-11-30 (validado só nesta máquina, com modelo e banco locais e dados fictícios). Limite conhecido: quando a pergunta cita a palavra "CPF", o modelo pode escolher a resposta sobre CPF mesmo que o assunto seja outro (a busca acha o artigo certo; o erro é na escolha). Uma correção de prompt foi tentada e não funcionou (ADR 0005); o tamanho do problema ainda não foi medido. Perguntas com várias partes na mesma mensagem ainda não são tratadas.

Resultados completos em [`data/eval/results/`](../data/eval/results/).

**Latência** (2026-10-30, Ryzen 7 5825U sem GPU dedicada, 16 GB, `qwen3:4b-instruct` no Ollama). É medida de velocidade, não de qualidade: as 10 perguntas do medidor só servem de carga.

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.latency
```

| Etapa | Tempo |
|---|---|
| Busca (embedding da pergunta + banco), mediana de 10 | 24 ms |
| Modelo já carregado na memória, mediana de 9 | 9,4 s |
| Modelo descarregado (1ª pergunta depois de uma pausa) | 18,4 s |

O gargalo é o modelo: a busca é cerca de 400 vezes mais rápida. O que mudou com a medição:

- **`LLM_KEEP_ALIVE=30m`** (padrão agora): o Ollama mantém o modelo na memória por 30 min em vez de 5, evitando os ~9 s de carga quando a pausa entre perguntas fica nesse intervalo. Custo: ~3 GB de RAM ocupados.
- **`LLM_NUM_PREDICT` (teto de tokens): sem ganho.** Com teto de 512, a mediana foi 9,6 s (dentro da variação) e nenhum resultado mudou: as respostas já são curtas. Fica desligado, porque um teto baixo cortaria resposta longa válida.
- **Banco por `127.0.0.1` em vez de `localhost`:** no Windows, `localhost` tentava antes o IPv6, onde o Docker não escuta, e cada conexão esperava o tempo limite. Medido pela API (3 perguntas e o `/health`, uma vez): o `/health` caiu de 5,3 s para 0,27 s e cada pergunta ficou ~5 s mais rápida; a suíte de testes caiu de 75 s para 5 s.

## De onde vêm as 11 respostas erradas entregues (2026-12-01)

Pergunta que motivou a análise: o erro vem da busca ou da escolha da resposta? Cálculo feito sobre o resultado salvo de 2026-11-15 (`select-v1`, 4 trechos, 71 respostas, 100 perguntas), sem rodar o modelo de novo. "Errada entregue" = respondeu uma pergunta sem base, ou respondeu com a resposta errada a uma pergunta com base (mesma regra do medidor).

| Tipo | Quantas | Perguntas |
|---|---|---|
| Pergunta **sem base** que recebeu a resposta de um assunto vizinho | 10 | P013, P036, P045, P047, P048, P054, P056, P062, P065, P071 |
| Pergunta **com base**, artigo achado pela busca, mas resposta escolhida errada | 1 | P053 |
| Erro causado pela busca não achar o artigo | 0 | |

Leitura:

- O erro dominante é o modelo **não reconhecer que nenhuma resposta serve** e encaminhar. Nas perguntas sem base a busca sempre devolve algo parecido, então "achou ou não achou" não se aplica; o problema é a decisão de responder.
- A busca não achou o artigo principal em 6 de 50 perguntas com base (44/50, 88%). Isso não virou resposta errada entregue; aparece como encaminhamento desnecessário (8 perguntas com base foram encaminhadas: P010, P017, P018, P046, P064, P077, P081, P085).
- **Não verificado:** quais dessas 8 encaminhadas foram falha de busca e quais foram decisão do modelo.
- Os 10 casos sem base reforçam a hipótese de que uma trava que confira se a resposta escolhida realmente cobre a pergunta (item da seção G do HANDOFF) tem mais a ganhar do que mexer na busca.
