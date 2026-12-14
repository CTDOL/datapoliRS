---
tags: [ "datapolirs", "balcao", "laudo-n4", "seguranca", "rascunho" ]
status: Rascunho
versao: 0.1.0
base_codigo: "origin/dev (esta entrega)"
gatilho: "Regra 7.4 (N4): superfície pública nova e mudança de isolamento multi-tenant"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Laudo N4 · Balcão Inteligente v0.3.0

> [!tldr] Resumo Executivo
> - **Achado:** o portal público e o isolamento entre tenants têm testes negativos no código. A suíte não rodou neste ambiente de dev, então a evidência fica para a CI do SHA do PR.
> - **Recomendação:** não emitir o parecer final até a CI da `dev` (e do PR `hml` → `main`) estar verde no mesmo SHA.
> - **Ação concreta:** o operador confirma a emissão do parecer final com o SHA verde. Este rascunho não tem assinatura.

## 1. Escopo do laudo

| Item | Descrição |
| :--- | :--- |
| Superfície pública | Portal de entrada sem login (`backend/app/routers/balcao_portal.py`). |
| Isolamento | Consultas e gravações do Balcão filtradas por tenant (`backend/tests/test_balcao_isolamento.py`). |
| Dado sensível | CPF guardado só como HMAC (`balcao_triagem_service.py`), chave do ambiente. |

## 2. Evidência por controle

| Controle | Como é verificado | Arquivo |
| :--- | :--- | :--- |
| Limite de 5 envios por minuto por IP; 6º recebe 429 | Teste de limite | `backend/tests/test_balcao_limite.py` |
| Portal falha fechado (503) se o Redis cair | Teste de limite | `backend/tests/test_balcao_limite.py` |
| Isolamento entre tenants (negativo) | Teste de isolamento | `backend/tests/test_balcao_isolamento.py` |
| CPF só com chave do ambiente; sem chave, CPF ignorado | Teste de fluxo | `backend/tests/test_balcao_fluxo.py` |
| API não sobe fora de dev/test sem `BALCAO_CPF_HMAC_KEY` | Teste de configuração (6 casos) | `backend/tests/test_config_balcao_chave.py` |
| Super admin bloqueado na escrita do Balcão | Teste de arquitetura | `backend/tests/test_balcao_arquitetura.py` |

## 3. Prova de mutação (Regra 12.4)

- `test_config_balcao_chave.py`: com o validator desligado, 2 casos falham (`hml` e `production` sem chave). Restaurado, os 6 passam.
- Os demais testes acima não foram alterados nesta entrega. Sua prova de mutação está na história do repositório, não nesta sessão.

## 4. Não verificado

- A suíte `test_balcao_*` e o e2e não rodaram neste ambiente. O Postgres local não carregou a extensão PostGIS (erro de ABI na biblioteca `postgis-3.so`). Por isso não há resultado de execução aqui.
- Sem RLS (risco R2). O isolamento depende do código e dos testes negativos.

## 5. Parecer

- **Situação:** pendente. Depende de CI verde no SHA de PR e de decisão humana.
- **Assinatura do operador:** [ pendente ]
- **Data:** [ pendente ]

## 🔗 Conexões & Grafo

- [Pré-voo do Balcão](PREVOO_BALCAO_MVP.md)
- [Estado do Produto](../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
- [Runbook de deploy](../03_SUSTENTACAO/RUNBOOK_DEPLOY.md)
