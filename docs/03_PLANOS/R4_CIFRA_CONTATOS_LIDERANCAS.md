---
tags: [ "datapolirs", "plano", "r4", "cifragem", "lgpd" ]
status: Ativo
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# R4 · Cifra em repouso de telefone e e-mail de lideranças

> [!tldr] Resumo
> - **Achado:** telefone (`nr_telefone`) e e-mail (`ds_email`) de lideranças estavam em texto claro.
> - **Recomendação:** cifrar em três fases (Expand → Transition → Contract), como manda a Regra 12.2. Cada fase tem rollback próprio.
> - **Ação concreta:** esta entrega fecha a fase Expand. As fases seguintes dependem de deploy e de backfill, sem pressa.

## Estado

| Fase | O que faz | Estado |
| :--- | :--- | :--- |
| **Expand** | Acrescenta `nr_telefone_cifrado` e `ds_email_cifrado`. Escreve as duas formas. Lê a cifrada e cai para a em claro. | Feito em dev |
| **Backfill** | Cifra os registros antigos com `backend/scripts/cifrar_contatos_liderancas.py`. | Script pronto, não rodado |
| **Transition** | Confirma que todo registro tem a forma cifrada. Exporta com decifragem. | Pendente |
| **Contract** | Remove as colunas em claro. Só depois de dois deploys estáveis e backup testado. | Pendente |

## Chave

- `CONTATOS_CHAVE_CIFRA` vem só do ambiente. Fora de `development` e `test`, a API não sobe sem ela (validado em `backend/app/core/config.py`).
- **Perder a chave torna os contatos cifrados ilegíveis.** Guardar a chave em cofre de senhas e em cópia offline. Trocar a chave exige recifrar tudo antes.
- Gerar a chave: `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`.

## Rollback

- **Expand:** `alembic downgrade z6d7e8f9a0b1` remove só as colunas novas. As em claro não mudam, nenhum dado se perde.
- **Código:** voltar à release anterior funciona nesta fase, porque a forma em claro continua sendo gravada.
- **Contract:** não tem rollback simples. Por isso exige backup testado e snapshot antes.

## Limites conhecidos

- Busca por nome continua em claro (`nm_completo`). Telefone e e-mail não são pesquisáveis e não passam a ser.
- A exportação (`exportLeaderships`) ainda lê a forma em claro. Entra na fase Transition.

## Testes

- `backend/tests/test_contatos_cifrados.py`: ida e volta, chave errada, sem chave, leitura que prefere a forma cifrada e cai para o claro. Prova de mutação feita: sem a decifragem, 1 caso falha.
- `backend/tests/test_config_balcao_chave.py`: exige a chave de cifra fora de dev/test.
- **Não verificado em banco:** a suíte de integração de lideranças não rodou aqui (PostGIS indisponível). Roda na CI.

## 🔗 Conexões & Grafo
- [Laudo N4 do Balcão](LAUDO_N4_BALCAO_V0.3.0.md)
- [Estado do Produto](../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
- [Enquadramento LGPD](LGPD_LIDERANCAS_ENQUADRAMENTO.md)
