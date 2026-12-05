---
title: 'Dashboard de indicadores: o que medir e como construir'
description: 'Como montar um dashboard de indicadores útil: comece pelas reuniões, escolha poucos KPIs por área, dê uma ficha a cada um e use dados que nascem no sistema.'
date: 2026-12-13
author: 'Equipe Kafé Apps'
tags: ['dashboard', 'indicadores', 'gestão', 'sistemas internos']
draft: true
approved: true
---

Quase toda empresa já teve um dashboard bonito que ninguém abria. Muitos gráficos coloridos, números que não batiam com o financeiro e uma pergunta sem resposta na reunião: "e o que a gente faz com isso?". O problema raramente é a ferramenta. É começar pelo gráfico, e não pela decisão.

**Um bom dashboard de indicadores começa pelas decisões que a empresa toma toda semana ou todo mês: para cada reunião recorrente, escolha de 3 a 5 indicadores, dê a cada um uma ficha (a pergunta que responde, a fórmula, a fonte, a frequência, o responsável e a meta), mostre quando os dados foram atualizados e alimente o painel com dados que nascem no sistema da empresa, e não em planilhas copiadas à mão.** A ferramenta vem depois, e muitas vezes o painel pode ficar dentro do próprio sistema.

## O que é um dashboard de indicadores

É uma tela que responde, de relance, às perguntas que a empresa faz com frequência: estamos vendendo o esperado? O caixa aguenta o mês? Os pedidos estão saindo no prazo? Ele não substitui os relatórios detalhados. Serve para mostrar o que mudou e onde olhar com mais cuidado.

Um indicador (ou KPI) é um número acompanhado ao longo do tempo, com uma meta ou uma faixa aceitável. Faturamento do mês é um dado; faturamento do mês comparado com a meta e com o mesmo mês do ano passado é um indicador.

## Comece pela reunião, não pelo gráfico

O jeito mais prático de decidir o que entra no painel é olhar para as reuniões que já acontecem:

- **A reunião comercial da semana** pede vendas, propostas em aberto e conversão.
- **O fechamento do mês** pede faturamento, margem, inadimplência e caixa projetado.
- **A conversa diária da operação** pede pedidos atrasados, gargalos e chamados abertos.

Uma tela para cada reunião, com as perguntas que ela precisa responder. O que não é usado em nenhuma reunião provavelmente não precisa estar no painel. Como lembra o [Sebrae/SC](https://www.sebrae-sc.com.br/blog/metas-e-indicadores), só dá para gerenciar o que se mede, e só se mede o que foi definido.

## Quantos indicadores colocar

Poucos. O [Sebrae/RN recomenda começar com 3 a 5 indicadores](https://blog.rn.sebrae.com.br/indicadores-de-desempenho-para-mei/) e reservar um tempo fixo na semana para revisá-los. Painel com 30 números vira papel de parede: ninguém sabe qual importa, e nenhum gera ação.

Uma boa combinação junta **indicadores de resultado**, que mostram onde a empresa chegou (vendas, lucro), com **indicadores de processo**, que mostram o que leva até lá (propostas enviadas, prazo de entrega). O de resultado diz se há um problema; o de processo diz onde ele está.

## Indicadores por área

| Área | Indicador | Como calcular |
| --- | --- | --- |
| Vendas | Ticket médio | Faturamento do período dividido pelo número de vendas |
| Vendas | Taxa de conversão | Vendas fechadas divididas pelas propostas ou oportunidades |
| Vendas | Crescimento | Faturamento do mês comparado com o mês anterior e com o mesmo mês do ano passado |
| Financeiro | Margem | Receita menos custos, dividida pela receita |
| Financeiro | Inadimplência | Valor vencido e não pago dividido pelo total a receber no período |
| Financeiro | Caixa projetado | Saldo atual mais o que entra menos o que sai nas próximas semanas |
| Operação | Pedidos no prazo | Pedidos entregues no prazo divididos pelo total de pedidos entregues |
| Operação | Tempo por etapa | Tempo médio que um pedido passa em cada etapa do processo |
| Atendimento | Tempo de primeira resposta | Tempo médio entre o contato do cliente e a primeira resposta |
| Clientes | Retenção | Clientes do período anterior que voltaram a comprar, divididos pelo total de clientes do período anterior |
| Clientes | Custo de aquisição (CAC) | Gasto com marketing e vendas dividido pelo número de clientes novos |

Não precisa de todos. Escolha os que respondem às perguntas das suas reuniões.

## A ficha de cada indicador

Boa parte das discussões em reunião não é sobre o resultado, e sim sobre o número: "esse faturamento inclui as devoluções?". A solução é uma ficha para cada indicador, combinada antes de construir o painel. Um exemplo:

| Campo | Exemplo: inadimplência |
| --- | --- |
| Pergunta que responde | Quanto do que deveríamos ter recebido está atrasado? |
| Fórmula | Valor vencido há mais de 5 dias e não pago, dividido pelo total com vencimento no mês |
| Fonte | Contas a receber do sistema de gestão |
| Frequência | Semanal |
| Responsável | Gerente financeiro |
| Meta ou faixa | Até 3%; acima de 5% vira alerta |
| O que fazer fora da faixa | Revisar a régua de cobrança e os clientes com mais atraso |

A última linha é a mais importante. Indicador que não tem uma ação combinada para quando sai da faixa é só curiosidade.

## De onde vêm os dados

É aqui que a maioria dos dashboards falha. Se o painel é alimentado por planilhas exportadas e coladas à mão toda semana, ele herda todos os erros delas, e estudos mostram que [planilhas erram mais do que parece](/blog/sinais-de-que-a-planilha-nao-aguenta-mais). Além disso, alguém gasta horas montando o painel, e ele fica velho no dia seguinte.

O melhor dado para um indicador é o que **nasce no sistema**: a venda registrada no sistema de vendas, o pagamento confirmado pelo banco, o pedido que muda de etapa quando alguém clica em "despachado". Quando os dados estão espalhados em várias ferramentas, o primeiro trabalho é integrá-las, definindo qual sistema é o dono de cada dado, como explicamos no guia de [integração de sistemas via API](/blog/integracao-de-sistemas-api-erp-crm).

Duas regras simples evitam desconfiança:

- **Mostre no painel quando cada dado foi atualizado.** Um número de ontem tratado como de hoje gera decisão errada.
- **No lançamento, confira o painel com os relatórios que a empresa já usa.** Se os números não batem, descubra o porquê antes de aposentar o relatório antigo.

## Tempo real? Quase nunca

Tempo real é caro e raramente necessário. Defina a frequência indicador por indicador: o caixa pode ser acompanhado diariamente ou toda semana, o lucro faz sentido por mês, e a retenção, por mês ou trimestre. Tempo real vale para a operação que reage na hora, como uma fila de pedidos ou de atendimento.

## Ferramenta de BI ou painel dentro do sistema?

- **Uma ferramenta de BI pronta** (como Power BI, Looker Studio ou Metabase) atende bem painéis internos quando os dados já estão organizados num banco de dados ou num sistema com boa exportação.
- **Um painel dentro do próprio sistema** faz mais sentido quando os clientes ou parceiros também vão ver os números, quando as permissões são complexas (cada gerente vê só a própria unidade) ou quando o painel precisa gerar ação, como um botão para cobrar um cliente atrasado direto da tela.

Nos dois casos, o trabalho mais pesado não é desenhar gráficos: é organizar e integrar os dados.

## Dados pessoais no painel

Um painel que mostra o nome e o histórico de cada cliente está tratando dados pessoais. Pelo princípio da necessidade da LGPD ([artigo 6º, III](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)), use números agregados sempre que possível e mostre dados individuais só para quem precisa deles para trabalhar, com permissão por perfil. Veja mais no guia sobre [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

## Os erros mais comuns

- Começar pelos gráficos, e não pelas perguntas das reuniões.
- Indicador sem fórmula combinada nem responsável.
- Painel alimentado por planilhas montadas à mão.
- Pedir tempo real para tudo.
- Indicadores demais e nenhuma ação combinada.
- Confundir faturamento com lucro.
- Lançar o painel sem uma rotina de uso: se ninguém abre na reunião, ninguém abre depois.

> **Quer um painel com números em que a equipe confie?** Conte quais decisões ele precisa apoiar, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps constrói dashboards

Na Kafé Apps, os painéis nascem junto com os [sistemas internos](/servicos/sistemas-internos-e-automacao) e as [plataformas web](/servicos/plataformas-web-e-saas) que desenvolvemos, porque é ali que os dados nascem. No Discovery da nossa [Metodologia 4Ds](/metodo), começamos pelas reuniões da empresa e montamos as fichas dos indicadores antes de desenhar qualquer tela. Quando um BI pronto resolve, dizemos isso e preparamos os dados para ele.

Um exemplo: uma rede de lavanderias com cinco unidades recebia, toda segunda-feira, uma planilha de cada gerente. Os números nunca batiam, porque cada unidade contava "pedido entregue" de um jeito. O sistema de pedidos que construímos para as lojas já registrava cada etapa, da coleta à entrega, então o painel não precisou de planilha nenhuma. Começamos com quatro indicadores para a reunião semanal: pedidos por unidade, ticket médio, entregas no prazo e retrabalho, todos com ficha e atualizados toda madrugada. A reunião de segunda deixou de discutir de quem era o número certo e passou a discutir por que uma unidade atrasava mais que as outras.

## Perguntas frequentes

### O que colocar em um dashboard de indicadores?

Os indicadores que respondem às perguntas das reuniões recorrentes da empresa, como vendas, margem, inadimplência, caixa projetado, pedidos no prazo e tempo de atendimento. Cada um deve ter fórmula, fonte, frequência, responsável e meta definidos antes de entrar no painel.

### Quantos indicadores um dashboard deve ter?

Poucos. O Sebrae recomenda começar com 3 a 5 indicadores e revisá-los com uma rotina fixa. É melhor uma tela enxuta por reunião do que um painel com dezenas de números que ninguém acompanha.

### O dashboard precisa ser em tempo real?

Raramente. A frequência deve ser definida para cada indicador: o caixa pode ser diário ou semanal, o lucro mensal e a retenção mensal ou trimestral. O tempo real vale para a operação que precisa reagir na hora, como filas de pedidos ou de atendimento.

### Preciso de uma ferramenta de BI paga?

Nem sempre. Ferramentas de BI prontas atendem bem painéis internos quando os dados já estão organizados. Um painel dentro do próprio sistema faz mais sentido quando clientes também vão acessá-lo, quando as permissões são complexas ou quando o painel precisa gerar ações.

### Como garantir que os números do dashboard estão certos?

Com uma ficha para cada indicador, dados que vêm direto do sistema em vez de planilhas montadas à mão, a data da última atualização visível no painel e uma conferência com os relatórios atuais da empresa durante o lançamento.

### Dashboard com dados de clientes precisa seguir a LGPD?

Sim. Pelo princípio da necessidade, o painel deve mostrar números agregados sempre que possível e dados individuais só para quem precisa deles para trabalhar, com controle de acesso por perfil.

## Resumo e próximo passo

Um dashboard útil começa pelas reuniões e pelas decisões, e não pelos gráficos. Escolha poucos indicadores, dê uma ficha a cada um, alimente o painel com dados que nascem no sistema e mostre quando foram atualizados. Assim a reunião discute o que fazer, e não qual número está certo.

Quer um painel ligado aos dados reais da sua empresa? [Fale com a Kafé Apps](/contato).

## Fontes

- Sebrae/RN: [Indicadores de desempenho para MEI](https://blog.rn.sebrae.com.br/indicadores-de-desempenho-para-mei/)
- Sebrae/SC: [Metas e indicadores](https://www.sebrae-sc.com.br/blog/metas-e-indicadores)
- Planalto: [Lei nº 13.709/2018 (LGPD), texto compilado](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
