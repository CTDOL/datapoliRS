---
tags: [ "datapolirs", "lgpd", "lideracas", "r5", "rascunho" ]
status: Rascunho para revisão jurídica
versao: 0.1.0
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Enquadramento LGPD do cadastro de lideranças (R5)

> [!warning] Rascunho técnico, não é parecer jurídico
> Este texto escolhe a opção mais segura para o produto. A validação jurídica é do operador, com o jurídico. Enquanto ela não existir, não entra dado real de liderança em produção (critério de pronto do pré-voo).

> [!tldr] Resumo
> - **Achado:** o cadastro guarda nome, contato, tipo de influência, observações livres e município de atuação de pessoas que exercem liderança política. Pela finalidade, isso pode revelar opinião política (dado sensível, art. 5º, II, da LGPD).
> - **Recomendação:** tratar o cadastro como dado sensível. Base legal: consentimento específico e destacado do titular (art. 11, I). Sem legítimo interesse, porque ele não cobre dado sensível.
> - **Ação concreta:** o operador valida com o jurídico e só então autoriza dado real.

## 1. Dados tratados

| Campo | Natureza | Observação |
| :--- | :--- | :--- |
| Nome completo | Pessoal | Necessário ao cadastro. |
| Telefone e e-mail | Pessoal | Cifrados em repouso (ver `R4_CIFRA_CONTATOS_LIDERANCAS.md`). |
| Tipo de influência | Pode ser sensível | Revela papel político. |
| Municípios de atuação | Pessoal | Revela área de atuação política. |
| Observações livres | Pode ser sensível | Campo aberto: risco de conter opinião, filiação ou dado de terceiros. |
| Foto | Pessoal | Passa pelo sanitizador de imagem (`image_sanitizer_service.py`, usado em `cabinet.py`). |

## 2. Finalidade

Organizar contatos de apoio político do gabinete para ações de atendimento. Não é finalidade do produto: perfilar pessoas, compartilhar com terceiros ou usar em comunicação de massa.

## 3. Base legal (recomendação)

- **Tratar como dado sensível (art. 11).** Base: **consentimento específico e destacado** do titular, registrado com data e versão do texto.
- Não usar legítimo interesse: a LGPD não o prevê para dado sensível.
- Se o titular não consentir, o cadastro não é feito. Não há tratamento "por padrão".

## 4. Minimização (ações de produto)

1. Campo de observações: manter, mas com aviso de que não deve conter opinião nem dado de terceiros. Revisar em fase própria.
2. Exportação: incluir só o necessário e registrar quem exportou.
3. Sem dado de terceiros: não cadastrar familiares nem contatos indiretos.

## 5. Retenção

- Enquanto o vínculo de apoio estiver ativo.
- Após a revogação do consentimento ou o fim do vínculo: eliminação em até 30 dias, com registro da eliminação, salvo obrigação legal de guarda.
- Backup: a eliminação vale também para os backups, no prazo de rotação (`BACKUP_RETENCAO_DIAS`, padrão 30 dias).

## 6. Direitos do titular (art. 18)

Confirmação, acesso, correção, anonimização, eliminação, informação sobre compartilhamento e revogação do consentimento. Canal: o operador do gabinete responde em prazo a definir pelo jurídico. Não verificado nesta entrega se há tela ou rotina para exercer esses direitos. A exclusão de liderança existe (`deleteLeadership`), mas não cobre todos os direitos. Confirmar antes de dado real.

## 7. Pendências para o operador

1. Validar este enquadramento com o jurídico (recomendação: fazer antes de qualquer dado real).
2. Definir o texto de consentimento e o responsável pelo tratamento.
3. Definir o prazo de resposta aos direitos do titular.

## 🔗 Conexões & Grafo
- [Pré-voo do Balcão](PREVOO_BALCAO_MVP.md)
- [Cifra de contatos (R4)](R4_CIFRA_CONTATOS_LIDERANCAS.md)
- [Estado do Produto](../01_SISTEMA_HOJE/ESTADO_PRODUTO.md)
