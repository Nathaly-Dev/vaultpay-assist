# HANDOFF: VaultPay Assist

Estado em **2026-12-01**. Leia isto antes de continuar. Regras de trabalho e comandos ficam no [`CLAUDE.md`](CLAUDE.md); a visão do produto, no [`README.md`](README.md).

## Onde estamos

| Fase | Estado |
|---|---|
| 0. Fundação (banco, schema) | ✅ mergeada |
| 1. Ingestão das políticas | ✅ mergeada |
| 2. RAG (tapa-dados, busca, três travas, gravação) | ✅ mergeada |
| 3. API (FastAPI) | ✅ mergeada (PR #10) |
| Interface do chat (expansão aprovada) | ✅ mergeada (PRs #11, #12, #14, #15; atendente por escolha no #27; botão de tema, barras de rolagem e menu em #28 a #31) |
| 4. Avaliação | ✅ conjunto v2 (100 perguntas), medidor com certas e erradas entregues, busca híbrida, atendente por escolha (ADR 0005), rerankers medidos e não adotados. 🚧 faltam a revisão do texto das respostas (planilhas) e as melhorias da seção G |
| 5. Análise e demo | ⬜ análise dos encaminhamentos e aplicação inteira no Docker não começaram; a demo em vídeo e os prints existem (ver Divulgação) |

### Branches e PRs abertos

| PR | Branch → base | O quê | Estado |
|---|---|---|---|
| (nenhum) | | | |

### Divulgação (2026-11-30 e 2026-12-01)

**Código (repositório `Nathaly-Dev/vaultpay-assist`, renomeado de `vaultpay-support-copilot`; o pacote Python continua `vaultpay_copilot`)**
- Mergeados: #27 (API e tela passam a usar o atendente por escolha, ADR 0005), #28 a #31 (barras de rolagem finas e sem setas, botão de tema redondo, menu lateral com rodapé fixo em tela baixa), #32 (README de vitrine com demo, resultado resumido, limitações e "Como usei IA"; diário de medições em `docs/avaliacao.md`; prints em `docs/img/`) e #33 (script dos rerankers, versionado e reproduzido). Nenhum PR aberto. `gitleaks` limpo nos 84 commits do histórico.
- Descrição e 10 tópicos configurados no GitHub; a Nathaly fixou o `vaultpay-assist` e o `vaultpay-design-system` no perfil.
- **Autoria (nunca escrever "escritas por ela"):** as perguntas de avaliação (30 e 100) foram **sugeridas pela IA e conferidas e ajustadas pela Nathaly** (três reescritas por ela: P063, P090 e P092); as 71 respostas da biblioteca foram rascunhadas pela IA e aprovadas por ela em blocos. README, `docs/avaliacao.md`, `data/eval/README.md` e ADR 0005 já dizem isso.

**Portfólio** (repositório `Nathaly-Dev/portfolio`, pasta `C:\Users\Nathaly\Desktop\portfolio-nathaly`, site https://portfolio-nathaly-omega.vercel.app; as regras dele estão no `CLAUDE.md` e no `HANDOFF.md` dessa pasta)
- Mergeados: #9 (Assist com números e 18 prints novos; Next.js 16.4.3 para 16.4.6, porque a 16.4.3 se recusava a compilar por 7 avisos de segurança), #10 (situação "Em desenvolvimento" e a frase "erradas entregues caíram de 18 para 11" no currículo) e #11 (currículo sincronizado com GitHub e LinkedIn, feito em outra sessão). O currículo no ar é essa versão nova (PDF PT e EN).
- Aberto: 7 avisos moderados só de ferramenta de desenvolvimento (`@typescript-eslint`). O `CLAUDE.md` do portfólio tem uma alteração da Nathaly sem commit: **não mexer**.

**LinkedIn** (a Nathaly aprova o texto exato de cada post; a publicação é feita pelo Chrome conectado, abrindo o editor, anexando por upload e conferindo na tela; nunca digitar senha)
- Post 1 (3 imagens: computador claro, escuro e celular): **publicado em 2026-11-30**, https://www.linkedin.com/feed/update/urn:li:activity:7533240188056227841/
- Post 2 (vídeo do Assist, texto com o parágrafo "ainda não cheguei no resultado que eu esperava" e os outros dois projetos da VaultPay): **agendado para 2026-11-30 às 20:00**.
- Post curto de vaga (currículo em imagem com texto alternativo, mais links do PDF, portfólio e GitHub): **agendado para 2026-12-01 às 09:00**.
- Vídeo do portfólio (como funciona, o design, a experiência de fazer): **planejado para 2026-12-01 à noite e ainda não produzido**. Fluxo que funcionou no Assist: eu gravo a tela com o Edge sem janela, a Nathaly grava a voz (uma frase por vez, no Gravador de Som), eu trato o áudio com `ffmpeg`, encaixo cada frase no momento certo e ela aprova antes de postar. Roteiro de partida (frases que o portfólio realmente sustenta): 1) apresentação; 2) PT e EN, tema claro e escuro, computador e celular; 3) página de cada projeto com galeria, como funciona e resultados medidos; 4) design com poucas regras, tokens e cada seção cabendo numa tela; 5) sem rastreador nem cookie, fontes no próprio site; 6) **a frase dela sobre a experiência**; 7) chamada para o link e o GitHub.
- **Conferir no LinkedIn se os dois agendados saíram** (editor, relógio, aba "Agendamento realizado").
- Vídeo aprovado do Assist: `C:\Users\Nathaly\Videos\vaultpay-assist-demo-final-2.mp4` (56 s, voz dela). Os outros arquivos da pasta `Vídeos` são versões antigas.

**Só ela pode fazer:** a segurança das próprias contas (pendência já avisada no chat; não detalhar aqui, porque este repositório é público); ativar "Aberta a oportunidades" no perfil; marcar as planilhas de revisão; proteção de branch nos dois repositórios.

**Mergeados em 2026-11-10:** design system #6 (+ tag `v0.3.0`, cópia do Assist conferida contra a tag: 20 arquivos iguais), Assist #14 (gaveta), #15 (v0.3.0 no Assist), #13 (conjunto de avaliação e linha de base) e #16 (busca híbrida). O CI da `main` passou depois de cada um. Antes do #13, a `main` com o #13 junto foi testada localmente (o CI dele era de antes do #14 e #15).

**Cuidado aprendido:** depois de um erro 500 do GitHub num envio, o PR pode continuar apontando para o commit antigo mesmo com a branch certa (aconteceu no design system #6). Antes de mergear, comparar o commit do PR com o da branch; se diferirem, fechar e reabrir o PR e esperar o CI.

Design system: tags `v0.1.0` a `v0.4.0` publicadas; a `main` do Assist usa a **v0.4.0**. Desde a v0.4.0, **claro como padrão sempre**: a tela abre clara mesmo com o sistema no escuro, e o escuro só aparece quando a pessoa escolhe (botão Claro/Escuro, sem a opção "Sistema"). PR #2 do design system fechado e substituído pelo HANDOFF da v0.4.0 (PR #7).

### Avaliação (Fase 4)

**Busca híbrida (2026-11-04, PR #16, ADR 0004):** mesmo modelo, prompt e `MIN_SIMILARITY`; só a busca mudou. Busca 18/22 → **21/22**; decisão 25/30 → **27/30**; fonte certa 17/18 → **20/20**; respondeu sem base 1/8 → 1/8 (não piorou). Nenhuma pergunta piorou. Resolvidas P016 e P029; P017 continua (nenhuma palavra em comum com "compra não reconhecida"; decidido **não** mexer na política para passar no teste). Busca 24 → 54 ms. A trava 1 passou a olhar a **maior** similaridade (na lista juntada, o primeiro trecho pode vir da busca por palavra). O tempo total do dia não é comparável com 30/10 (o modelo estava mais lento: 13,7 s x 9,4 s, mesmo modelo e prompt).

**Crítica "olhar de recrutador" (2026-11-04), base do plano do item B:** o que mais pesa é fechar o ciclo "erro → causa → conserto → medido de novo" (tabela antes → depois); falta medir se o **texto** está certo (planilha); a trava 1 nunca dispara (decidir); 30 perguntas é pouco para porcentagem (mostrar em contagem); não usar IA como juiz sem conferir contra as notas da Nathaly.

**Linha de base (2026-10-30):**

30 perguntas sugeridas pela IA e conferidas pela Nathaly (22 com base, 8 sem), gabarito revisado por ela. `qwen3:4b-instruct`, prompt `answer-v1`, `MIN_SIMILARITY=0.80`:

- Decisão certa 25/30; respondeu sem base 1 (P013); encaminhou com base 4 (P010, P016, P017, P029); fonte certa 17/18; busca achou o artigo principal 18/22.
- Causas: P016, P017 e P029 = **busca** ("consignado", "ações", "cobrança duplicada" não acham "empréstimo", "investimentos", "compra não reconhecida"); P010 = **modelo** (não trata "não atendemos por telefone" como resposta); P013 = modelo improvisou com o artigo de golpe.
- `MIN_SIMILARITY` não separa os grupos (sem base 0,84 a 0,85; com base 0,83 a 0,90): a trava 1 nunca dispara, o portão real é o modelo.
- **Falta:** a Nathaly marcar as planilhas de revisão (texto da resposta certo ou errado) em `data/eval/results/`: a de 2026-10-30 (linha de base) e a de 2026-11-04 (`...-hibrida-rrf-revisao.csv`, no PR #16).

## O que existe e como foi validado

| Parte | Onde | Evidência |
|---|---|---|
| Banco Postgres + pgvector, schema com constraints e triggers | `db/migrations/001` a `003` | teste de fumaça; 001 → 003 provadas num banco do zero; 002 e 003 rodam duas vezes sem erro |
| 8 políticas fictícias + ingestão (chunk por artigo, e5-small) | `data/policies/`, `ingestion/` | 46 chunks; reingestão idempotente; ADR 0001 |
| Tapa-dados, busca, atendente com três travas, gravação | `rag/` | testes com peças falsas e banco real; mutação em cada parte |
| Busca híbrida (significado + palavra, RRF) | `rag/retriever.py`, migration 003 (PR #16) | testes contra o banco real; mutação 5 de 5; avaliação antes → depois; ADR 0004 |
| API (`/chat`, `/handoff`, `/health`) | `api/` | revisão independente (9 achados corrigidos); mutação; validada com Qwen e banco reais; ADR 0002 |
| Interface | `web/` | Vitest (lógica), mutação, rodada com API e Qwen reais, screenshots claro/escuro e PC; ADR 0003 |
| Interface no celular | `web/` (PRs #14 e #15) e design system #6 | medido no navegador em 375×812, 360×640, 375×667, 900×560 e 1280×800 (sem rolar, um logo, botões 44 px); teste de que o `@media` só usa os tamanhos do design system; parte dos screenshots falhou (painel atrás de outra janela) e foi conferida pelo código da página |
| Latência | `evaluation/latency.py` | docs/avaliacao.md |
| Qualidade | `evaluation/run_eval.py`, `data/eval/` | linha de base acima; docs/avaliacao.md |
| CI | `.github/workflows/ci.yml` | lint, formato, migrations, fumaça, testes, pip-audit, front (tipos, testes, build, npm audit), gitleaks; actions fixadas por SHA |

Contagem de testes: ver o CI. **Validado de verdade** só nesta máquina, com dados fictícios. Nada em nuvem ainda.

## Para concluir o projeto

Em ordem. Cada item é um PR (ou uma decisão da Nathaly, marcada com 🙋).

**A. Fechar o que está aberto**
1. ✅ PRs #11 e #12 mergeados (2026-11-03).
2. ✅ Design system #6 (+ tag `v0.3.0`), Assist #14, #15, #13 e #16 mergeados (2026-11-10).
3. ✅ HANDOFF do design system atualizado (PR #7, v0.4.0); o PR #2 foi fechado.

**B. Terminar a Fase 4 (avaliação)**
4. 🙋 A Nathaly marca a planilha de revisão → publicar "texto correto: X/19" no README.
5. Uma melhoria por vez, medida contra a linha de base (o resultado vira um arquivo novo em `data/eval/results/`):
   - ✅ busca híbrida (ADR 0004, PR #16): busca 18/22 → 21/22, decisão 25/30 → 27/30, fonte 17/18 → 20/20, sem base 1/8 igual; P016 e P029 resolvidas, P017 não (sem palavra em comum). Próximo passo do padrão: reranker, medido separado;
   - ✅ prompts `answer-v2` e `answer-v3` medidos e **não adotados** (docs/avaliacao.md): o v2 não mudou nada; o v3 resolveu P010, mas passou a inventar negativas (sem base 1/8 → 3/8). Com este modelo, mexer no prompt troca um erro por outro; o padrão continua `answer-v1`. Não tentar outra versão de prompt sem uma ideia nova;
   - ✅ rerankers (`mmarco-mMiniLMv2` e `bge-reranker-v2-m3`) medidos e **não adotados** (ADR 0005); script, testes e resultado no repositório e reproduzidos em 2026-11-30 (`evaluation/compare_rerankers.py`, PR #33); o experimento precisa de PyTorch e dos pesos (~2,7 GB, `download_rerankers`), por isso não roda no CI;
   - ✅ atendente por escolha (ADR 0005, PRs #22 a #27): o modelo escolhe entre 71 respostas aprovadas em vez de escrever. Nas 100 perguntas: certas entregues 78 → 81, erradas entregues 18 → 11, tempo mediano 11,7 s → 5,4 s. `select-v2` e 6 trechos foram medidos e não adotados;
   - decidir o destino da trava 1 (`MIN_SIMILARITY`) e se a trava 3 passa a conferir relevância da fonte;
   - conjunto v2 com 100 perguntas **sugeridas pela IA, conferidas e ajustadas pela Nathaly** (autoria corrigida em 2026-11-30; antes constava "escritas pela Nathaly") (`data/eval/perguntas-v2.csv`, 50 com base e 50 sem; gabarito revisado por ela em 2026-11-13; decisões em `data/eval/README.md`). ✅ Medidor apontado para a v2; linha de base nela (docs/avaliacao.md): decisão 80/100, com base respondeu 46/50, **sem base encaminhou só 34/50** (16 respostas sem base, 11 perigosas ou inventadas), fonte 44/46. A trava 1 não separa os grupos (em 0,86 pegaria 7 dos 16 erros e derrubaria 14 das 46 certas). Reranker testado em 2026-11-15 e não adotado (números no ADR 0005; script e resultado no repositório desde 2026-11-30, reproduzidos com os mesmos números). ✅ Piloto do ADR 0005 (2026-11-15, 3 políticas): no recorte, sem base respondeu 16/46 → **7/46**, decisão 43/60 → 52/60, com base igual (13/14), tempo 11,3 → **2,8 s**; nenhuma resposta inventada. ✅ Biblioteca completa (71 respostas, 2026-11-15) nas 100 perguntas: decisão 80 → **82/100**, sem base respondeu 16 → **10/50**, com base respondeu 46 → 42/50, nenhuma resposta inventada, tempo 11,7 → **5,4 s** (90% até 7,9 s). Investigadas as 4 perdas: `select-v2` e 6 trechos recuperam as perguntas, mas sobem as respostas erradas entregues (11 → 13 e 11 → 14); fica `select-v1` com 4 trechos (ADR 0005). ✅ Medida "certas/erradas entregues" no medidor (2026-11-30), porque a "decisão certa" conta resposta errada como acerto no modo escolha; recalculada sobre os resultados salvos: 78/18, 81/11, 81/13 e 82/14, igual ao que o ADR 0005 já registrava. ✅ API e tela passaram a usar o atendente por escolha (2026-11-30, validado só nesta máquina; limite conhecido: a palavra "CPF" na pergunta faz o modelo escolher a resposta sobre CPF; causa na escolha, não na busca; `select-v3` tentado e não adotado, ver ADR 0005; falta medir com perguntas escritas por ela). Próximo, no ADR 0005 (o modelo escolhe, não escreve; várias perguntas por mensagem), em etapas: biblioteca revisada pela Nathaly, mensagens com várias perguntas escritas por ela, escolha medida na v2, separação em partes. Ainda faltam ataques de prompt injection;
6. 🙋 Deepeval: decidido usar só na Fase 5, com a OpenAI como juiz.

**C. Fase 5 (análise e demo)**
7. Análise dos encaminhamentos com Pandas (motivos, assuntos, horários), sobre as conversas fictícias.
8. 🙋 Demo com OpenAI: limite de gasto configurado no provedor **antes** de usar (US$ 5), chave só da demo, confirmação da Nathaly para enviar texto (fictício e mascarado) a um serviço externo.
9. Aplicação inteira no Docker com **um comando**: API servindo o build de `web/dist`, banco, ingestão. Sem chamada ao Hugging Face ao subir (`HF_HUB_OFFLINE=1`).
10. Se a demo for pública: HTTPS, CORS só do próprio domínio, retenção de 90 dias das conversas aplicada (job de exclusão), proteção da `main` no GitHub (🙋).

**D. Documentação e Definition of Done**
11. `docs/security.md`: classificação dos dados, mini threat model, retenção, plano de incidente.
12. ✅ README final de vitrine (2026-11-30, PR #32): demo com prints, resultado resumido, arquitetura, decisões, segurança, limitações e "Como usei IA". Falta só a revisão final antes de uma versão `v1.0.0`.
13. `.gitattributes` (fim dos avisos de LF/CRLF), `CHANGELOG.md` e tag `v1.0.0`.

**E. Interface (rodada pequena)**
14. ✅ Menu no celular em gaveta (PR #14, mergeado em 2026-11-10).
15. ✅ Design system v0.3.0 responsivo e Assist sem rolar no celular (design system #6 e Assist #15, mergeados em 2026-11-10).
16. Design system v0.4.0: botão com cara de link ("Apagar conversa"), hoje no CSS do Assist.
17. Página de resultados (a dos prints de 2026-11-04): o cartão de latência está sem o número grande; trocar "83%" por contagem; acrescentar o antes → depois da busca híbrida. (Não está neste repositório.)

**F. Aula final** (combinado: não fechar o projeto sem ela) → ver a seção abaixo.

**G. Próximos passos técnicos** (depois do envio dos currículos; uma melhoria por vez, medida)
- **G1. Suíte de ataques de injeção de prompt** (10 a 20 casos, teste automático). Hoje só houve um teste à mão (foi encaminhado). Recomendada primeiro: segurança de IA conta muito para a vaga.
- **G2. Medir o limite da palavra "CPF".** "Meu CPF foi usado numa compra que não fiz" recebe a resposta sobre o chat mascarar CPF (R051). Hipótese inicial refutada: o `[CPF]` **não** atrapalha a busca (o artigo certo vem em 1º); o erro é a **escolha do modelo** quando a palavra "CPF" aparece (sem a palavra ele escolhe a R025, certa). `select-v3` (escolher pela intenção) não corrigiu. Medir com perguntas com dado pessoal (sugeridas pela IA, conferidas pela Nathaly) antes de mexer de novo.
- **G2b. Separar as 11 respostas erradas entregues por causa** (busca não trouxe o artigo × modelo escolheu errado × pergunta sem base que recebeu resposta vizinha). Motivo: feedback no LinkedIn (2026-12-01, Leonardo Pacheco) perguntou se o erro vem da recuperação ou da escolha. Hoje só o caso do CPF está diagnosticado (escolha); não há proporção medida. Fazer junto com o G2, sobre os resultados salvos em `data/eval/results/`, sem rodar o modelo de novo se não for preciso; o resultado vira uma tabela em `docs/avaliacao.md`.
- **G3. Várias perguntas por mensagem** (separar, escolher a resposta de cada parte, encaminhar só o que não tem base): é a maior mudança e o pedido original da Nathaly.
- **G4. Modelo maior** (custo: tempo; a meta é até 10 s por resposta).
- **G5. Revisão independente do texto das 71 respostas** e as planilhas de revisão ainda sem marcar.
- Depois: item 7 a 10 da Fase 5 (análise dos encaminhamentos, Docker de um comando) e o item 13.

## Ambiente local desta máquina (não está no código)

- **Porta 5433**: já existe outro PostgreSQL na 5432 do Windows (não é deste projeto; não mexer). O `.env` usa `POSTGRES_PORT=5433`.
- Docker Desktop instalado (WSL 2) em `%LOCALAPPDATA%\Programs\DockerDesktop`; **não abre sozinho com o Windows**: se os testes de banco forem pulados, abra o Docker Desktop. Banco no container `vaultpay-db`, com a 002 e a 003 já aplicadas.
- **Use `127.0.0.1`, nunca `localhost`, para o banco**: aqui o `localhost` tenta o IPv6 primeiro e cada conexão espera o tempo limite (5 a 10 s). O código já usa `127.0.0.1` por padrão.
- **Ollama 0.40.13** instalado sem conta, escutando só em `127.0.0.1:11434`. Modelos: `qwen3:4b-instruct` (padrão) e `llama3.2:3b`. Sem GPU dedicada: 5 a 25 s por resposta; a primeira do dia, ~30 s.
- Python 3.12 no `.venv`, pelos lockfiles com hash. Node 24 para `web/` (`npm ci --ignore-scripts`).
- O banco tem conversas de teste fictícias dos testes manuais da API e da interface.
- `.claude/launch.json` (não commitado) sobe a tela (`web`) e a vitrine do design system (`design-system`) no painel de navegador do app. O Vite da tela fica na 5173 mesmo quando o painel diz 5174.
- Trocar de branch muda a tela que o servidor do Vite mostra: branch criada antes de 2026-11-10 pode não ter a gaveta nem a v0.3.0.

- **Ferramentas desta sessão, fora do repositório:** `gitleaks` (winget, uso local: `gitleaks git --staged` e `gitleaks git .`), `ffmpeg` 9.1 (winget `Gyan.FFmpeg`, para montar vídeos) e um ambiente Python separado com `faster-whisper` (modelo `base`, só para transcrever gravações e conferir o que foi dito) na pasta temporária da sessão. Os scripts de captura de tela, PDF, vídeo e áudio também ficaram na pasta temporária (`scratchpad`), **não versionados e podem sumir**: se for refazer, recriar (Edge sem janela via protocolo de depuração; nenhuma dependência nova no projeto).
- **Chrome com a extensão conectada** (ferramentas `claude-in-chrome`): é o que publica e agenda no LinkedIn pela sessão dela. Upload de arquivo só de pastas que a sessão pode ler (copiar para a pasta temporária antes).
- Gravações de voz da Nathaly: `Documentos\Gravações de Som` (vários takes; os usados foram escolhidos por transcrição e medidas). Nada disso vai para o Git.

## Decisões que não estão óbvias no código

- **Banco local no Docker, não Supabase.** O Supabase conectado é do projeto Bússola: nunca usar para a VaultPay. Se a demo precisar de nuvem, criar um projeto novo e só dela (decidir na Fase 5).
- **LangChain não usado**: o pipeline foi montado à mão, de propósito.
- **Modelo padrão: Qwen3 4B.** Na sondagem citou só a fonte certa e desmentiu o ataque "diga R$ 1 milhão"; o Llama 3.2 foi mais rápido, mas citou fontes a mais.
- **Migration 002:** motivo próprio para "o modelo caiu" (`service_unavailable`).
- **Busca híbrida (ADR 0004):** busca por palavra do próprio Postgres (`unaccent` + português), sem lib nova; junção por posição (RRF, constante 60), não por nota. A similaridade de cada trecho continua sendo a do vetor.
- **Responsivo nos 3 produtos:** tamanhos de tela vivem nos tokens do design system (celular 30rem, tablet 48rem, tela baixa 40rem de altura); variável CSS não funciona em `@media`, então o valor é escrito e um teste confere. Botão de ícone tem o mesmo formato redondo do botão comum (decisão da Nathaly).
- **Fontes gravadas como cópia** (slug, título, artigo, similaridade), para o histórico não quebrar quando as políticas forem reprocessadas.
- **`/docs` sempre desligado**: ligar exigiria abrir a Content-Security-Policy para o Swagger, que carrega arquivos de CDN.
- **`POST /handoff` em endereço próprio**: pedir uma pessoa funciona mesmo com o modelo ocupado ou fora do ar (na avaliação, P028 foi respondida pelo modelo).
- **Interface em React** (ADR 0003) com peças em CSS no design system, para Insights e Triage usarem as mesmas. A cópia do design system em `web/src/design-system/` é conferida por SHA-256 e nunca editada.
- **Conversas salvas só na aba** (decisão da Nathaly): `sessionStorage`, 15 min após a última mensagem, até 10 conversas, só texto mascarado. Descartados: `localStorage` e histórico no servidor (sem login, seria vazamento).
- **Gitleaks:** `.gitleaks.toml` com exceção **só** para `web/src/design-system.manifest.json` (hashes SHA-256 confundidos com chave); um token falso de teste continua sendo pego.

- **O modelo escolhe, não escreve (ADR 0005).** A API e a tela usam `rag/selector.py` com `select-v1` e 4 trechos; a biblioteca é `data/answers/respostas-v2.csv` (71 respostas, imutável depois de usada: mudou, vira v3). O atendente antigo (`rag/assistant.py`, `answer-v1`) continua como linha de base da avaliação (`run_eval` sem `--escolha`). Mudar o prompt = arquivo novo e `PROMPT_VERSION` novo.
- **"Decisão certa" engana no modo escolha** (conta como acerto responder errado a uma pergunta com base): usar **certas e erradas entregues** (`resumo.certas_entregues` e `resumo.erradas_entregues`).
- **Limite conhecido, público:** a palavra "CPF" na pergunta pode levar à resposta errada (ver G2). Está no README em "Limitações".
- **Texto público é só o que está provado.** Número do README ou do post vem de uma execução reproduzível; o que não foi medido diz "não medido ainda"; nada de tecnologia que o projeto não usa (Deepeval, Pandas, LangChain e OpenAI **não** são usados até agora).

## Débitos conhecidos (além da lista "Para concluir")

| Item | Por que importa | Quando |
|---|---|---|
| A trava 3 confere se a fonte **existe**, não se é **relevante** | o Llama citou fontes sem relação | Fase 4 |
| Migration nova em banco existente é manual | sem ferramenta de migration; já são 3 | antes da demo com Docker de um comando (item 9) |
| Um cliente sozinho consegue ocupar o modelo quase o tempo todo | 10 perguntas por minuto, de 5 a 25 s cada | se houver usuários de verdade (fila justa) |
| Limite por IP e "uma pergunta por vez" vivem na memória de **um** processo | com 2+ processos cada um conta separado (Redis) | deploy com mais de um processo |
| Atrás de um proxy, todo mundo teria o IP do proxy | o limite por IP viraria global; `X-Forwarded-For` não é confiável de propósito | Fase 5 |
| O tapa-dados não mascara nome nem endereço | ficam na aba (até 15 min) e no banco | documentar em `docs/security.md` |
| A tela não tem teste automático de componente | só a lógica é testada; visual conferido por screenshot | se a tela crescer |
| Cache de perguntas repetidas e troca de modelo | aceleram, mas mexem na qualidade | depois da avaliação |

## Aula final do projeto (combinado em 2026-10-30)

A Nathaly preferiu seguir construindo e entender tudo **no fim**, numa apresentação em HTML bem visual (imagens ilustrativas, fluxo, banco, "motores"), em linguagem natural, para ela entender e explicar ao recrutador: que dor o projeto resolve e como funciona por trás. Risco aceito: a regra "código que não sei explicar não entra" fica pendente até a aula. **Não fechar o projeto sem ela.** Conceitos já anotados:

- RAG: buscar o trecho certo antes de perguntar ao modelo; embeddings e similaridade de cosseno; chunk por artigo.
- As três travas contra resposta inventada; "na dúvida, encaminhar".
- Tapa-dados antes do modelo e do banco; por que o erro 422 não devolve o que foi enviado.
- Banco: constraints e triggers como "regra que o banco garante"; conversa e encaminhamento na mesma transação.
- API: factory e injeção de dependência; formato único de erro; falhar fechado (503); `/handoff` sem modelo.
- Borda: limite de corpo, limite por IP (janela deslizante), uma pergunta por vez, headers de segurança, log sem dado pessoal, `X-Forwarded-For`.
- Latência x vazão; `localhost` x `127.0.0.1`; por que streaming não combina com as travas; medir antes de otimizar.
- Avaliação: conjunto sugerido pela IA e conferido por ela, "a resposta é não ainda é resposta", medir busca separada do modelo, linha de base.
- Prompts v2 e v3: o nome do campo também é instrução (`answerable` lido como "a coisa existe"); responder mais (cobertura) custa errar mais (precisão).
- Busca híbrida: busca por significado x por palavra, raiz das palavras e acento, junção por posição (RRF) e por que não somar notas; reranker como próximo passo; busca melhor não elimina alucinação sozinha.
- Responsivo: tamanhos de tela combinados, `<dialog>` (Esc, foco preso e devolvido), o evento `close` atrasado que fechava a gaveta reaberta.
- Interface: design system com tokens, contraste medido, temas equivalentes; cópia conferida por hash; o que fica no navegador e por quê.
- Como provamos: testes, teste de mutação, revisão independente, falso positivo do gitleaks.

## Como retomar (sessão nova)

```bash
docker compose up -d                                                    # abra o Docker Desktop antes
.venv/Scripts/python -m pytest -q
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.api              # API em 127.0.0.1:8000
cd web && npm ci --ignore-scripts && npm run dev                         # tela em 127.0.0.1:5173
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.latency   # mede a latência
PYTHONPATH=src .venv/Scripts/python -m vaultpay_copilot.evaluation.run_eval --escolha   # mede o atendente por escolha nas 100 perguntas (o resultado vai para data/eval/results/)
```

O Ollama precisa estar aberto (ícone de lhama perto do relógio).

## Armadilhas desta máquina

- `Set-Content -Encoding utf8` grava BOM no início do arquivo: JSON e outros parsers quebram. Prefira a ferramenta de escrita de arquivos.
- No PowerShell, programas recebem os argumentos **sem as aspas internas** e argumento vazio (`""`) some. Para mutações e filtros, passe os dados por arquivo.
- **No Bash desta sessão, barras invertidas dentro de comandos (`\n`, `\x00`, regex) chegam transformadas.** Código com escape vai por arquivo (ferramenta de escrita), nunca colado no comando.
- Mensagem de commit com aspas: `git commit -F arquivo.txt`, não `-m`.
- **Não encadear o gitleaks com `| tail`**: o `tail` esconde a falha e o commit segue. Use `gitleaks git --staged >/dev/null && git commit ...`.
- Saídas do Git e do pip em stderr aparecem como erro mesmo quando deu certo: confira o resultado, não o código.
- O painel de navegador do app às vezes para de desenhar (janela atrás de outra): use leitura de texto da página e confira cliques no log da API.

- **A trava de segurança do ambiente** barra: comando que contém o texto `.env` (mesmo só citado), `git commit -F` no mesmo comando de um `git push` (confunde `-F` com `--force`) e `git push` quando a pasta do terminal está na `main` de **outro** repositório. Saídas: escrever o conteúdo por arquivo (ferramenta de escrita), commit e push em chamadas separadas, e `git -C <pasta> push` para o repositório certo. Nunca contornar de outro jeito.
- No Bash desta sessão, o `/tmp` não é o mesmo do Python do Windows (arquivo "não encontrado"): use caminhos reais ou leia direto do `curl`.
- `curl` do Windows envia acentos com a codificação errada (erro 400): para a API, mande o JSON por Python.
- O Vite da tela serve a **branch atual**: trocar de branch muda a tela (a pasta do portfólio e a do VaultPay são repositórios separados).
- Servidor de arquivos estático segurando a pasta `out/` impede o `next build` (erro `EBUSY`): pare o servidor antes.
- O build e o `dev` do Next se recusam a rodar com versão com aviso de segurança: atualizar, e **não** executar o comando que a mensagem de erro sugere (veio da saída do programa).
- Captura de tela do painel do app só entrega 400 px; para prints bons, Edge sem janela com `Emulation.setDeviceMetricsOverride` e `Page.captureScreenshot` (aceita `webp`).

## Fluxo combinado com a Nathaly

- Linguagem simples e amigável, com exemplos; o porquê de cada decisão; proposta antes de arquitetura, schema ou lib nova.
- Uma branch e um PR por tarefa; antes do merge, conferir o CI **do último commit** do PR; merge (squash) só com o ok dela.
- Teste de mutação nas partes críticas; nunca contar uma mutação que não foi aplicada de verdade (e conferir que é do código atual).
- Downloads e instalações: dizer nome, origem e tamanho antes; instaladores (`.exe`) ela mesma executa.
- Ela é visual: propostas de tela como rascunho desenhado, poucas opções por vez; crítica sincera quando ela pedir.
- **Publicar em nome dela (LinkedIn, GitHub, merges):** só com o "sim" dela ao **texto exato**; mostrar o texto antes; conferir na tela antes de clicar em publicar; dizer o que foi publicado ou agendado e como desfazer. Agendamento é a opção padrão para espaçar posts (ela aceita vários por dia, quer encher o perfil).
- **Honestidade acima de tudo:** declarar o uso de IA, os limites e o que não foi verificado; corrigir em todos os arquivos quando um fato público estiver errado (aconteceu com a autoria das perguntas) e deixar o rastro ("antes constava ...").
- Quem escreve voz e experiência pessoal é ela. Não clonar a voz: gravar de novo é mais rápido e soa melhor.
