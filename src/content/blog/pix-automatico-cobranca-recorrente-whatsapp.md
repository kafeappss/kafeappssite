---
title: 'Pix Automático na cobrança recorrente: guia para empresas'
description: 'Como cobrar mensalidades e assinaturas pelo Pix Automático sem planilha e avisar o cliente no WhatsApp. As regras do Banco Central e o que o sistema precisa.'
date: 2026-12-11
author: 'Equipe Kafé Apps'
tags: ['pix automático', 'cobrança recorrente', 'whatsapp', 'integração de sistemas']
draft: true
approved: true
---

Escola, academia, clínica, condomínio, software por assinatura: todo negócio que cobra todo mês conhece a rotina. Gerar a cobrança, mandar o lembrete, conferir quem pagou, correr atrás de quem atrasou. Boleto exige que o cliente lembre de pagar, cartão de crédito nem todo mundo tem ou quer usar, e o débito automático depende de convênio com cada banco. O Pix Automático chegou para ocupar esse espaço.

**O Pix Automático permite cobrar valores recorrentes, como mensalidades e assinaturas, direto da conta do cliente, depois de uma única autorização dada no aplicativo do banco dele. A empresa envia cada cobrança com 2 a 10 dias de antecedência, o banco do cliente agenda e debita na data, e uma nova tentativa no mesmo dia é obrigatória se faltar saldo.** Para funcionar sem planilha, o sistema da empresa precisa criar as recorrências, enviar as cobranças no prazo, acompanhar cada status e avisar o cliente.

## Como funciona o Pix Automático

O Pix Automático foi lançado pelo Banco Central em junho de 2025. Segundo o [Guia de implementação do Pix Automático](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/guia_pix_automatico.pdf), ele funciona em quatro etapas:

1. **Recorrência.** A empresa define a cobrança: periodicidade (semanal, mensal, trimestral, semestral ou anual), data de início, valor fixo ou variável e se haverá novas tentativas depois do vencimento.
2. **Autorização.** O cliente autoriza uma única vez, no aplicativo do próprio banco.
3. **Agendamento.** A cada ciclo, a empresa envia a cobrança entre 2 e 10 dias corridos antes da data de pagamento. O banco do cliente confere se ela bate com a autorização, agenda o débito e avisa o cliente.
4. **Liquidação.** Na data, o débito acontece entre 0h e 8h, e o dinheiro cai na conta da empresa.

Um detalhe importante: o Pix Automático **não cobra sozinho**. Se a empresa não enviar a cobrança dentro da janela de 2 a 10 dias, não há débito naquele ciclo. É o sistema da empresa que precisa fazer isso, todo mês, sem esquecer ninguém.

## As formas de o cliente autorizar

O guia do Banco Central prevê quatro jornadas de autorização:

- **Sem QR Code:** o cliente escolhe o Pix Automático no cadastro ou no contrato, e a empresa envia o pedido de autorização, que aparece como notificação no app do banco dele.
- **QR Code só com a recorrência:** o cliente lê o código e autoriza as cobranças futuras.
- **QR Code com o primeiro pagamento:** o cliente paga a primeira mensalidade e autoriza as próximas no mesmo passo. Bom para matrícula e adesão.
- **Oferta depois de um pagamento:** o cliente paga ou agenda uma cobrança avulsa por QR Code e, em seguida, recebe a oferta para autorizar as próximas.

## As regras que protegem o cliente

Boa parte da confiança no Pix Automático vem das regras para quem paga:

- **Sem tarifa para quem paga.** O Banco Central proíbe cobrar tarifa do pagador. O banco da empresa pode cobrar tarifa da empresa.
- **Valor máximo.** Em cobranças de valor variável, o cliente pode definir um teto por pagamento, a qualquer momento. Cobrança acima do teto não é agendada.
- **Cancelamento fácil.** O cliente pode cancelar a autorização quando quiser, no app do banco, com efeito imediato sobre os próximos débitos (os do próprio dia ainda acontecem). Também pode cancelar um débito agendado até as 23h59 da véspera.
- **Avisos do banco.** O banco do cliente avisa quando um débito é agendado (só esse aviso pode ser desligado pelo cliente), quando é feito e quando não foi possível pagar.
- **Limite diário.** Os bancos definem um limite diário próprio para o Pix Automático de pessoas físicas, separado dos outros limites do Pix.

E para quem cobra: o Pix Automático só pode ser usado por quem tem CNPJ, o que inclui empresas, empresários individuais e MEIs. Todo banco que oferece conta precisa permitir que seus clientes **paguem** pelo Pix Automático, mas oferecer o **recebimento** é opcional. Antes de tudo, confirme se o seu banco ou a sua instituição de pagamento oferece o recebimento.

## E se faltar saldo no dia?

Essa é uma das partes mais úteis para quem cobra:

- Se o débito não acontecer entre 0h e 8h por falta de saldo ou de limite, o banco do cliente avisa às 8h e faz **uma nova tentativa obrigatória entre 18h e 21h do mesmo dia**.
- Se a recorrência permitir, a empresa ainda pode programar **novas tentativas depois do vencimento**: no máximo três datas, em até sete dias corridos, com o mesmo valor. Essa regra é definida pela empresa na criação da recorrência.
- Se o cliente tiver habilitado o uso do cheque especial, o débito pode usar esse limite. O padrão é habilitado, e o cliente pode desligar.

Esgotadas as tentativas, o cliente é avisado de que precisa pagar por outro meio. É aqui que entra uma boa régua de comunicação.

> **Ainda controla mensalidades em planilha?** Conte como é a sua cobrança hoje e descubra o que dá para automatizar. [Faça o pré-orçamento](/orcamento).

## Onde o WhatsApp entra

O banco do cliente já envia os avisos oficiais. O WhatsApp da empresa complementa, com a voz do seu negócio e no canal que o cliente mais usa:

- **Convite para autorizar:** depois da matrícula ou da adesão, uma mensagem com o QR Code ou o passo a passo para ativar o Pix Automático.
- **Confirmação de pagamento:** "recebemos a sua mensalidade de dezembro", com o recibo.
- **Falha no pagamento:** quando as tentativas se esgotam, uma mensagem gentil com um Pix copia e cola ou link para pagar.
- **Autorização cancelada:** quando o cliente cancela no app do banco, o sistema é avisado. Vale entender o motivo antes que vire inadimplência ou cancelamento do serviço.

Dois cuidados: o cliente precisa ter autorizado receber mensagens da empresa pelo WhatsApp, e avisos de cobrança devem ser só avisos, sem ofertas no meio, para não correrem o risco de ser classificados como marketing pela Meta. E evite repetir o que o banco já disse: mensagens demais viram ruído.

## O que o sistema da empresa precisa ter

1. **[Integração](/blog/integracao-de-sistemas-api-erp-crm) com o banco ou a instituição de pagamento,** pela API Pix ou pelo arquivo padronizado do Banco Central. A instituição que oferece o recebimento precisa disponibilizar ao menos uma das duas formas.
2. **Cadastro de recorrências** ligado aos contratos, matrículas ou assinaturas, com valor, periodicidade e regra de novas tentativas.
3. **Envio das cobranças no prazo,** de forma automática, dentro da janela de 2 a 10 dias, com conferência de que todas foram aceitas.
4. **Controle de status** de cada autorização e de cada cobrança (pendente, ativa, agendada, paga, falhou, cancelada), atualizado por notificações automáticas (webhooks) do banco.
5. **Conciliação automática:** cada pagamento recebido baixa a mensalidade certa, sem conferência manual de extrato.
6. **Régua de comunicação** pelo WhatsApp e por e-mail, disparada pelos status, e não por datas fixas.
7. **Painel de inadimplência** com quem falhou, quem cancelou a autorização e quanto está em aberto.

Sem isso, o Pix Automático vira só mais um meio de pagamento para conferir na mão.

## Para quem cobra outras empresas: o split payment

Se o seu negócio cobra outras empresas, há um ponto a acompanhar. Segundo a [Fin, que representa as instituições financeiras](https://fin.org.br/fin-preve-split-payment-em-98-das-operacoes-entre-empresas-ate-outubro-de-2027/), o Pix Automático deve entrar no split payment da reforma tributária entre junho e setembro de 2027, com uso inicialmente opcional nas operações entre empresas. É uma previsão do setor, não um cronograma oficial, mas vale conversar com o seu banco sobre ela.

## Como a Kafé Apps ajuda

Na Kafé Apps, desenvolvemos [sistemas internos e automações](/servicos/sistemas-internos-e-automacao) e [plataformas web e SaaS](/servicos/plataformas-web-e-saas) com cobrança integrada: cadastro de recorrências, integração com a instituição de pagamento, conciliação automática e régua de comunicação pelo WhatsApp. Começamos entendendo como a sua empresa cobra hoje e onde a planilha mais pesa. Se a sua ideia é um software vendido por assinatura, veja também [como criar um SaaS](/blog/como-criar-um-saas). E, para o que muda no Pix no próximo ano, o guia [Pix em 2027](/blog/pix-2027-cobranca-e-checkout).

Um exemplo: uma escola de idiomas que atendemos controlava as mensalidades numa planilha, conferia o extrato do banco todo dia e mandava os lembretes à mão pelo WhatsApp. Integramos o sistema de matrículas à instituição de pagamento, com as cobranças por Pix geradas automaticamente, a baixa feita pelo aviso do banco e as mensagens disparadas pelos status: confirmação de pagamento e aviso de atraso. A conferência diária do extrato deixou de existir, e a equipe passou a cuidar só dos casos que precisam de conversa. O próximo passo, para quem já está nesse ponto, é justamente o Pix Automático.

## Perguntas frequentes

### O que é o Pix Automático?

É a modalidade do Pix para cobranças recorrentes. O cliente autoriza uma única vez no aplicativo do banco, e as cobranças seguintes, como mensalidades e assinaturas, são debitadas automaticamente nas datas combinadas, sem que ele precise pagar a cada mês.

### O Pix Automático tem taxa para quem paga?

Não. As regras do Banco Central proíbem cobrar tarifa do pagador no Pix Automático. A empresa que recebe pode pagar tarifa ao seu banco ou instituição de pagamento, conforme o contrato.

### O cliente pode cancelar o Pix Automático?

Sim, a qualquer momento, no aplicativo do próprio banco. O cancelamento da autorização vale na hora para os próximos débitos, exceto os previstos para o mesmo dia. O cliente também pode cancelar um débito agendado até as 23h59 da véspera.

### O que acontece se o cliente não tiver saldo no dia?

O banco do cliente avisa e faz uma nova tentativa obrigatória entre 18h e 21h do mesmo dia. Se a empresa tiver previsto, ainda pode haver novas tentativas em até três datas, dentro de sete dias corridos após o vencimento.

### MEI pode receber pelo Pix Automático?

Sim. O recebimento pelo Pix Automático é permitido para quem tem CNPJ, incluindo MEIs e empresários individuais. É preciso confirmar se o banco ou a instituição de pagamento oferece o recebimento, porque essa oferta é opcional.

### Com quanto tempo de antecedência a cobrança precisa ser enviada?

Entre 2 e 10 dias corridos antes da data do pagamento. Cobranças fora dessa janela são rejeitadas pelo banco do cliente, por isso o envio deve ser automático e conferido pelo sistema.

## Resumo e próximo passo

O Pix Automático junta o que a cobrança recorrente sempre quis: débito automático sem convênio, sem cartão e sem tarifa para o cliente. Mas ele só funciona bem com um sistema que envie as cobranças no prazo, acompanhe cada status e converse com o cliente na hora certa.

Quer automatizar a cobrança do seu negócio? [Fale com a Kafé Apps](/contato).

## Fontes

- Banco Central do Brasil: [Guia de implementação do Pix Automático (versão 1.3)](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/guia_pix_automatico.pdf)
- Fin: [Fin prevê split payment em 98% das operações entre empresas até outubro de 2027](https://fin.org.br/fin-preve-split-payment-em-98-das-operacoes-entre-empresas-ate-outubro-de-2027/)
