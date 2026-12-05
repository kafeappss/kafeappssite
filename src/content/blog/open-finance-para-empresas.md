---
title: 'Open Finance para empresas: o que dá para construir'
description: 'Quem pode usar as APIs do Open Finance, o que a Resolução Conjunta 21 mudou, o que dá para construir com dados e pagamentos e como desenhar o produto.'
date: 2026-12-10
author: 'Equipe Kafé Apps'
tags: ['open finance', 'pix', 'pagamentos', 'integração']
draft: true
approved: true
---

Em novembro de 2026, o governo divulgou que [novas regras reforçam a segurança e ampliam o uso do Open Finance por empresas](https://www.gov.br/fazenda/pt-br/composicao/orgaos/orgaos-colegiados/crsfn/acesso-a-informacao/noticias/2026/novas-regras-reforcam-seguranca-e-ampliam-uso-do-open-finance-por-clientes-pessoas-juridicas). Logo depois, vieram as manchetes sobre transferências automáticas entre bancos. Para quem tem um sistema de gestão, um e-commerce ou um SaaS, a pergunta prática quase nunca é respondida: a minha empresa pode chamar essas APIs? E, se não pode, o que dá para construir?

**Uma empresa comum não chama as APIs do Open Finance diretamente. Quem participa são instituições autorizadas pelo Banco Central; as demais empresas usam o Open Finance como parceiras de uma instituição, com regras rígidas desde a Resolução Conjunta 21, de outubro de 2026, ou contratando uma instituição ou plataforma que já participa. Com isso, dá para construir conciliação automática com dados bancários, checkout com Pix sem sair do app, transferências automáticas entre contas da própria empresa e cobrança recorrente, sempre com consentimento do cliente, prazo definido e sem repassar os dados a terceiros.**

## O que é o Open Finance, em uma frase

É o sistema em que o cliente autoriza o compartilhamento dos próprios dados e o início de pagamentos entre instituições financeiras. Nas palavras do [Banco Central](https://www.bcb.gov.br/estabilidadefinanceira/openfinance): "É você quem decide qual dado quer compartilhar, com qual instituição e por quanto tempo." Ele cobre três frentes: dados (contas, saldos, extratos, cartões, crédito), iniciação de pagamentos e, desde o fim de 2025, portabilidade de crédito.

## Quem pode chamar as APIs

| Caminho | O que é | O que exige |
| --- | --- | --- |
| Ser uma instituição autorizada | Banco, instituição de pagamento ou iniciador de pagamento (ITP) | Autorização do Banco Central: a instituição de pagamento [precisa pedir autorização](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=80) antes de prestar o serviço |
| Ser entidade parceira de uma instituição | Empresa não autorizada que recebe dados por meio de uma instituição participante, chamada de integradora | Capacidade técnica atestada por auditor independente registrado na CVM, ao menos uma vez por ano, e consentimento do cliente específico para o parceiro |
| Atuar só como operador da instituição | Empresa que trata os dados apenas em nome da instituição, como prestadora de serviço, no sentido da LGPD | Contrato de operador; não pode usar os dados para produto próprio |

Na prática, a maioria dos sistemas de gestão, e-commerces e SaaS entra pelo segundo ou terceiro caminho, ou contrata um ITP ou uma plataforma de dados que já participa. Ser instituição autorizada só faz sentido para quem quer ter o negócio financeiro em si.

## O que a Resolução Conjunta 21 mudou

A [Resolução Conjunta nº 21](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=21), de 22 de outubro de 2026, publicada no Diário Oficial em 26 de outubro e em vigor desde então, mudou três pontos que importam para empresas.

### Regras claras para os parceiros

A resolução criou as figuras da **instituição integradora** e da **entidade parceira**. O parceiro não autorizado precisa de auditoria técnica anual por auditor registrado na CVM, e o cliente dá o consentimento para aquele parceiro, no ambiente da instituição integradora. O contrato de parceria proíbe:

- Repassar a terceiros os dados recebidos.
- Passar o contrato adiante para outra empresa.
- Fazer engenharia reversa.

Os dados derivados, como notas ou pontuações que identificam o cliente, também entram na regra. E os dados devem ser excluídos quando a finalidade acaba. A única exceção ao repasse é para quem atua exclusivamente como operador.

Segundo o diretor Gilneu Vivan, do Banco Central, citado na [notícia oficial](https://www.gov.br/fazenda/pt-br/composicao/orgaos/orgaos-colegiados/crsfn/acesso-a-informacao/noticias/2026/novas-regras-reforcam-seguranca-e-ampliam-uso-do-open-finance-por-clientes-pessoas-juridicas), a mudança dá "mais clareza às responsabilidades de cada participante" e reforça "as salvaguardas para o uso dos dados".

### Aprovação separada do pedido, pensada para empresas

A resolução criou o **fluxo de aprovação desacoplado**: o pedido é feito num lugar e a aprovação acontece depois, no banco do cliente, sem redirecionamento automático. As etapas podem acontecer em momentos diferentes e por pessoas diferentes. Numa empresa, isso permite que o financeiro prepare um pagamento no sistema de gestão e o sócio aprove no aplicativo do banco. Mas atenção: o fluxo ainda depende de regulamentação específica, ou seja, a regra existe, mas ainda não está disponível para uso.

### Empresas já eram clientes

Um esclarecimento: pessoas jurídicas já eram clientes do Open Finance desde a [regra original, de 2020](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=1). O que a resolução de 2026 trouxe foram ferramentas e responsabilidades mais adequadas ao uso empresarial, e não a permissão para empresas participarem.

## O que dá para construir

| Produto | O que usa do Open Finance | Caminho mais comum |
| --- | --- | --- |
| Conciliação automática de recebimentos | Dados de extrato e saldo, com consentimento da empresa cliente | Plataforma de dados parceira de uma instituição |
| Checkout com Pix sem sair do app ou do site | Iniciação de pagamento pela jornada sem redirecionamento | Contrato com um ITP |
| Tesouraria que move dinheiro entre contas da empresa | Transferências Inteligentes, entre contas do mesmo titular em bancos diferentes | Contrato com um ITP |
| Cobrança recorrente | Pix Automático | Banco ou instituição que oferece o serviço ao recebedor |
| Análise de crédito com dados consentidos | Dados de contas e crédito | Instituição autorizada ou parceiro, sem repassar notas a terceiros |
| Portabilidade de crédito | Fluxo próprio do Open Finance | Só instituições autorizadas |

A mecânica do Pix Automático, com prazos, jornadas e régua de cobrança, está no guia [Pix Automático para cobrança recorrente](/blog/pix-automatico-cobranca-recorrente-whatsapp).

### Pix sem redirecionamento

Na [jornada sem redirecionamento](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=406), o cliente vincula a conta uma vez e, depois, paga sem ser levado ao aplicativo do banco a cada compra. Ela tem duas etapas, a vinculação da conta e a transação de pagamento, e o consentimento pode valer por até cinco anos, segundo o manual de iniciação de pagamentos do Banco Central. Desde abril de 2026, todas as instituições detentoras de conta que participam obrigatoriamente do Pix precisam oferecer essa jornada ao público.

### Transferências Inteligentes

O mesmo manual descreve as Transferências Inteligentes, que permitem a transferência automática de dinheiro entre contas do mesmo cliente em instituições diferentes, a partir do consentimento. Para uma empresa com contas em vários bancos, é o caminho para manter o saldo onde ele é necessário sem fazer transferências à mão. As notícias sobre "transferências automáticas entre bancos" de novembro tratam de soluções construídas sobre esse recurso, e não de uma nova modalidade de pagamento criada pelo Banco Central.

## Como desenhar um produto que usa o Open Finance

- **Consentimento com prazo e revogação visíveis.** O cliente precisa ver o que autorizou, por quanto tempo, e conseguir cancelar.
- **Só o dado necessário.** Peça as permissões que o produto realmente usa.
- **Exclusão ao fim da finalidade,** como exige a Resolução Conjunta 21, e conforme a LGPD. Veja o guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).
- **Nenhum reuso em outro produto.** O dado recebido para conciliar pagamentos não pode virar base de marketing.
- **Registros para auditoria,** de quem consultou o quê e quando.
- **Integrações robustas:** avisos de pagamento processados uma única vez, filas e novas tentativas, como explicamos em [integração de sistemas](/blog/integracao-de-sistemas-api-erp-crm).

> **Quer conciliar recebimentos ou oferecer Pix sem redirecionamento no seu sistema?** Conte o seu cenário, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps trabalha com Open Finance

A Kafé Apps não é instituição financeira nem de pagamento. O nosso trabalho é integrar o seu sistema a quem é: ITPs, bancos e plataformas de dados parceiras, escolhidos conforme o produto. Na etapa de Discovery da nossa [Metodologia 4Ds](/metodo), mapeamos o papel de cada empresa na operação, o que exige contrato, o que exige consentimento do cliente e quais dados podem ser guardados, antes de escrever código para [plataformas web](/servicos/plataformas-web-e-saas) e [sistemas internos](/servicos/sistemas-internos-e-automacao).

Um exemplo: uma distribuidora de embalagens que vende para outras empresas tinha uma pessoa dedicada a conferir, todas as manhãs, os extratos de três bancos contra os pedidos faturados. Integramos o sistema de gestão a uma plataforma de dados parceira, com o consentimento da própria distribuidora, e a conciliação passou a acontecer várias vezes ao dia, com a pessoa cuidando só das divergências. Na segunda fase, o portal de pedidos ganhou o pagamento por Pix sem redirecionamento, por meio de um ITP contratado pela distribuidora, para os clientes que compram toda semana.

## Perguntas frequentes

### Qualquer empresa pode acessar as APIs do Open Finance?

Não diretamente. Participam as instituições autorizadas pelo Banco Central. Uma empresa não autorizada pode receber dados como entidade parceira de uma instituição integradora, com auditoria anual e consentimento próprio, ou atuar só como operadora em nome de uma instituição.

### Preciso de licença para iniciar pagamentos pelo Open Finance?

Para prestar o serviço de iniciação de pagamentos, sim: a instituição precisa de autorização do Banco Central como ITP. Quem não tem a licença contrata um ITP e integra o próprio sistema a ele.

### A minha empresa, como pessoa jurídica, pode usar o Open Finance?

Sim, e já podia desde as regras de 2020, que incluíam pessoas jurídicas como clientes. A Resolução Conjunta 21, de 2026, trouxe o fluxo de aprovação desacoplado, útil para empresas, mas ele ainda depende de regulamentação específica.

### O que são as Transferências Inteligentes?

São transferências automáticas de dinheiro entre contas do mesmo cliente em instituições diferentes, feitas a partir de um consentimento. Estão descritas no manual de iniciação de pagamentos do Banco Central.

### Posso usar os dados do Open Finance em outro produto ou repassá-los?

Não. A Resolução Conjunta 21 proíbe o parceiro de compartilhar com terceiros os dados recebidos, inclusive notas e pontuações derivadas, e exige a exclusão dos dados quando a finalidade acaba.

### Quanto tempo vale o consentimento do Pix sem redirecionamento?

Até cinco anos, segundo o manual de iniciação de pagamentos do Banco Central. O cliente pode revogar antes, e o sistema precisa refletir essa revogação.

## Resumo e próximo passo

O Open Finance abre espaço para conciliação automática, checkout com Pix sem redirecionamento, tesouraria entre contas e cobrança recorrente. Mas o primeiro passo é saber o papel da sua empresa: instituição autorizada, parceira de uma integradora ou operadora. Com a Resolução Conjunta 21, as regras para parceiros ficaram mais claras e mais rígidas, e os dados não podem ser repassados nem reaproveitados.

Quer desenhar um produto com Open Finance do jeito certo? [Fale com a Kafé Apps](/contato).

## Fontes

- Ministério da Fazenda (CRSFN): [Novas regras reforçam segurança e ampliam uso do Open Finance por clientes pessoas jurídicas](https://www.gov.br/fazenda/pt-br/composicao/orgaos/orgaos-colegiados/crsfn/acesso-a-informacao/noticias/2026/novas-regras-reforcam-seguranca-e-ampliam-uso-do-open-finance-por-clientes-pessoas-juridicas)
- Banco Central: [Open Finance](https://www.bcb.gov.br/estabilidadefinanceira/openfinance), [Resolução Conjunta nº 21](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=21), [Resolução Conjunta nº 1](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=1), [Resolução BCB nº 80](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=80), [Resolução BCB nº 406](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=406) e [Instrução Normativa BCB nº 759](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=759)
