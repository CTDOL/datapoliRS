---
tags: [ "datapolirs", "contratos", "openapi" ]
status: Ativo
versao: 1.0.0
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Contratos gerados do código

> [!tldr] Resumo Executivo
> - Esta pasta guarda só contratos **gerados** a partir do código. Ninguém edita à mão.
> - Ainda não há contrato gerado. Os comandos abaixo produzem cada um, com as variáveis do `.env` exportadas (a API valida `SECRET_KEY` e `BALCAO_CPF_HMAC_KEY` ao importar).

| Contrato | Arquivo de destino | Comando que regenera |
| :--- | :--- | :--- |
| OpenAPI da API | `openapi.json` | `(cd backend && python -c "import json; from app.main import app; print(json.dumps(app.openapi(), ensure_ascii=False, indent=2))") > docs/04_CONTRATOS_AUTO/openapi.json` |
| Schema SQL | `schema.sql` | `docker exec datapoli_postgres_non_prod pg_dump -U datapoli_user -d datapoli_db --schema-only --no-owner > docs/04_CONTRATOS_AUTO/schema.sql` |
| Migrações | — | Fonte: `backend/alembic/versions/` (35 revisões em `dev` @ `08008eb`) |
| Changelog | — | Fonte: Releases do GitHub (`v0.1.6` a `v0.2.2`) |

Regra: regenerar e commitar junto com a mudança de código que altera o contrato. O manual de endpoints antigo (DOC 004 do Cofre, v3.9.0) é histórico.
