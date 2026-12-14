---
tags: [ "datapolirs", "controle-entrega", "estado-produto", "ssot" ]
status: Ativo
versao: 1.0.0
estado_ciclo: "E4"
ultima_atualizacao: 2026-12-14
fonte_historica: "Cofre: DATAPOLIRS/00_CONTROLE_ENTREGA_DATAPOLIRS.md (v1.6.3, congelado)"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Estado do Produto (Controle de Entrega vivo)

> [!important] Fonte da verdade
> Esta nota substitui `00_CONTROLE_ENTREGA_DATAPOLIRS.md` do Cofre como **fonte viva** do estágio de entrega. O arquivo do Cofre fica congelado em v1.6.3 (2026-11-14). Divergência entre os dois resolve-se a favor desta nota.

---

## 1. Estado atual (conferido em 2026-12-14)

| Campo | Valor | Evidência |
| :--- | :--- | :--- |
| **Estado do ciclo** | E4 · ONDA 2 lacrada em `dev` | `dev` @ `08008eb`, último run de CI em `dev` com `success` (2026-11-14) |
| **Produção** | `v0.2.2` | Release de 2026-10-25; `main` @ `39df1ef` (PR #37) |
| **Candidata** | `v0.3.0` (Balcão Inteligente) | `main..dev` = 14 commits; 35 migrações Alembic em `dev` |
| **Regime** | Protótipo (Regra 7.4.1), até 2027-01-22 | Só gabinete de teste; selo `PROTÓTIPO` na interface |
| **PRs abertos** | Nenhum antes desta emancipação | API do GitHub em 2026-12-14 |

---

## 2. Próximo movimento (aguarda ordem nominal do operador)

1. Declarar `BALCAO_CPF_HMAC_KEY` nos `.env` de HML e produção. No código, a API já recusa subir fora de dev/test sem a chave (validado em dev, 2026-12-14).
2. Promover `dev` → `hml` e validar no espelho local (`make hml-up`).
3. Abrir PR `hml` → `main` para a `v0.3.0` com `test-backend`, `test-frontend`, `e2e` e `ensaio-deploy` verdes no mesmo SHA.
4. A `v0.3.0` tem **gatilho N4** (superfície pública nova e mudança de isolamento multi-tenant). Emitir laudo antes do deploy, salvo dispensa expressa da Regra 7.4.1.
5. Deploy por `workflow_dispatch`, com snapshot pré-migração (ver [RUNBOOK_DEPLOY](../03_SUSTENTACAO/RUNBOOK_DEPLOY.md)).

---

## 3. Cargas eleitorais em produção (último registro: 2026-10-22)

| Carga | Produção | Ação pendente |
| :--- | :--- | :--- |
| Votação 2026 | Carregada | — |
| Comparecimento 2026 | Não carregado | Disparar em `/manutencao` |
| Pleito 2026 | Inativo | Ativar após o comparecimento |
| Votação 2022 | Bloqueada (carga falhou) | Decisão do operador |
| Comparecimento 2022 | Não carregado | Depende da decisão de 2022 |

> [!note] Não verificado em 2026-12-14
> Esta tabela vem do Controle de Entrega do Cofre. Conferir no painel `/manutencao` de produção antes de agir.

---

## 4. Riscos e dívidas abertas

| # | Risco / dívida | Origem | Bloqueia |
| :--- | :--- | :--- | :--- |
| R1 | ~~Sem backup off-site automatizado~~ Script e workflow manual prontos em dev (2026-12-14). Falta o operador configurar o destino e rodar o teste de restauração | ADR 029, `BACKUP_OFFSITE.md` | Entrada de dado real até o teste de restauração |
| R2 | Isolamento multi-tenant só no código, sem RLS; FKs sem `tenant_id` | Revisão 2026-10-24, achado M6 | Nada imediato; cobertura por testes negativos |
| R3 | Sessão sem revogação no servidor (JWT vale 1 h) | ADR 035 | — |
| R4 | Telefone e e-mail: fase Expand cifrada em dev (2026-12-14), backfill e Contract pendentes | DOC 003 §5, `R4_CIFRA_CONTATOS_LIDERANCAS.md` | Entrada de dado real até o backfill |
| R5 | Rascunho de enquadramento pronto (`LGPD_LIDERANCAS_ENQUADRAMENTO.md`); falta validação jurídica | DOC 003 §5 | Validação jurídica antes de dado real |
| R6 | Checks `e2e` e `ensaio-deploy` fora da proteção de branch da `main` (conferido em 2026-10-25) | DOC 005 §4.C | — |
| R7 | `backend/requirements.txt` sem teto de versão (quebrou o CI com FastAPI 0.162) | Diário 024 | — |
| R8 | ADR 044 (n8n) e ADR 045 (Resend) ainda `Proposto` | Índice de ADRs | — |
| R9 | Fim do Regime de Protótipo em 2027-01-22 | Regra 7.4.1 | Deploy sem laudo N4 após a data |
| R10 | ~~Drift: `make run` subia o uvicorn no host com `--host 0.0.0.0` (`Makefile:75`)~~ Corrigido em 2026-12-14 para `127.0.0.1` | PR #43 | — |

---

## 5. Histórico de transições

| Data | Evento |
| :--- | :--- |
| 2026-10-25 | `v0.2.2` em produção na VPS OCI |
| 2026-11-13 | Lacre ONDA 1 (baseline `v0.2.2`) |
| 2026-11-14 | Lacre ONDA 2 em `dev` @ `08008eb`, CI verde |
| 2026-12-14 | Emancipação: `docs/` vira SSoT viva; Cofre vira histórico somente leitura |
| 2026-12-14 | Pendências do Balcão tratadas em dev (`a0f7e0a`, `a2bc42c`); handover de encerramento em `ZONAS_DE_POUSO/OUTPUTs_CLAUDE/` |
