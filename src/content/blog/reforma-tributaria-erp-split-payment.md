---
title: 'Reforma tributária no ERP: CBS, IBS e split payment'
description: 'Em 2027 a CBS começa a ser cobrada e o split payment entra em testes. Veja o que o ERP da sua empresa precisa mudar na reforma tributária, e quando.'
date: 2026-12-07
tags: ['reforma tributária', 'erp', 'split payment', 'integração de sistemas']
draft: true
approved: true
---

A reforma tributária saiu do papel e entrou nos sistemas. Em 2026, as notas fiscais ganharam campos novos para o IBS e a CBS. Em 2027, a CBS passa a ser cobrada de verdade e o PIS e a Cofins deixam de existir. E, no meio disso, o split payment promete mudar a forma como o dinheiro das vendas chega à conta da empresa. Para quem tem um ERP antigo ou um sistema feito sob medida, a pergunta é: o que precisa mudar, e até quando?

**Com a reforma tributária, o ERP precisa destacar IBS e CBS nas notas, classificar cada item pelas novas tabelas, controlar créditos e conviver com os tributos antigos até 2032. Em 2027 a CBS passa a ser cobrada, e o split payment, que separa o imposto no momento do pagamento, está em testes e ainda não tem data oficial de obrigatoriedade.** Quanto antes o sistema estiver preparado, menor o risco de nota rejeitada, cobrança em dobro ou crédito perdido.

> Este artigo explica o impacto nos sistemas. Ele não substitui a orientação do seu contador ou da sua consultoria tributária.

## O calendário da reforma tributária

As datas principais estão na própria Constituição, inseridas pela [Emenda Constitucional nº 132/2023](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm) no Ato das Disposições Constitucionais Transitórias (ADCT):

| Ano | O que acontece |
| --- | --- |
| 2026 | Ano de teste: CBS de 0,9% e IBS de 0,1%, com o valor compensado com PIS e Cofins |
| 2027 | A CBS passa a ser cobrada, PIS e Cofins são extintos e o IPI vai a zero, exceto para produtos da Zona Franca de Manaus |
| 2027 e 2028 | IBS de 0,05% estadual e 0,05% municipal |
| 2029 a 2032 | ICMS e ISS caem para 9/10, 8/10, 7/10 e 6/10 das alíquotas de hoje, ano a ano |
| 2033 | ICMS e ISS são extintos |

Os detalhes de cada tributo estão na [Lei Complementar nº 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm), que segue recebendo regulamentação. Só em dezembro de 2026, o governo federal e o Comitê Gestor do IBS publicaram ajustes no regulamento, um programa de conformidade para 2027 e uma nota técnica que [amplia a flexibilidade na implementação](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/nota-tecnica-amplia-flexibilidade-para-implementacao-da-reforma-tributaria) das novas regras da NF-e. Ou seja: as regras ainda estão se mexendo, e o sistema precisa acompanhar.

## O que é o split payment

Hoje, quando um cliente paga, o dinheiro entra inteiro na conta da empresa, que depois apura e recolhe os tributos. Com o split payment, previsto na LC 214/2025, a instituição de pagamento separa a parte do IBS e da CBS **no momento da liquidação** e a envia direto ao Fisco. A empresa recebe o valor líquido.

Onde está o split payment hoje:

- **Testes em andamento.** Segundo [comunicado da Receita Federal](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/comunicado-5), os testes de conexão entre instituições de pagamento e a plataforma pública começaram em 15 de outubro de 2026, sem efeito sobre operações reais.
- **Projeção do setor financeiro.** A [Fin, confederação das instituições financeiras](https://fin.org.br/fin-preve-split-payment-em-98-das-operacoes-entre-empresas-ate-outubro-de-2027/), prevê que o split esteja disponível para 98% das operações entre empresas (B2B) até outubro de 2027, com testes por meio de pagamento ao longo do ano. É uma estimativa de alcance dos meios de pagamento, não uma data de obrigatoriedade.
- **Obrigatoriedade sem data oficial.** A imprensa noticiou que a obrigatoriedade no B2B ficaria para 2028, mas não encontramos uma data oficial publicada pela Receita até a data deste artigo.

Para a empresa, a consequência prática é no caixa: parte do valor de cada venda deixa de passar pela conta. O fluxo de caixa e a conciliação precisam ser planejados com o valor líquido.

## O que muda no ERP

### Campos novos nas notas fiscais

NF-e, NFC-e, CT-e e NFS-e passam a ter grupos de IBS e CBS por item. O sistema precisa preencher esses campos corretamente em todos os tipos de documento que a empresa emite, inclusive devoluções e notas de ajuste.

### Classificação tributária de cada item

Cada produto ou serviço recebe um código de situação tributária e uma classificação tributária própria do IBS e da CBS. Essas tabelas foram atualizadas várias vezes desde 2025. Por isso, a boa prática é guardar as tabelas como dados versionados, com data de vigência, e não fixá-las no código.

### Cálculo e preço

O IBS e a CBS são calculados "por fora", sem entrar na própria base de cálculo, como define a LC 214/2025. O sistema precisa calcular, destacar e somar esses valores do jeito previsto nas notas técnicas, sem cobrar o tributo duas vezes nem esquecer de cobrá-lo. Vale revisar também como as tabelas de preço e os contratos tratam os tributos.

### Créditos

No novo modelo, a empresa do regime regular aproveita créditos de IBS e CBS das compras. Pela LC 214/2025, o crédito depende do documento fiscal eletrônico e, como regra, do pagamento do tributo na etapa anterior. O sistema precisa controlar o estado de cada crédito: a apropriar, apropriado, suspenso ou estornado.

### Dois sistemas ao mesmo tempo até 2032

Entre 2027 e 2032, convivem os tributos novos (CBS e IBS) e os antigos que ainda existem (ICMS e ISS, em redução). O ERP precisa calcular e apurar os dois regimes em paralelo, com regras que mudam a cada ano.

### Caixa, conciliação e pagamentos

Com o split payment, a conciliação passa a separar valor bruto, tributo retido e valor líquido em cada recebimento. Integrações com bancos e meios de pagamento precisam trazer essa informação, e o contas a receber precisa mostrá-la.

## Checklist do ERP para a reforma tributária

- O sistema emite NF-e, NFC-e, CT-e e NFS-e com os grupos de IBS e CBS.
- Os itens têm classificação tributária revisada, com as tabelas guardadas por vigência.
- O cálculo foi testado em homologação, inclusive devoluções e cancelamentos.
- O controle de créditos de IBS e CBS existe e mostra o estado de cada crédito.
- O ERP consegue apurar os regimes antigo e novo em paralelo até 2032.
- O fluxo de caixa e a conciliação estão prontos para receber valores líquidos com o split payment.
- Alguém acompanha as notas técnicas e atualizações das regras, com prazo para aplicá-las.
- O contador validou as regras do seu setor e do seu regime tributário.

> **O seu sistema foi feito sob medida?** A adaptação à reforma é um projeto, e começa por um diagnóstico do que ele emite e calcula hoje. [Fale com a Kafé Apps](/contato).

## ERP de mercado ou sistema próprio: quem faz o quê

- **ERP de mercado:** a adaptação vem nas atualizações do fornecedor. Confira se a sua versão está atualizada, se o contrato cobre essas mudanças e quais configurações ficam por conta da sua empresa.
- **Sistema próprio ou sob medida:** a adaptação é um projeto. Comece pelo diagnóstico (que documentos emite, quantos itens, quais integrações), priorize a emissão correta das notas e depois evolua créditos, apuração e caixa.
- **[Integrações](/blog/integracao-de-sistemas-api-erp-crm) em volta do ERP:** e-commerce, marketplaces, PDV e sistemas de cobrança também calculam ou enviam valores. Não basta atualizar o ERP se a loja virtual continua mandando o pedido no formato antigo.

## Como a Kafé Apps ajuda na adaptação

Na Kafé Apps, trabalhamos com [sistemas internos e automação](/servicos/sistemas-internos-e-automacao) e com integrações entre ERPs, lojas, bancos e APIs de governo. Para a reforma tributária, começamos por um diagnóstico do que o sistema emite e calcula hoje, organizamos as regras como dados versionados e testamos tudo em homologação antes de ir para produção. Em sistemas sob medida, também preparamos a conciliação e o fluxo de caixa para o split payment.

Na prática, o que temos visto nos sistemas que acompanhamos é que o maior trabalho não está no cálculo, e sim nos cadastros. Ao revisar o sistema de vendas de um cliente do varejo para os novos campos de IBS e CBS, encontramos produtos com classificação fiscal desatualizada e regras de imposto escritas direto no código, espalhadas em vários pontos. Começamos centralizando essas regras numa tabela com data de vigência, para que as mudanças de 2027 em diante sejam uma atualização de dados, e não uma nova rodada de programação.

## Perguntas frequentes

### Quando a CBS começa a ser cobrada?

Em 2027. Pela Emenda Constitucional nº 132/2023, a CBS passa a ser cobrada em 2027, quando o PIS e a Cofins são extintos. Em 2026, a CBS teve alíquota de teste de 0,9%, compensada com essas contribuições.

### O split payment já é obrigatório?

Não. Os testes entre instituições de pagamento e a plataforma pública começaram em 15 de outubro de 2026, e a Receita Federal ainda não publicou uma data de obrigatoriedade. O setor financeiro projeta disponibilidade para a maioria das operações entre empresas até outubro de 2027.

### O que o ERP precisa mudar na reforma tributária?

Destacar IBS e CBS nas notas fiscais, classificar cada item pelas novas tabelas, calcular os tributos corretamente, controlar créditos, apurar os regimes antigo e novo em paralelo até 2032 e preparar a conciliação para receber valores líquidos com o split payment.

### Até quando ICMS e ISS vão existir?

Até 2032. Entre 2029 e 2032, as alíquotas caem para 9/10, 8/10, 7/10 e 6/10 das atuais, e os dois impostos são extintos a partir de 2033, conforme a Emenda Constitucional nº 132/2023.

### O split payment vale para Pix entre pessoas físicas?

Segundo a Fin, que representa as instituições financeiras, a projeção de disponibilidade considera operações entre empresas, e transferências entre pessoas físicas ficam de fora. O mecanismo não cria um tributo novo sobre o Pix.

### Preciso trocar de ERP por causa da reforma tributária?

Não necessariamente. ERPs de mercado devem trazer as mudanças nas atualizações. Sistemas próprios precisam de um projeto de adaptação. Em ambos os casos, confira a versão em uso, as integrações em volta e o plano para acompanhar as novas regras.

## Resumo e próximo passo

A reforma tributária é uma mudança de vários anos, e o sistema da empresa está no centro dela. Em 2027 a CBS passa a valer de verdade, o split payment avança nos testes e as regras continuam sendo ajustadas. Quem organizar o ERP agora, com regras versionadas e integrações testadas, atravessa a transição com menos susto.

Quer um diagnóstico do seu sistema para a reforma tributária? [Fale com a Kafé Apps](/contato).

## Fontes

- Planalto: [Emenda Constitucional nº 132/2023](https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm)
- Planalto: [Lei Complementar nº 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm)
- Receita Federal: [Comunicado sobre os testes do split payment](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/comunicado-5)
- Receita Federal: [Nota Técnica amplia flexibilidade para implementação da Reforma Tributária](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/nota-tecnica-amplia-flexibilidade-para-implementacao-da-reforma-tributaria)
- Fin: [Fin prevê split payment em 98% das operações entre empresas até outubro de 2027](https://fin.org.br/fin-preve-split-payment-em-98-das-operacoes-entre-empresas-ate-outubro-de-2027/)
