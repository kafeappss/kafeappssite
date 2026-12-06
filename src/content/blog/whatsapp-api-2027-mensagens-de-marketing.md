---
title: 'WhatsApp API em 2027: o que muda para chatbots e marketing'
description: 'A Cloud API do WhatsApp para de enviar marketing em 13/10/2027. Veja o que muda para chatbots, CRMs e campanhas, quem precisa migrar e como fazer.'
date: 2026-12-07
tags: ['whatsapp', 'chatbots', 'integração de sistemas', 'marketing digital']
draft: true
approved: true
---

Se a sua empresa envia mensagens pelo WhatsApp de forma automática, seja por um chatbot, por um CRM ou por um sistema próprio, existe uma data para anotar. A Meta anunciou que a Cloud API, a forma mais usada de integrar sistemas ao WhatsApp, vai deixar de enviar mensagens de marketing. Atendimento e avisos continuam iguais. Promoções e campanhas, não.

**A partir de 13 de outubro de 2027, a Cloud API do WhatsApp deixa de enviar mensagens de marketing: elas passam a sair só pela Marketing Messages API. Mensagens de atendimento, de utilidade e de autenticação continuam na Cloud API.** Contas criadas a partir de 13 de abril de 2027 já não podem enviar marketing pela Cloud API.

## O que a Meta anunciou

Em 21 de outubro de 2026, a Meta publicou no [blog para desenvolvedores](https://developers.facebook.com/blog/post/2026/10/21/sunsetting-marketing-messages-on-the-cloud-api/) que o envio de mensagens de marketing pela Cloud API será encerrado em 13 de outubro de 2027. Depois dessa data, segundo a [documentação oficial](https://developers.facebook.com/documentation/business-messaging/whatsapp/marketing-messages/overview), tentar enviar marketing pela Cloud API gera erro.

O caminho para campanhas passa a ser a **Marketing Messages API for WhatsApp** (MM API). Ela não é nova: começou como MM Lite API e ficou disponível para todos em 19 de novembro de 2025. O que muda é que ela deixa de ser opcional para quem envia marketing.

## O que continua igual

Para a maior parte dos chatbots de atendimento, nada muda na integração. A Cloud API continua aceitando as três categorias que não são marketing:

- **Serviço:** as respostas dentro de uma conversa aberta pelo cliente.
- **Utilidade (utility):** avisos ligados a algo que o cliente fez, como confirmação de pedido, status de entrega e lembrete de agendamento.
- **Autenticação:** códigos de verificação e de acesso.

Atenção a um detalhe: quem define a categoria de um template é a Meta, e ela pode reclassificar um template de utilidade como marketing. Nesse caso, a própria Meta orienta que ele passe a ser enviado pela MM API. Um aviso de pedido que traz uma oferta junto, por exemplo, pode deixar de ser considerado utilidade.

## Datas importantes até 2027

| Data | O que acontece |
| --- | --- |
| 13 de abril de 2027 | Contas criadas a partir desta data não podem enviar marketing pela Cloud API |
| 30 de junho de 2027 | Prazo para contas elegíveis com faturamento no Brasil migrarem a cobrança para reais |
| 13 de outubro de 2027 | Fim do envio de marketing pela Cloud API para todas as contas |

Sobre a cobrança em reais: segundo a [página de preços da Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), contas elegíveis com país de faturamento Brasil precisam migrar para BRL até 30 de junho de 2027. Depois disso, a Meta deixa de entregar mensagens de contas elegíveis que não migraram. Esse ponto costuma ficar com o financeiro ou com o provedor da conta, mas vale confirmar quem está cuidando.

## Quem precisa agir

- **Empresas com integração própria** que enviam campanhas, cupons ou ofertas pela Cloud API: precisam integrar a MM API.
- **Chatbots que misturam atendimento e promoção**, como o bot que oferece um desconto no fim da conversa: precisam separar o que é marketing e mandar por outro caminho.
- **Quem usa um CRM, uma plataforma de atendimento ou um provedor oficial (BSP)**: a migração tende a ficar com o fornecedor, mas pergunte como e quando ela vai acontecer, e se haverá mudança de custo ou de funcionamento.
- **Quem só usa o WhatsApp Business no celular**, sem integração: este anúncio não afeta o uso do aplicativo.

## Como migrar para a Marketing Messages API

A Meta estima cerca de duas semanas de trabalho para a maioria das integrações. O roteiro que recomendamos:

1. **Liste os templates por categoria.** Quais são de marketing, quais de utilidade e quais de autenticação. Confira também os que foram reclassificados.
2. **Aceite os termos da MM API** na conta do WhatsApp Business.
3. **Integre o novo endpoint.** Os templates de marketing passam a ser enviados para `/marketing_messages`. Utilidade e autenticação continuam em `/messages`.
4. **Crie uma camada de roteamento.** Em vez de fixar o caminho no código, o sistema decide a rota pela categoria atual do template. Assim, uma reclassificação não quebra o envio.
5. **Trate os novos erros.** Mensagens de marketing enviadas pelo caminho errado voltam com erro, e o sistema precisa registrar, alertar e reenviar pela rota certa.
6. **Teste antes de virar a chave.** Simule campanhas, avisos e códigos de acesso, e acompanhe as taxas de entrega nos primeiros dias.

O melhor momento para migrar é longe dos picos de vendas. Para o varejo, isso significa resolver tudo bem antes da Black Friday de 2027, que cai em 26 de novembro, pouco mais de um mês depois do prazo.

> **Não sabe quais dos seus templates são marketing?** O inventário é o primeiro passo da migração e costuma levar menos tempo do que parece. [Fale com a Kafé Apps](/contato).

## Regras que continuam valendo

A mudança de API não altera as regras básicas de uso do WhatsApp para empresas:

- **Cobrança por mensagem:** desde 1º de julho de 2025, a Meta cobra por mensagem entregue, com preços diferentes por categoria.
- **Opt-in:** a empresa só pode enviar mensagens para quem autorizou o contato.
- **Janela de 24 horas:** mensagens livres, sem template, só podem ser enviadas dentro da janela de atendimento aberta pela mensagem do cliente.
- **Categorias de template:** marketing, utilidade e autenticação, cada uma com regras próprias.

## Como a Kafé Apps ajuda nessa migração

Na Kafé Apps, criamos chatbots e automações com [inteligência artificial](/servicos/inteligencia-artificial) e integramos o WhatsApp a CRMs, ERPs e sistemas próprios em projetos de [sistemas internos e automação](/servicos/sistemas-internos-e-automacao). Começamos pelo inventário dos templates e dos fluxos, separamos o que é marketing do que é atendimento e entregamos a integração com roteamento por categoria, registro de erros e monitoramento das entregas.

Um exemplo: uma rede de clínicas de estética que atendemos confirmava as consultas pelo WhatsApp de cada unidade, com uma pessoa da recepção dedicada a isso. Integramos a API oficial ao [sistema de agendamento](/blog/sistema-de-agendamento-online): a confirmação sai automaticamente na véspera como mensagem de utilidade, a resposta do cliente atualiza a agenda e só os pedidos de remarcação vão para a recepção. As mensagens de campanha, como promoções e convites de retorno, ficaram separadas, com template de marketing e consentimento próprio, o que deixa a rede pronta para as mudanças de 2027.

## Perguntas frequentes

### O WhatsApp vai proibir mensagens de marketing pela API?

Não. O que acaba é o envio de marketing pela Cloud API, em 13 de outubro de 2027. As campanhas continuam possíveis pela Marketing Messages API for WhatsApp, que a Meta indica como o caminho oficial para esse tipo de mensagem.

### Meu chatbot de atendimento vai parar de funcionar?

Não, se ele só envia mensagens de serviço, utilidade e autenticação, que continuam na Cloud API. Vale conferir se nenhum template foi reclassificado como marketing pela Meta e se o bot não envia ofertas no meio do atendimento.

### Quando as contas novas deixam de enviar marketing pela Cloud API?

Contas criadas a partir de 13 de abril de 2027 já não podem enviar mensagens de marketing pela Cloud API. Contas criadas antes dessa data podem enviar até 13 de outubro de 2027.

### Quanto tempo leva para migrar para a Marketing Messages API?

A Meta estima cerca de duas semanas para a maioria das integrações. O prazo real depende de quantos templates e fluxos a empresa tem e de como o envio está organizado no sistema.

### Quem usa uma plataforma de atendimento precisa fazer alguma coisa?

Normalmente a migração técnica fica com o fornecedor da plataforma. Ainda assim, pergunte como e quando ela vai acontecer, se haverá mudança de custo e se as campanhas atuais continuam funcionando.

### Empresas brasileiras precisam pagar a API do WhatsApp em reais?

Contas elegíveis com país de faturamento Brasil precisam migrar a cobrança para reais até 30 de junho de 2027, segundo a página de preços da Meta. Depois disso, as mensagens dessas contas deixam de ser entregues se a migração não for feita.

## Resumo e próximo passo

Em 2027, o WhatsApp separa de vez o atendimento do marketing: o primeiro continua na Cloud API, e o segundo vai para a Marketing Messages API. Para a maioria das empresas, a mudança é pequena se for feita com calma, e arriscada se ficar para a véspera.

Quer saber se a sua integração com o WhatsApp precisa mudar? [Fale com a Kafé Apps](/contato) e conte como você envia mensagens hoje.

## Fontes

- Meta for Developers: [Sunsetting marketing messages on the Cloud API](https://developers.facebook.com/blog/post/2026/10/21/sunsetting-marketing-messages-on-the-cloud-api/)
- Meta for Developers: [Marketing Messages API for WhatsApp, visão geral](https://developers.facebook.com/documentation/business-messaging/whatsapp/marketing-messages/overview)
- Meta for Developers: [Marketing Messages API for WhatsApp, changelog](https://developers.facebook.com/documentation/business-messaging/whatsapp/marketing-messages/changelog)
- Meta for Developers: [Preços da plataforma do WhatsApp Business](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
