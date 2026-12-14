---
tags: [ "datapolirs", "sustentacao", "troubleshooting", "incidentes" ]
status: Ativo
versao: 1.0.0
fonte_historica: "Cofre: Diários 021 e 024, DOC_005 §6, DOC_003 §4, handover de 2026-10-25"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Troubleshooting — incidentes reais e correções

> [!tldr] Resumo Executivo
> - Cada entrada traz sintoma, causa-raiz e correção. Entrada nova vai no topo.
> - Formato curto. O detalhe completo fica no handover arquivado em `_HISTORICO/HANDOVERS/`.

---

## T-05 · CI do backend com 118 erros depois de atualizar o FastAPI (2026-11-14)

- **Sintoma:** `test-backend` com centenas de erros no CI e verde na máquina local.
- **Causa-raiz:** `backend/requirements.txt` sem teto de versão. O CI instalou FastAPI 0.162 / Starlette 1.10, e o helper `rotaRegistrada()` dos testes do Balcão deixou de achar as rotas.
- **Correção:** `08008eb` passou a consultar `app.openapi()["paths"]`. Dívida aberta: fixar teto das dependências (R7 em [ESTADO_PRODUTO](../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)).

## T-04 · `api_hml` não sobe com "Can't locate revision" (recorrente)

- **Sintoma:** depois de reiniciar o HML, a API falha no Alembic.
- **Causa-raiz:** DEV e HML usam o mesmo banco. O DEV aplicou uma migração que o código do HML ainda não tem.
- **Correção:** promover o `dev` para o `hml` (ver [AMBIENTE_LOCAL](AMBIENTE_LOCAL.md) §5). É exceção conhecida da ADR 043 §4.

## T-03 · Deploy "verde" com contêiner em crash loop (v0.2.x, 2026-10-25)

- **Sintoma:** health check passava enquanto a API reiniciava em loop. Comandos remotos drenavam o stdin do SSH. Upload falhava por permissão no volume novo.
- **Causa-raiz:** checagem só de "contêiner rodando"; comandos interativos sem `< /dev/null`; diretório de uploads criado como root.
- **Correção (ADR 047):** `health.sh` consulta `/health` de dentro do contêiner por até 90 s; todo comando remoto recebe `< /dev/null`; o Dockerfile pré-cria `/app/app/uploads` com UID 1000; job `ensaio-deploy` sobe o compose com volumes novos antes do build.

## T-02 · Foto de candidato quebrada (TSE responde 403)

- **Sintoma:** imagens de candidato não carregam.
- **Causa-raiz:** o WAF do TSE bloqueia clientes que não são navegador.
- **Correção:** a rota `/api/v1/candidatos/{sq}/foto` devolve avatar SVG quando o TSE falha. Comportamento esperado, não é bug.

## T-01 · Conflito de portas 80/443 com o gateway da VPS (2026-10-20)

- **Sintoma:** risco de o compose de produção tentar publicar 80/443.
- **Causa-raiz:** o Nginx do projeto foi substituído pelo gateway da infraestrutura em 2026-10-20.
- **Correção:** o compose de produção NÃO DEVE publicar portas. Os vhosts do projeto moram na configuração do gateway, fora deste repositório.
