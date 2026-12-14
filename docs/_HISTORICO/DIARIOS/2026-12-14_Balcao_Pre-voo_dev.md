---
tags: [ "datapolirs", "diario", "balcao" ]
status: Ativo
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Diário · 2026-12-14 · Pendências do Balcão em dev

> [!tldr] Resumo
> - **Achado:** P4 fechado por leitura do CI; a API agora recusa subir sem `BALCAO_CPF_HMAC_KEY` fora de dev/test.
> - **Recomendação:** ver o handover para o que falta ao operador (P1, P2, P5, P7, P8).

- Adequação · Etapa 1 — P4 conferido: valor fixo de CI só nos jobs de teste de `deploy-producao.yml` (dev).
- Adequação · Etapa 2 — API recusa partida fora de dev/test sem `BALCAO_CPF_HMAC_KEY`, com teste e prova de mutação (dev).
- Adequação · Etapa 3 — Laudo N4 em rascunho, com evidência e parecer pendente (dev).
- Suíte `test_balcao_*` e e2e não executados aqui: PostGIS não carregou no Postgres local (dev).

## 🔗 Conexões & Grafo
- [Pré-voo do Balcão](../../03_PLANOS/PREVOO_BALCAO_MVP.md)
- [Laudo N4](../../03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md)
