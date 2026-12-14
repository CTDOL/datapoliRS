---
tags: [ "datapolirs", "sustentacao", "deploy", "runbook" ]
status: Ativo
versao: 1.0.0
alvo_infra: "VPS OCI (produção) — ver Regra 11.1 do Cofre"
fonte_historica: "Cofre: DOC_005 §4, DOC_008, ADR 031/034/043/047"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Runbook de Deploy e Rollback

> [!important] Alvo
> Este runbook mira a **produção na VPS OCI**. Todo passo é disparado pelo GitHub Actions. A IA NÃO DEVE abrir SSH na VPS nem disparar deploy sem ordem nominal do operador na sessão (Regra 7.4).

> [!tldr] Resumo Executivo
> - Produção só sobe por `workflow_dispatch` do workflow **Deploy Produção** (`.github/workflows/deploy-producao.yml`) na `main`, com a versão SemVer de uma Release existente.
> - O job `deploy` usa o environment `producao`, que exige aprovação do revisor humano (ADR 031).
> - Push, merge ou Release NUNCA disparam produção.

---

## 1. Esteira em dois fluxos (ADR 043)

```mermaid
flowchart TD
    A["Trabalho em branch<br/>→ PR para dev"]
    B["dev<br/>(push: test-backend + test-frontend)"]
    C["hml = espelho local<br/>(push direto, sem checks)"]
    D["PR hml → main<br/>(testes + e2e + ensaio-deploy)"]
    E["Release vX.Y.Z na main"]
    F["workflow_dispatch<br/>validar-versao → testes → build ARM64 → deploy"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

---

## 2. Jobs do workflow

| Job | Quando roda | O que faz |
| :--- | :--- | :--- |
| `test-backend` | push em `dev`/`main`, PR para `main`, dispatch | Postgres e Redis efêmeros, `alembic upgrade head` do zero, `pytest` |
| `test-frontend` | idem | `npm ci`, ESLint, `next typegen`, `tsc --noEmit`, Vitest |
| `ensaio-deploy` | PR para `main` e dispatch | Sobe o compose de produção com volumes novos (`deploy/producao/ensaio.sh`) e confere schema no head, super-admin, municípios e cache (ADR 047) |
| `validar-versao` | dispatch | Confere que a versão `vX.Y.Z` tem Release |
| `build` | dispatch na `main` | Três imagens `linux/arm64` (api, frontend, etl) no GHCR |
| `deploy` | dispatch na `main`, environment `producao` | `pull_up.sh` → `health.sh` → `carga.sh` → super-admin → health público |

Marcas que o log DEVE mostrar: `PULL_UP_OK`, `HEALTH_OK`, `CARGA_OK` e `Super-admin:`.

---

## 3. Disparo (operador)

Entradas do `workflow_dispatch`:

| Entrada | Uso |
| :--- | :--- |
| `versao` | `vX.Y.Z` de uma Release existente (obrigatório) |
| `carga_tipo` / `carga_ano` | `none` para só redeploy; `votacao` ou `comparecimento` enfileira carga |
| `seed_plataforma` | Garante o super-admin (usa o secret do environment) |
| `wipe_banco` + `confirmar_wipe` | Instalação limpa. **Destrutivo.** Exige digitar a versão para confirmar |

Antes de disparar, conferir:

1. Os quatro checks verdes no mesmo SHA da `main`.
2. Variáveis novas declaradas no `.env` de produção (ex.: `BALCAO_CPF_HMAC_KEY` para a `v0.3.0`).
3. Laudo N4 emitido quando a release tem gatilho N4, ou dispensa válida pela Regra 7.4.1.

Registrar no handover: tag, run id, data e hora e a frase de ordem do operador.

---

## 4. Rollback

1. **Só código:** disparar o workflow de novo com a versão anterior (`versao=vA.B.C`, `carga_tipo=none`).
2. **Depois de migração:** reverter a imagem só é seguro se a migração seguiu Expand/Contract. Caso contrário, restaurar o snapshot `pg_dump -Fc` que o `pull_up.sh` grava antes de migrar. A restauração é passo manual do operador na VPS.
3. Abrir entrada em [TROUBLESHOOTING](TROUBLESHOOTING.md) com causa-raiz.

---

## 5. Secrets

- Secrets ficam escopados ao environment `producao` no GitHub, nunca no repositório.
- Os nomes e o procedimento de cadastro estão no DOC 008 do Cofre (histórico, somente leitura). Valores NÃO DEVEM aparecer em nenhum arquivo deste repositório.
