---
tags: [ "datapolirs", "sustentacao", "backup", "r1" ]
status: Ativo
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Backup off-site do Postgres de produção (R1)

> [!tldr] Resumo
> - **Achado:** o único lastro era o snapshot pré-deploy, na própria VPS. Perda da VPS levava os dados junto.
> - **Recomendação:** copiar um `pg_dump` por vez para um destino externo, com teste de restauração antes de confiar nele.
> - **Ação concreta:** seguir as etapas 1 a 4 abaixo, uma vez, na VPS. Depois disso o backup roda pelo workflow manual.

## Arquivos

| Arquivo | Papel |
| :--- | :--- |
| `deploy/producao/backup_offsite.sh` | Gera o dump, envia com `rclone`, confere o tamanho e aplica retenção. |
| `deploy/producao/teste_restauracao_backup.sh` | Restaura um dump num Postgres descartável em `127.0.0.1` e confere contagens. |
| `.github/workflows/backup-offsite.yml` | Dispara o script na VPS. Só `workflow_dispatch`, sem agenda. |

## Etapas (operador, uma vez)

1. Na VPS, instalar `rclone` e criar um remoto: `rclone config`. A credencial fica só na VPS.
2. Na VPS, criar `<pasta_da_vps>/.backup.env` com `BACKUP_DESTINO`, `RCLONE_CONFIG` e, se quiser, `BACKUP_RETENCAO_DIAS`. Não colar esse arquivo no chat nem no repositório.
3. Rodar o workflow **Backup off-site (produção)** manualmente. A última linha do log deve ser `BACKUP_OFFSITE_OK`.
4. Baixar o último dump do destino e rodar `teste_restauracao_backup.sh <arquivo>` numa máquina com Docker. A última linha deve ser `RESTAURACAO_OK`.

## Recuperação

- Restauração de produção é passo manual do operador na VPS, com o runbook de deploy. Este documento não automatiza restauração.
- Antes de restaurar em produção, fazer um snapshot do estado atual.

## Não verificado

- O script não foi executado contra a VPS nem contra um destino real nesta entrega.
- O teste de restauração não foi executado aqui, porque o Docker deste ambiente não tem daemon.

## 🔗 Conexões & Grafo
- [Runbook de deploy](RUNBOOK_DEPLOY.md)
- [Estado do Produto](../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
