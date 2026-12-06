---
title: 'IA que escreve código: o que muda para quem contrata'
description: 'Amazon Ergo e Vercel Board mostram que escrever código ficou barato e trocável. Quem contrata deve cuidar de especificação, revisão, dados e portabilidade.'
date: 2026-12-10
author: 'Equipe Kafé Apps'
tags: ['inteligência artificial', 'desenvolvimento de software', 'contratação', 'agentes de ia']
draft: true
approved: true
---

Em menos de duas semanas, dois lançamentos mostraram para onde o desenvolvimento de software está indo. Em 18 de novembro de 2026, a Vercel lançou o Board, um quadro onde pessoas e agentes de IA dividem tarefas. Em 1º de dezembro, a Amazon lançou o Ergo, um modelo de IA para programação com pesos abertos, que qualquer empresa pode baixar e rodar. Para quem contrata software, a notícia não é técnica: é que escrever código está virando um insumo barato e trocável.

**Com modelos abertos como o Amazon Ergo e plataformas de coordenação de agentes como o Vercel Board, escrever código fica mais barato e mais fácil de trocar de fornecedor de IA. O que não fica mais barato é saber o que construir, revisar, proteger os dados e manter o sistema. Para quem contrata, o cuidado muda de lugar: exija especificação clara, revisão humana, saber onde a IA roda e onde ficam os dados, e garanta que o histórico de tarefas, os testes e as configurações dos agentes sejam seus.**

## O que foi lançado, sem exagero

### Amazon Ergo

Segundo o [cartão oficial do modelo na AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html), o Ergo é um modelo de pesos abertos "feito para programação com agentes e trabalho profissional", lançado em 1º de dezembro de 2026, com 1,1 trilhão de parâmetros, dos quais 55 bilhões ativos a cada token. No Amazon Bedrock, custa US$ 1 por milhão de tokens de entrada e US$ 3 por milhão de saída, na rota global.

"Pesos abertos" quer dizer que o modelo pode ser baixado. A [licença](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html) permite rodar, adaptar e usar em produtos comerciais sem custo, e só exige contrato à parte para quem oferecer o modelo como serviço com receita acima de US$ 20 milhões por ano. Não é o mesmo que código aberto: o código e os dados de treino não foram publicados.

Os resultados de desempenho divulgados são medições da própria Amazon. E o cartão do modelo no [Hugging Face](https://huggingface.co/Amazon-FMR/Ergo) é honesto sobre os limites: o Ergo pode produzir "código que parece certo e falha", e a recomendação é revisar as mudanças antes de aceitá-las e testar com os próprios usuários antes de colocar em uso. O relatório de segurança do modelo ainda não tinha sido publicado no lançamento.

### Vercel Board

O Board, segundo a [documentação da Vercel](https://vercel.com/docs/board), é "a camada de comunicação entre as pessoas e os agentes de programação" de uma equipe: os agentes pegam tarefas, registram o que mudaram e esperam respostas das pessoas, com um histórico de tudo o que acontece. A própria Vercel o chama de experimental. Ele é gratuito enquanto for experimental, mas "a Vercel pode cobrar pelo Board no futuro", e comportamento, APIs e limites podem mudar.

Os dados do Board ficam nos Estados Unidos, sem opção de região. Em 30 de novembro, a Vercel passou a permitir [usar um banco de dados próprio](https://vercel.com/changelog/bring-your-own-backend-for-vercel-board), começando pelo Postgres. O kit de desenvolvimento é de código aberto.

## O que fica mais barato, e o que não fica

| Fica mais barato | Não fica mais barato |
| --- | --- |
| Escrever a primeira versão de uma funcionalidade | Saber o que construir e por quê |
| Reescrever e adaptar código existente | Revisar o que a IA escreveu |
| Trocar de modelo de IA | Segurança: em testes da Veracode de 2025, [45% das amostras de código gerado falharam nos testes de segurança](https://www.veracode.com/blog/genai-code-security-report/) |
| Gerar testes e documentação | Manter o sistema ao longo dos anos |

A manutenção merece atenção. Um [estudo da Carnegie Mellon](https://arxiv.org/html/2511.04427v3) sobre projetos que adotaram uma ferramenta de programação com IA encontrou, segundo o resumo do trabalho, 30% mais alertas de análise estática e 41% mais complexidade no código depois da adoção, enquanto o ganho de velocidade se dissipava em dois meses. Código produzido mais rápido também pode envelhecer mais rápido.

## A dependência muda de lugar

Antes, a preocupação era ficar preso a um fornecedor de software. Com modelos de pesos abertos, ficar preso a um modelo de IA específico fica menos provável: dá para trocar ou até hospedar em outro lugar. A dependência nova está na **camada que coordena os agentes**: o histórico de tarefas, os registros do que cada agente fez, as instruções e as configurações.

Se essa camada é experimental, pode passar a ser cobrada, pode mudar as regras e guarda os dados em outro país, ela precisa de um plano. O próprio lançamento do banco de dados próprio no Board mostra que o fornecedor percebeu essa preocupação.

## Onde a IA roda e onde ficam os dados

Para empresas brasileiras, a pergunta "onde isso roda?" tem resposta concreta. No Bedrock, chamadas feitas a partir da região de São Paulo usam o Ergo só pela rota global, sem garantia de processamento no Brasil, segundo o cartão do modelo. E o Board guarda os dados nos Estados Unidos, a menos que se use um banco próprio. Se houver dados pessoais envolvidos, isso precisa passar pela análise de LGPD do projeto, como explicamos no guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

A Vercel também faz dois alertas que valem para qualquer plataforma do tipo: os agentes agem com o acesso de quem os configurou, e os agentes leem as mensagens do quadro como instruções. Quem pode escrever no quadro, na prática, pode dar ordens aos agentes.

## O que perguntar e colocar no contrato

Além das cláusulas de sempre (propriedade do código, confidencialidade, LGPD), que detalhamos no guia sobre [como contratar uma software house](/blog/como-contratar-software-house-contrato-nda-codigo), acrescente:

- **Qual modelo de IA será usado e onde ele roda.**
- **Se dá para trocar de modelo** sem refazer o projeto.
- **De quem são o histórico de tarefas, os registros e as configurações dos agentes,** e como eles serão entregues no fim do contrato.
- **O que acontece se a plataforma de agentes passar a cobrar ou mudar as regras.**
- **Quem pode enviar instruções aos agentes** e onde isso fica registrado.

Os cuidados com a segurança do código estão no guia [código gerado por IA é seguro?](/blog/seguranca-em-codigo-gerado-por-ia), e o que muda em prazo e preço, em [agentes de IA no desenvolvimento](/blog/agentes-de-ia-no-desenvolvimento-prazo-preco).

> **Quer usar o que há de novo em IA sem ficar preso a uma ferramenta?** Conte o seu projeto, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps lida com essas mudanças

Na Kafé Apps, tratamos modelos e plataformas de IA como peças trocáveis. Dentro da nossa [Metodologia 4Ds](/metodo), o que tem valor duradouro fica no repositório do cliente: a especificação, os testes, as instruções e as configurações dos agentes. Escolhemos o modelo por projeto, considerando custo, qualidade e onde os dados podem ser processados, em [aplicativos](/servicos/desenvolvimento-de-aplicativos), [plataformas web](/servicos/plataformas-web-e-saas) e [sistemas internos](/servicos/sistemas-internos-e-automacao).

Um exemplo: no meio do desenvolvimento de uma plataforma para uma rede de academias, surgiu um modelo mais barato para as tarefas de rotina dos agentes. Como a especificação e os testes estavam no repositório do cliente, e não presos a uma ferramenta, bastou rodar os mesmos testes com o modelo novo. Ele passou, a troca foi feita em um dia e o custo de IA do projeto caiu, sem mudar nada no que o cliente via.

## Perguntas frequentes

### O que é o Amazon Ergo?

É um modelo de IA de pesos abertos da Amazon, voltado para programação com agentes, lançado em 1º de dezembro de 2026. Tem 1,1 trilhão de parâmetros, 55 bilhões ativos por token, e está disponível no Amazon Bedrock e para download no Hugging Face.

### Pesos abertos é o mesmo que código aberto?

Não. Pesos abertos significa que o modelo pode ser baixado, executado e adaptado, conforme a licença da Amazon, inclusive em produtos comerciais. O código de treinamento e os dados usados para treinar o modelo não foram publicados.

### O que é o Vercel Board?

É um quadro de mensagens experimental em que pessoas e agentes de programação dividem tarefas, com o histórico de tudo o que acontece. Foi lançado em 18 de novembro de 2026, é gratuito enquanto for experimental e guarda os dados nos Estados Unidos, a menos que se use um banco de dados próprio.

### A IA vai deixar o meu software mais barato?

Pode baratear a escrita do código, mas revisão, segurança, especificação e manutenção continuam custando. O próprio cartão do Ergo recomenda revisar as mudanças antes de aceitá-las e testar com os usuários antes de colocar em uso.

### Posso usar essas ferramentas com dados de clientes brasileiros?

Com análise. No Bedrock, a partir de São Paulo, o Ergo só roda pela rota global, sem garantia de processamento no Brasil, e o Board guarda dados nos Estados Unidos. Se houver dados pessoais, o projeto precisa avaliar isso à luz da LGPD.

### Muda quem é dono do código?

Não por si só: a propriedade continua definida no contrato. Mas surgem novos itens a proteger, como o histórico de tarefas, os registros e as configurações dos agentes, que devem estar no contrato e ser entregues à sua empresa.

## Resumo e próximo passo

Escrever código ficou mais barato e mais fácil de trocar de modelo. O que continua valendo, e custando, é saber o que construir, revisar, proteger os dados e manter. Para quem contrata, o cuidado muda de lugar: especificação, revisão, onde a IA roda e de quem são os registros dos agentes.

Quer conversar sobre como usar essas ferramentas no seu projeto? [Fale com a Kafé Apps](/contato).

## Fontes

- AWS: [Amazon Ergo, cartão do modelo](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) e [licença](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html)
- Hugging Face: [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- Vercel: [Introducing Vercel Board](https://vercel.com/blog/introducing-vercel-board), [documentação do Board](https://vercel.com/docs/board) e [Bring your own backend](https://vercel.com/changelog/bring-your-own-backend-for-vercel-board)
- Veracode: [GenAI Code Security Report (2025)](https://www.veracode.com/blog/genai-code-security-report/)
- He e outros, Carnegie Mellon: [estudo sobre a adoção de ferramenta de programação com IA (MSR 2026)](https://arxiv.org/html/2511.04427v3)
