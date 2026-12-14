---
tags: [ "datapolirs", "handover", "balcao" ]
status: Pendente de promoção
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Handover · Pendências do Balcão em dev · 2026-12-14

> [!tldr] Resumo Executivo
> - **Achado:** R1, R4, R5 e a divergência da chave do CPF estão tratados em código e doc na `dev`. Falta o operador: chaves reais, destino do backup, backfill, validação jurídica e assinatura do laudo.
> - **Recomendação:** nenhum dado real de liderança antes de R4 (backfill), R1 (teste de restauração) e R5 (validação jurídica).
> - **Ação concreta:** ver a seção 2. Nada foi a `hml` nem à `main`.

## 1. Feito na dev

| Item | Resultado | Onde |
| :--- | :--- | :--- |
| P4 (CI x produção) | Sem vazamento para o deploy | `03_PLANOS/PREVOO_BALCAO_MVP.md` |
| Chave do CPF | API recusa subir fora de dev/test sem ela (teste com prova de mutação) | `backend/app/core/config.py`, `backend/tests/test_config_balcao_chave.py` |
| R4 (fase Expand) | Colunas cifradas, escrita dupla, leitura cifrada com volta ao claro, backfill pronto | `backend/alembic/versions/ab12cd34ef56_*`, `backend/app/core/cifra_contatos.py`, `backend/app/repositories/cabinet_repository.py`, `backend/scripts/cifrar_contatos_liderancas.py`, `backend/tests/test_contatos_cifrados.py` |
| R1 (backup off-site) | Script de envio com conferência, teste de restauração e workflow manual | `deploy/producao/backup_offsite.sh`, `deploy/producao/teste_restauracao_backup.sh`, `.github/workflows/backup-offsite.yml`, `03_SUSTENTACAO/BACKUP_OFFSITE.md` |
| R5 (LGPD) | Rascunho com a opção mais segura: dado sensível, consentimento específico | `03_PLANOS/LGPD_LIDERANCAS_ENQUADRAMENTO.md` |
| Laudo N4 | Rascunho com evidência; parecer pendente | `03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md` |

## 2. Só o operador pode fazer (uma linha cada)

1. **Chaves reais (P1):** gerar `BALCAO_CPF_HMAC_KEY` e `CONTATOS_CHAVE_CIFRA` e pôr nos `.env` de HML e no `.env.prod` da VPS. Guardar cópia offline: perder a chave de cifra torna os contatos ilegíveis.
2. **Backup (R1):** configurar `rclone` e `.backup.env` na VPS, rodar o workflow manual e fazer o teste de restauração. Recomendação: fazer antes de qualquer dado real.
3. **Backfill (R4):** rodar `python -m scripts.cifrar_contatos_liderancas --dry-run` e depois sem `--dry-run`, em HML primeiro. Recomendação: só depois do passo 2.
4. **LGPD (R5):** levar `LGPD_LIDERANCAS_ENQUADRAMENTO.md` ao jurídico. Recomendação: sem dado real até a resposta.
5. **Laudo N4 (P2):** assinar só depois que a CI verde no SHA do PR.

## 3. Não verificado

- Suíte `test_balcao_*`, e2e e a suíte de lideranças não rodaram aqui (PostGIS indisponível). A CI do PR é a evidência.
- Backup e teste de restauração não rodaram contra VPS nem Docker real.

## 4. Próximas fases do R4 (dev, depois do deploy)

- **Transition:** exportação lê a forma cifrada. Confirmar que o backfill cobriu tudo.
- **Contract:** remover as colunas em claro. Só após dois deploys estáveis e backup testado. Exige ordem nominal.

## 🔗 Conexões & Grafo
- [Pré-voo do Balcão](../../03_PLANOS/PREVOO_BALCAO_MVP.md)
- [Laudo N4](../../03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md)
- [Cifra de contatos (R4)](../../03_PLANOS/R4_CIFRA_CONTATOS_LIDERANCAS.md)
- [Backup off-site (R1)](../../03_SUSTENTACAO/BACKUP_OFFSITE.md)
- [LGPD (R5)](../../03_PLANOS/LGPD_LIDERANCAS_ENQUADRAMENTO.md)
