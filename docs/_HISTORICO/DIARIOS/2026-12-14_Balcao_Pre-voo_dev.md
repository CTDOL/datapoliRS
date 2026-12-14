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

## Atualização da mesma sessão (pedido da coordenação)

- Adequação · Etapa 4 — R4 fase Expand: colunas cifradas, escrita dupla e leitura cifrada com volta ao claro (dev).
- Adequação · Etapa 5 — R1: backup off-site com conferência de tamanho e retenção, teste de restauração e workflow manual (dev).
- Adequação · Etapa 6 — R5: rascunho LGPD, dado sensível com consentimento específico (dev). Validação jurídica pendente.
- Testes novos sem banco: `test_contatos_cifrados.py` e `test_config_balcao_chave.py` (14 casos, com prova de mutação). Suíte de banco não rodou aqui.
