---
tags: [ "datapolirs", "balcao", "plano", "mvp", "pre-voo" ]
status: Rascunho
versao: 1.0.0
conferido_em: 2026-12-14
base_codigo: "origin/dev e4694e3"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Pré-voo do Balcão Inteligente: requisitos, pendências e MVP

> [!tldr] Resumo Executivo
> - **Achado:** o Balcão (v0.3.0) está pronto na `dev`, com 35 migrações e 19 commits à frente da `main`. Falta fechar a chave de CPF em HML/produção, o laudo N4 e três riscos abertos antes de qualquer dado real.
> - **Recomendação:** entregar um MVP com escopo mínimo, só com gabinete de teste, sem dado real. Os riscos R4 e R5 ficam como bloqueio de entrada de dado real.
> - **Ação concreta:** seguir as etapas da seção 4. Nenhuma delas faz merge para `hml`/`main`, tag ou deploy sem ordem nominal.

---

## 1. Requisitos do Balcão (conferidos no código da `dev`)

| # | Requisito | Onde está |
| :--- | :--- | :--- |
| RQ1 | Caixa de entrada com fila de triagem (PENDENTE, EFETIVADA, DESCARTADA) | `tb_balcao_entradas`, `balcao_caixa_service.py` |
| RQ2 | Triagem automática do texto, com extração de CPF por HMAC | `balcao_triagem_service.py` |
| RQ3 | Sugestão de duplicidade por similaridade de texto (trigram) | `tb_balcao_sugestoes`, `balcao_grafo_service.py` |
| RQ4 | Resolução com despacho e evidência anexada | `tb_balcao_resolucoes`, `balcao_resolucao_service.py` |
| RQ5 | Anexos com limite de tamanho e download auditado | `balcao_anexo_service.py`, `balcao_anexo_baixado` |
| RQ6 | Portal público de entrada, com token cifrado e limite de 5 por minuto por IP | `balcao_portal.py`, `PortaisAdminPanel.tsx` |
| RQ7 | Categorias e ponto focal por tenant | migração `z6d7e8f9a0b1` |
| RQ8 | IA opcional (provedor configurável; desligada por padrão) | `balcao_ia_service.py`, `balcao.ia.*` |
| RQ9 | Escrita restrita a papéis com permissão; super admin bloqueado | `balcao.py` (`PAPEIS_DE_ESCRITA`, `bloquear_super_admin`) |

Testes existentes cobrem fluxo, isolamento, portal, schema, limite e comutador de IA (`backend/tests/test_balcao_*.py`), além de e2e (`frontend/e2e/balcao.spec.ts`).

---

## 2. Pendências

| # | Pendência | Tipo | Bloqueia |
| :--- | :--- | :--- | :--- |
| P1 | Declarar `BALCAO_CPF_HMAC_KEY` no ambiente de HML e no de produção (o compose já exige a variável com `:?`) | Operação | Subir `v0.3.0` |
| P2 | Emitir laudo N4 antes do deploy: superfície pública nova (portal) e mudança de isolamento multi-tenant | Governança | Deploy na `main` |
| P3 | Promover `dev` → `hml`, validar no espelho local e abrir PR `hml` → `main` com `test-backend`, `test-frontend`, `e2e` e `ensaio-deploy` verdes no mesmo SHA | Entrega | Deploy |
| P4 | ~~Conferir que o valor fixo de CI para `BALCAO_CPF_HMAC_KEY` no workflow de produção não chega ao ambiente real~~ **Resolvido em dev (2026-12-14):** o valor fixo aparece só no `env` dos jobs de teste de `deploy-producao.yml` (linhas 98 e 204); o job de deploy não o define, e a produção lê `.env.prod` na VPS. | Segurança | — |
| P5 | R1: backup off-site. Código e teste prontos em dev; falta o operador configurar o destino e rodar o teste de restauração (`BACKUP_OFFSITE.md`) | Operação | Entrada de dado real |
| P6 | R2: isolamento multi-tenant só no código, sem RLS; cobrir com testes negativos (já há `test_balcao_isolamento.py`) | Risco aberto | Nada imediato |
| P7 | R4: fase Expand cifrada em dev. Falta o backfill em HML e produção e as fases Transition e Contract (`R4_CIFRA_CONTATOS_LIDERANCAS.md`) | Operação | Entrada de dado real |
| P8 | R5: rascunho pronto (`LGPD_LIDERANCAS_ENQUADRAMENTO.md`). Falta validação jurídica | Decisão jurídica | Entrada de dado real |
| P9 | Fim do regime de protótipo em 2027-01-22 (Regra 7.4.1) | Prazo | Deploy sem laudo N4 após a data |

> [!success] Divergência resolvida em 2026-12-14
> Antes, `ARQUITETURA_C4.md` dizia que a API não subia sem a chave, mas o código só registrava aviso e ignorava o CPF. Agora `backend/app/core/config.py` recusa a partida fora de `development` e `test` quando `BALCAO_CPF_HMAC_KEY` está vazia. Teste: `backend/tests/test_config_balcao_chave.py` (6 casos, com prova de mutação). Os composes de HML e produção já exigiam a variável com `:?`.

---

## 3. Escopo mínimo do MVP

**Dentro:** RQ1, RQ2, RQ4, RQ6 e RQ9, com gabinete de teste.
**Fora nesta entrega:** IA externa (RQ8 fica desligado com `BALCAO_IA_PROVIDER` vazio), dado real de liderança e backup automatizado.

---

## 4. Etapas ordenadas

1. **Ambiente:** declarar `BALCAO_CPF_HMAC_KEY` no `.env` de HML (P1) e confirmar que a API sobe.
2. **Testes:** rodar a suíte `test_balcao_*` e o e2e do Balcão na `dev`, sem alterar código sem necessidade.
3. **Fechar P4:** revisar a variável de CI e registrar a conclusão.
4. **Laudo N4 (P2):** escrever o laudo do portal público e do isolamento, com evidência dos testes negativos.
5. **Promoção:** `dev` → `hml`, validação manual do fluxo fim a fim no espelho local (P3).
6. **Gate da `main`:** PR `hml` → `main` só com ordem nominal do operador e checks verdes no mesmo SHA.
7. **Deploy:** `workflow_dispatch`, com snapshot pré-migração (ver `03_SUSTENTACAO/RUNBOOK_DEPLOY.md`).
8. **Pós-deploy:** atualizar `01_SISTEMA_HOJE/ESTADO_PRODUTO.md` e registrar no diário.

---

## 5. Critérios de pronto

- [x] Código: a API recusa subir fora de dev/test sem `BALCAO_CPF_HMAC_KEY` (teste `test_config_balcao_chave.py`, dev, dia 2026-12-14).
- [ ] `BALCAO_CPF_HMAC_KEY` declarada em HML e produção, sem valor exposto no repo (operador, P1).
- [ ] Suíte `test_balcao_*` e e2e verdes no mesmo SHA do PR para a `main`.
- [ ] Laudo N4 emitido e anexado ao handover.
- [ ] Teste negativo de isolamento entre tenants passando (P6).
- [ ] Portal público recusa excesso de chamadas com 429 e cai com 503 sem Redis.
- [ ] Nenhum dado pessoal real em produção até P5, P7 e P8 fecharem.
- [ ] `ESTADO_PRODUTO.md` atualizado com a versão publicada.

---

## 🔗 Conexões & Grafo

- [Estado do Produto](../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
- [Arquitetura C4](../01_SISTEMA_HOJE/ARQUITETURA_C4.md)
- [Runbook de deploy](../03_SUSTENTACAO/RUNBOOK_DEPLOY.md)
- [Índice de ADRs](../02_ADRS/00_INDICE_ADRS.md)
