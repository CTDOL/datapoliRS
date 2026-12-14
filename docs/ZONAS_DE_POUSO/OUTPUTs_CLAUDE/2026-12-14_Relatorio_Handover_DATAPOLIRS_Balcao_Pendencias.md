---
tags: [ "datapolirs", "handover", "balcao" ]
status: Pendente de promoção
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Handover · Pendências do Balcão em dev · 2026-12-14

> [!tldr] Resumo Executivo
> - **Achado:** o código e a doc do Balcão estão alinhados na `dev`. Restam ações de operador (chaves reais, decisões de risco) e a execução da suíte na CI.
> - **Recomendação:** o operador segue a lista da seção 2 antes de qualquer dado real. Nada foi a `hml` ou `main`.
> - **Ação concreta:** ver a seção 2.

## 1. Feito na dev

| Item | Resultado | Onde |
| :--- | :--- | :--- |
| P4 (CI x produção) | Conferido: sem vazamento para o deploy | `PREVOO_BALCAO_MVP.md` |
| Divergência doc x código da chave | Código agora recusa partida fora de dev/test sem chave | `backend/app/core/config.py`, `backend/tests/test_config_balcao_chave.py` |
| Laudo N4 | Rascunho com evidência; parecer pendente | `docs/03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md` |
| Estado do produto | Item 1 atualizado | `docs/01_SISTEMA_HOJE/ESTADO_PRODUTO.md` |

## 2. Só o operador pode fazer

1. **Gerar e declarar a chave real (P1)** no `.env` de HML e no `.env.prod` da VPS: `openssl rand -hex 32`. Não colar a chave no chat nem no repo. Recomendação: fazer antes de qualquer subida da `v0.3.0`.
2. **Backup off-site (R1):** recomendação: aceitar o risco para o protótipo e bloquear só a entrada de dado real até existir backup externo.
3. **Telefone e e-mail em texto claro (R4):** recomendação: cifrar em migração própria (Expand → Transition → Contract) antes de qualquer dado real. Não foi feito nesta entrega.
4. **LGPD de lideranças (R5):** decisão jurídica com o jurídico. Recomendação: sem dado real até o parecer.
5. **Parecer do laudo N4 (P2):** só após a CI verde no SHA do PR. Assinar o laudo.

## 3. Não verificado

- Suíte `test_balcao_*` e e2e não rodaram aqui (PostGIS não carregou no Postgres local). A CI do PR é a evidência.

## 4. Riscos que continuam abertos

- R2 (isolamento sem RLS): coberto só por testes negativos.
- P9: regime de protótipo termina em 2027-01-22.

## 🔗 Conexões & Grafo
- [Pré-voo do Balcão](../../03_PLANOS/PREVOO_BALCAO_MVP.md)
- [Laudo N4](../../03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md)
- [Estado do Produto](../../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
