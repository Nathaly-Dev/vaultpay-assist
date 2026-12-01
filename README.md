# VaultPay Assist

[![CI](https://github.com/Nathaly-Dev/vaultpay-assist/actions/workflows/ci.yml/badge.svg)](https://github.com/Nathaly-Dev/vaultpay-assist/actions/workflows/ci.yml)

Chatbot de atendimento ao cliente de uma fintech **fictícia**: responde só com textos aprovados, **mostra de onde veio cada resposta** e passa para uma pessoa quando não tem base, em vez de inventar.

> ⚠️ **A VaultPay é uma empresa fictícia.** Todos os documentos, políticas e dados deste projeto são inventados, para fins de estudo e portfólio.

> 🚧 **Em andamento, validado só no meu computador** (modelo e banco locais, dados fictícios, sem deploy). Funcionam: ingestão das políticas, busca, atendente, API, tela e avaliação com 100 perguntas. O que ainda não está pronto ou não foi medido está em [Limitações e próximos passos](#limitações-e-próximos-passos).

## Demo

<p align="center"><img src="docs/img/demo-claro.png" alt="Tela do chat no tema claro: pergunta sobre o limite do Pix à noite, resposta aprovada e o trecho da política citado como fonte" width="100%"></p>

<table>
<tr>
<td width="68%"><img src="docs/img/demo-escuro.png" alt="Tema escuro: pergunta sem base nas políticas, o atendente diz que não sabe e encaminha para uma pessoa, com protocolo"></td>
<td width="32%"><img src="docs/img/demo-celular.png" alt="Versão de celular: pergunta sobre cartão perdido, resposta aprovada com a fonte"></td>
</tr>
</table>

*Em cima: pergunta com resposta nas políticas, com a fonte aberta. Embaixo à esquerda: pergunta sem base (tema escuro), encaminhada com protocolo. À direita: celular. Todas as perguntas dos prints são fictícias.*

## Resultados

100 perguntas sugeridas pela IA e conferidas por mim (50 com resposta nas políticas e 50 sem), medidas sempre com o mesmo modelo, a mesma busca e a mesma nota mínima. Os números completos, as tentativas que não deram certo e o porquê estão em [`docs/avaliacao.md`](docs/avaliacao.md).

| | O modelo escreve a resposta (início) | O modelo escolhe uma resposta aprovada (hoje) |
|---|---|---|
| Certas entregues | 78/100 | **81/100** |
| Erradas entregues | 18/100 | **11/100** |
| O texto entregue pode ser invenção do modelo? | sim | **não** (só textos da biblioteca) |
| Tempo da resposta (mediana / 90%) | 11,7 s / 17,2 s | **5,4 s / 7,9 s** |

**Certa entregue:** respondeu com a fonte certa, ou encaminhou uma pergunta que não tem base. **Errada entregue:** respondeu uma pergunta que não tem base, ou citou a fonte errada. Encaminhar uma pergunta que tinha base não é errada (o cliente não recebe nada falso), só perde a chance de ajudar.

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.run_eval            # o modelo escreve
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.run_eval --escolha  # o modelo escolhe
```

Medido num notebook sem GPU, com `qwen3:4b-instruct` no Ollama. Com 100 perguntas, uma diferença de 1 a 3 está perto do ruído. Ainda são 11 erradas em 100: não é um número para produção.

## O problema

Em uma fintech, boa parte do atendimento são perguntas repetidas cuja resposta já está nas políticas (Pix, tarifas, cartão, segurança). Um chatbot genérico resolve o volume, mas cria dois riscos:

- **Alucinação:** inventar uma regra que não existe, o que em serviços financeiros gera prejuízo e reclamação.
- **Vazamento de dados pessoais:** clientes digitam CPF, e-mail e telefone na conversa, e enviar isso a um modelo sem cuidado fere a LGPD.

## A solução

- Responde **só com textos de uma biblioteca de respostas aprovadas** (71, ligadas aos artigos das políticas) e cita a fonte: o modelo **escolhe**, não escreve.
- Se não há resposta aprovada para a pergunta, diz *"não sei, vou encaminhar para um atendente"* e grava o encaminhamento, com protocolo.
- **Mascara CPF, e-mail e telefone** antes de qualquer texto chegar ao modelo ou ao banco.
- Registra conversas e encaminhamentos para análise (a pergunta é guardada já mascarada).
- Mede a qualidade com um medidor próprio e um conjunto de perguntas versionado.

**Por que o modelo escolhe e não escreve:** um modelo pequeno escrevendo livremente respondeu 16 das 50 perguntas que não têm base, algumas com regras inventadas. Trocar "escrever" por "escolher" entre textos revisados baixou as erradas entregues de 18 para 11 e cortou o tempo pela metade ([ADR 0005](docs/decisions/0005-respostas-aprovadas.md)).

## Como funciona

```mermaid
flowchart LR
    U[Cliente] --> API[API FastAPI]
    API --> M[Mascara CPF,<br/>e-mail e telefone]
    M --> R[Busca híbrida<br/>significado + palavra · pgvector]
    R -->|nada parecido| E[Encaminha para<br/>uma pessoa]
    R --> C[Respostas aprovadas ligadas<br/>aos artigos achados]
    C --> L[Modelo local escolhe<br/>uma, ou nenhuma]
    L -->|escolheu| A[Entrega o texto aprovado<br/>com a fonte]
    L -->|nenhuma| E
    A --> DB[(PostgreSQL<br/>conversas e encaminhamentos)]
    E --> DB
```

## Stack

| Camada | Tecnologia | Por quê |
|---|---|---|
| API | Python 3.12, FastAPI, Pydantic | Tipagem e validação na borda |
| Banco + vetores | PostgreSQL + pgvector (Docker) | Dados relacionais e vetores no mesmo banco, sem serviço extra |
| Embeddings | `multilingual-e5-small` (sentence-transformers, local) | O projeto é em português; custo zero |
| Busca | Híbrida: por significado + por palavra, junção por posição (RRF) | Acha o que uma das duas sozinha perde ([ADR 0004](docs/decisions/0004-busca-hibrida.md)) |
| Modelo | Ollama local, `qwen3:4b-instruct` | Custo zero; roda em notebook sem GPU |
| Interface | React, Vite, TypeScript, design system próprio | Mostra a fonte, o encaminhamento e funciona no celular ([ADR 0003](docs/decisions/0003-interface-react.md)) |
| Qualidade | pytest, ruff, Vitest, medidor próprio, CI no GitHub Actions (com `pip-audit`, `npm audit` e `gitleaks`) | Cada mudança passa pelas mesmas checagens |

## Como rodar

Pré-requisito: [Docker Desktop](https://www.docker.com/products/docker-desktop/).

1. Crie o `.env` a partir do exemplo e defina uma senha em `POSTGRES_PASSWORD`:
   ```bash
   cp .env.example .env
   ```
2. Suba o banco (na primeira vez, o schema de `db/migrations/` é aplicado automaticamente):
   ```bash
   docker compose up -d
   ```
   Se aparecer `ports are not available`, outro PostgreSQL já usa a porta 5432: troque `POSTGRES_PORT` no `.env` (ex.: `5433`) e rode o comando de novo.
3. Rode o teste de fumaça do schema:
   ```bash
   docker compose cp db/smoke_test.sql db:/tmp/smoke_test.sql
   docker compose exec db psql -U vaultpay -d vaultpay_copilot -v ON_ERROR_STOP=1 -f /tmp/smoke_test.sql
   ```
4. Banco criado antes de uma migration nova? O Docker só aplica `db/migrations/` na criação do banco; aplique as novas à mão, em ordem (a 002 e a 003 podem rodar mais de uma vez sem erro):
   ```bash
   docker compose cp db/migrations/002_escalation_service_unavailable.sql db:/tmp/002.sql
   docker compose exec db psql -U vaultpay -d vaultpay_copilot -v ON_ERROR_STOP=1 -f /tmp/002.sql
   docker compose cp db/migrations/003_keyword_search.sql db:/tmp/003.sql
   docker compose exec db psql -U vaultpay -d vaultpay_copilot -v ON_ERROR_STOP=1 -f /tmp/003.sql
   ```

### Ingestão das políticas

Pré-requisito: Python 3.12. A instalação usa o lockfile com hashes (mesmas versões em qualquer máquina):

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install --require-hashes -r requirements-ml.txt -r requirements-dev.txt
```

`requirements.txt` é só o núcleo (banco e configuração) e é o que o CI usa; `requirements-ml.txt` inclui o modelo de embeddings (PyTorch) e foi gerado no Windows.

Com o banco no ar, leia `data/policies/*.md`, gere os embeddings e grave no banco (idempotente: rodar de novo só refaz o que mudou). Na primeira vez baixa o modelo `multilingual-e5-small` (~470 MB):

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.ingestion.ingest
```

Testes (os de ingestão usam o banco real e desfazem tudo no final):

```bash
.venv/Scripts/python -m pytest -q
```

Busca (teste manual): mascara os dados pessoais da pergunta e mostra os 4 trechos mais parecidos, com a similaridade:

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.rag.retriever "Perdi meu cartão, o que faço?"
```

### O atendente

Pré-requisito: [Ollama](https://ollama.com) instalado (sem conta, roda tudo no seu computador) e o modelo baixado:

```bash
ollama pull qwen3:4b-instruct
```

O jeito de usar é pela API e pela tela (próximas seções). Como o atendente decide, em ordem, e em cada passo que falha ele **encaminha para uma pessoa** em vez de responder:

1. **Nota mínima:** se nenhum trecho das políticas é parecido o bastante com a pergunta (`MIN_SIMILARITY`), encaminha sem chamar o modelo.
2. **Resposta aprovada ligada ao trecho:** só entram na disputa as respostas aprovadas ligadas aos artigos que a busca achou. Se não há nenhuma, encaminha sem chamar o modelo.
3. **O modelo escolhe, não escreve:** ele recebe só os ids dessas respostas e devolve `{"answer_id": "R0xx"}` ou `null`, num formato fixo conferido com Pydantic. `null`, formato inválido ou um id que não estava na lista: encaminha.
4. **O cliente recebe o texto aprovado**, com a fonte (política e artigo).

A pergunta é mascarada (CPF, e-mail e telefone) antes de tudo, e se o Ollama cair o atendente responde "vou encaminhar" em vez de quebrar. A biblioteca está em [`data/answers/respostas-v2.csv`](data/answers/respostas-v2.csv) (71 respostas, revisadas por mim); o prompt, em [`src/vaultpay_copilot/rag/prompts/select-v1.md`](src/vaultpay_copilot/rag/prompts/select-v1.md). Modelo, endereço, tempo limite e nota mínima são configuráveis no arquivo de ambiente (veja o `.env.example`). Por que o modelo escolhe e não escreve: [ADR 0005](docs/decisions/0005-respostas-aprovadas.md).

O atendente anterior, que escrevia a resposta (`rag/assistant.py`, prompt `answer-v1`), continua no repositório como linha de base da avaliação:

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.rag.assistant "Qual o limite do Pix de madrugada?"
```

Decisões de modelo e chunking em [`docs/decisions/0001-embeddings-e-chunking.md`](docs/decisions/0001-embeddings-e-chunking.md).

### A API

Suba sempre por este comando (ele desliga opções inseguras do uvicorn; o porquê está no ADR):

```bash
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.api
```

Escuta só em `http://127.0.0.1:8000`. Três endereços:

- `POST /chat` com `{"question": "...", "session_id": "<uuid, opcional>"}` devolve `{session_id, conversation_id, outcome, answer, sources: [{title, article, quote}], question_masked, pii_masked}`. `outcome` é `answered`, `escalated` ou `error` (modelo fora do ar, já encaminhado); `quote` é o começo do artigo citado; `question_masked` é a pergunta como foi gravada (com `[CPF]`, `[EMAIL]`, `[TELEFONE]`) e `pii_masked` diz que tipos foram mascarados, nunca os valores.
- `POST /handoff` com `{"session_id": "<uuid, opcional>"}` chama um atendente sem passar pelo modelo (funciona mesmo com ele ocupado) e grava o encaminhamento com o motivo `user_requested`. Conta no limite de perguntas por minuto.
- `GET /health` diz se o banco e o modelo configurado estão de pé (200) ou qual caiu (503).

Proteções na borda: pergunta de 1 a 1000 caracteres e sem caracteres de controle; corpo até 16 KB; 10 perguntas por minuto por IP; uma pergunta por vez no modelo (quem chega com ele ocupado recebe 503 com `Retry-After`); erro sempre no formato `{"error": {"code", "message"}}`, sem devolver o que foi enviado; headers de segurança e `X-Request-ID` em toda resposta; log sem pergunta, resposta nem IP. Decisões e trade-offs em [`docs/decisions/0002-api-fastapi.md`](docs/decisions/0002-api-fastapi.md).

### A interface

Chat em React + Vite + TypeScript, em [`web/`](web/), com as peças do [VaultPay Design System](https://github.com/Nathaly-Dev/vaultpay-design-system) `v0.4.0` (cópia em `web/src/design-system/`, conferida por teste: não se edita). Mostra a fonte com o trecho da política, o `[CPF]` no lugar do número depois que o servidor mascara, o protocolo quando encaminha e o botão "falar com atendente". As conversas ficam salvas **só nesta aba** (`sessionStorage`), listadas no menu em "Conversas nesta aba": voltam depois de recarregar, somem ao fechar a aba e cada uma expira 15 minutos depois da última mensagem. Só o texto já mascarado pelo servidor é salvo (o `[CPF]`, nunca o número digitado). O navegador guarda também a escolha de tema.

Pré-requisito: Node 22 ou mais novo. Com a API no ar (seção acima), em outro terminal:

```bash
cd web
npm ci --ignore-scripts
npm run dev
```

Abra `http://127.0.0.1:5173`. Em desenvolvimento, o Vite repassa `/chat`, `/handoff` e `/health` para a API, então ela continua sem CORS. Testes e tipos: `npm run check`.

## Modelo de dados

- **documents:** políticas da VaultPay, com categoria, vigência e hash do conteúdo.
- **chunks:** pedaços dos documentos com embedding (`vector(384)`) e índice HNSW.
- **conversations:** uma linha por pergunta e resposta, com as fontes usadas. Só guarda a pergunta **já mascarada** e não aceita UPDATE (log de auditoria).
- **escalations:** encaminhamentos para humano, com motivo e status.

Regras garantidas pelo próprio banco (constraints e triggers em PL/pgSQL):

- uma resposta marcada como `answered` precisa ter pelo menos uma fonte;
- `updated_at` e `resolved_at` são preenchidos automaticamente;
- embeddings com dimensão errada são rejeitados.

Schema completo em [`db/migrations/001_initial_schema.sql`](db/migrations/001_initial_schema.sql).

## Decisões

Cada decisão cara de desfazer tem um registro (contexto, alternativas, consequências) em [`docs/decisions/`](docs/decisions/):

- [0001](docs/decisions/0001-embeddings-e-chunking.md): modelo de embeddings e chunking por artigo.
- [0002](docs/decisions/0002-api-fastapi.md): API em FastAPI.
- [0003](docs/decisions/0003-interface-react.md): interface em React, Vite e TypeScript.
- [0004](docs/decisions/0004-busca-hibrida.md): busca híbrida.
- [0005](docs/decisions/0005-respostas-aprovadas.md): o modelo escolhe respostas aprovadas, não escreve.

## Segurança e LGPD

- Segredos só no arquivo de ambiente, que fica fora do Git; `gitleaks` roda no CI a cada PR.
- Banco e API escutam só em `127.0.0.1`.
- **Dados pessoais mascarados antes de chegar ao modelo e ao banco.** A pergunta é guardada já mascarada, e a tabela de conversas não aceita alteração (log de auditoria).
- Texto de usuário e de documento é **dado, nunca instrução**: o modelo só escolhe um id de uma lista fechada e o cliente nunca recebe texto escrito por ele. Testei uma tentativa de injeção de prompt à mão (foi encaminhada); uma suíte de ataques ainda não existe.
- Proteções na borda da API: tamanho da pergunta e do corpo, 10 perguntas por minuto por IP, uma pergunta por vez no modelo.
- Dependências com lockfile e hashes, auditadas no CI; ações do CI fixadas por SHA.
- Apenas dados fictícios em todo o projeto.

## Limitações e próximos passos

**Limitações (o que eu sei que não está bom):**

- Validado só no meu computador, com um modelo pequeno (4 bilhões de parâmetros), sem deploy e sem usuários reais.
- 11 respostas erradas em 100 perguntas ([detalhes](docs/avaliacao.md)): é melhor que o início (18), mas ainda não é um número para produção.
- Quando a pergunta contém a palavra "CPF", o modelo pode escolher a resposta sobre CPF mesmo que o assunto seja outro. A busca acha o artigo certo; o erro está na escolha. Uma correção por prompt foi tentada e não funcionou ([ADR 0005](docs/decisions/0005-respostas-aprovadas.md)); o tamanho do problema ainda não foi medido.
- As perguntas de avaliação foram sugeridas pela IA e conferidas por mim, não vieram de clientes reais: podem ter vícios que eu não percebi.
- Uma pergunta por mensagem: "qual o limite do Pix e o horário?" ainda não é separada em duas.
- O texto das respostas aprovadas foi revisado por mim; uma revisão independente ainda não aconteceu.

**Próximos passos:**

1. Perguntas com mais de um assunto na mesma mensagem, respondendo cada parte e encaminhando só o que não tem base.
2. Perguntas com dado pessoal no conjunto de avaliação (sugeridas pela IA e conferidas por mim) para medir o problema do CPF antes de corrigir.
3. Testar um modelo maior (custo: tempo de resposta) e uma suíte de ataques de injeção de prompt.
4. Análise dos encaminhamentos e demo com a aplicação inteira no Docker.

## Como usei IA neste projeto

Uso o Claude Code como mentor técnico e para escrever código, sempre sob a minha aprovação. A divisão do trabalho:

- **A IA** propõe alternativas com prós e contras, escreve código, testes e documentação, sugere as perguntas de avaliação, rascunha o gabarito e as respostas aprovadas, roda as medições e aponta o que deu errado.
- **Eu** defini o problema e o escopo; aprovei cada decisão de arquitetura antes do código (banco, busca híbrida, respostas aprovadas); **li e conferi as 100 perguntas de avaliação sugeridas pela IA**, ajustei palavras, reescrevi três e revisei o gabarito linha por linha; **revisei e aprovei, em blocos, as 71 respostas da biblioteca**; escolhi o caminho "o modelo escolhe, não escreve" depois de ver as alternativas; e decidi o que não adotar (prompts e rerankers medidos e descartados).
- **Como a gente confere:** testes, lint e `gitleaks` no CI; testes de mutação feitos à mão em partes críticas (sem ferramenta automática); uma revisão da API por outra instância do mesmo modelo, com contexto limpo (9 achados, todos corrigidos); e medição antes e depois de cada mudança, com a regra de nunca ajustar a prova ao resultado.

Nada neste repositório foi feito para impressionar: o que não funcionou (prompts v2 e v3, rerankers, a hipótese errada sobre o CPF) está registrado, com o motivo.

## Licença

[MIT](LICENSE).
