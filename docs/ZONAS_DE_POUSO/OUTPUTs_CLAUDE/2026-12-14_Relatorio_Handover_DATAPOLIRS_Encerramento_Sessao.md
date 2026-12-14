---
tags: [ "datapolirs", "handover", "encerramento", "balcao" ]
status: Pendente de promoção
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Handover · Encerramento da sessão · 2026-12-14

> [!tldr] Resumo Executivo
> - **Achado:** o `docs/` virou a SSoT do datapoliRS, o modo ágil está registrado e as pendências do Balcão (P4, R1, R4, R5) têm código ou rascunho na `dev`.
> - **Recomendação:** nenhum dado real de liderança antes do backfill, do teste de restauração e da validação jurídica.
> - **Ação concreta:** ver a seção 3. Nada foi a `hml` nem à `main`.

## 1. O que foi feito hoje

| Frente | Resultado | Commit / PR |
| :--- | :--- | :--- |
| Emancipação do Cofre | `docs/` como SSoT viva, índice e Cofre só leitura | PR #43 (mesclado na `dev`), `0e5e89c` |
| Modo ágil | Convenção de comunicação em `docs/00_CONVENCAO_COMUNICACAO.md` | PR #44 (mesclado), `9592ad7` |
| Pré-voo do Balcão | Requisitos, pendências e etapas | `0fb0ef0` |
| P4 e chave do CPF | P4 fechado; API recusa subir fora de dev/test sem `BALCAO_CPF_HMAC_KEY` | `a0f7e0a` |
| R4 (Expand) | Contatos de lideranças cifrados em dev; backfill pronto | `a2bc42c` |
| R1 | Backup off-site, teste de restauração e workflow manual prontos | `a2bc42c` |
| R5 | Rascunho LGPD (dado sensível, consentimento específico) | `a2bc42c` |
| Laudo N4 | Rascunho; parecer pendente | `a0f7e0a` |

Etapas registradas no diário: `docs/_HISTORICO/DIARIOS/2026-12-14_Balcao_Pre-voo_dev.md` (Etapas 1 a 6).

## 2. Estado da `dev`

- HEAD: `a2bc42c`, à frente de `main` e `hml` pelos commits do Balcão.
- Testes novos sem banco passam: 14 casos, com prova de mutação em validator e leitura cifrada.
- **Não verificado:** a suíte `test_balcao_*`, o e2e e a suíte de lideranças não rodaram aqui (PostGIS não carregou no Postgres local). A CI da `dev` é a evidência.
- Sem merge para `hml`/`main`, sem tag, sem deploy, sem escrita no Cofre.

## 3. Só o Jonas pode fazer

1. **Chaves:** gerar `BALCAO_CPF_HMAC_KEY` e `CONTATOS_CHAVE_CIFRA` e pôr nos `.env` de HML e no `.env.prod` da VPS. Guardar cópia offline.
2. **Backup na VPS:** configurar `rclone` e `.backup.env`, rodar o workflow manual e fazer o teste de restauração (`03_SUSTENTACAO/BACKUP_OFFSITE.md`).
3. **Backfill:** rodar `python -m scripts.cifrar_contatos_liderancas --dry-run` e depois sem a flag, em HML primeiro.
4. **LGPD:** levar `03_PLANOS/LGPD_LIDERANCAS_ENQUADRAMENTO.md` ao jurídico. Sem dado real até a resposta.
5. **Laudo N4:** assinar só com a CI verde no SHA do PR.

## 4. Próximos passos da IA (dev)

- Fase Transition do R4: exportação lendo a forma cifrada.
- Fase Contract do R4: só após dois deploys estáveis e backup testado, com ordem nominal.

## 🔗 Conexões & Grafo
- [Pré-voo do Balcão](../../03_PLANOS/PREVOO_BALCAO_MVP.md)
- [Laudo N4](../../03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md)
- [Cifra de contatos (R4)](../../03_PLANOS/R4_CIFRA_CONTATOS_LIDERANCAS.md)
- [Backup off-site (R1)](../../03_SUSTENTACAO/BACKUP_OFFSITE.md)
- [LGPD (R5)](../../03_PLANOS/LGPD_LIDERANCAS_ENQUADRAMENTO.md)
- [Estado do Produto](../../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
