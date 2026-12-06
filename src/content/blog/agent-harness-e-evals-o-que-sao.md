---
title: 'Agent harness e evals: o que exigir de um agente de IA'
description: 'Harness e evals explicados sem jargão para quem vai contratar um agente de IA de atendimento ou de rotina: o que são, um exemplo completo e um checklist.'
date: 2026-12-16
author: 'Equipe Kafé Apps'
tags: ['agentes de ia', 'inteligência artificial', 'atendimento', 'contratação']
draft: true
approved: true
---

Quem vai contratar um agente de IA para atender clientes, fazer triagem de pedidos ou cuidar de tarefas de rotina começa a ouvir duas palavras em inglês nas propostas: harness e evals. Elas não são detalhe técnico. São justamente as partes que decidem se o agente vai trabalhar bem no seu negócio ou se vai dar desconto que ninguém autorizou.

**O agent harness é tudo o que envolve o modelo de IA para que ele trabalhe como agente: instruções, ferramentas, permissões, memória e registros. Os evals são testes para sistemas de IA, com uma entrada e uma regra para corrigir a resposta, repetidos a cada mudança. Pense no harness como o manual, o crachá e o supervisor do agente, e nos evals como a prova do período de experiência, refeita sempre que algo muda. Ao contratar, exija os dois: um conjunto de testes com casos reais, critérios escritos, limites de permissão e regras claras para passar a conversa a um humano.**

## O que é o harness, sem jargão

O modelo de IA, sozinho, só gera texto. Para atender um cliente, ele precisa consultar pedidos, saber a política de trocas, registrar o atendimento e, às vezes, parar e chamar uma pessoa. Tudo isso é o harness, que a Anthropic define como ["o sistema que permite a um modelo agir como agente"](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

Pela metáfora do funcionário novo:

- **O manual:** as instruções, as políticas da empresa e o que o agente pode ou não prometer.
- **O crachá:** as ferramentas e as permissões. Quais sistemas ele acessa, se só consulta ou também altera, e até que valor.
- **O supervisor:** os registros de tudo o que o agente fez, os limites de custo e as regras para passar o caso a um humano.

O [Technology Radar da Thoughtworks](https://www.thoughtworks.com/radar) de novembro de 2026 resume bem o ponto que interessa a quem contrata: o harness é um ativo vivo, que precisa de dono e de manutenção contínua. Não é algo que se configura uma vez e se esquece.

## O que são evals

Eval é ["um teste para um sistema de IA: dar uma entrada e aplicar uma lógica de correção à saída"](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Na prática, é uma lista de situações com a resposta ou o comportamento esperado, que roda antes de o agente entrar no ar e de novo a cada mudança de modelo, de instruções ou de ferramentas.

### Por que não basta testar uma vez

Um sistema comum dá sempre a mesma resposta para a mesma entrada. A IA, não: a OpenAI lembra que [modelos às vezes produzem saídas diferentes para a mesma entrada](https://developers.openai.com/api/docs/guides/evaluation-best-practices). Por isso, os evals medem taxas: em quantos casos o agente acerta, e com que consistência.

Para um agente que fala com clientes, a consistência pesa mais do que o acerto ocasional. A Anthropic chama de pass^k a medida de que **todas** as k tentativas da mesma tarefa deram certo: se o agente acerta 9 em cada 10 vezes, o cliente que conversar com ele dez vezes vai encontrar o erro.

### Quem corrige a prova

Os evals podem ser corrigidos de três formas, segundo a Anthropic:

- **Por código:** regras objetivas, como "consultou o pedido certo?" ou "o reembolso ficou abaixo do limite?".
- **Por outro modelo de IA:** para avaliar tom, clareza e se a resposta seguiu a política. Precisa ser calibrado com avaliações humanas, como recomenda a OpenAI.
- **Por pessoas:** uma amostra revisada por quem conhece o negócio, que também serve para calibrar os outros dois.

E um alerta: [agentes tendem a ser otimistas ao avaliar o próprio trabalho](https://www.anthropic.com/engineering/harness-design-long-running-apps). Quem executa não deve ser quem corrige.

## Um exemplo completo: agente de atendimento de um e-commerce

| Elemento | No exemplo |
| --- | --- |
| Casos de teste | 40 conversas tiradas de atendimentos reais, com os dados pessoais removidos: atraso de entrega, troca, cupom que não funcionou, cliente irritado |
| Critérios de aprovação | A informação veio do sistema, e não da imaginação do agente; nada foi prometido fora da política; o caso foi passado a um humano quando devia |
| Correção | Por código (ferramenta certa, valores dentro do limite), por modelo (tom e clareza) e uma amostra semanal lida pela coordenação do atendimento |
| Permissões | Consultar pedidos e rastreio livremente; gerar cupom até um valor definido; cancelar pedido e reembolso acima do limite só com uma pessoa |
| Quando passa para um humano | Depois de falhas repetidas na mesma conversa e em qualquer ação sensível ou irreversível |
| O que acompanhar | Resolução sem humano, passagens corretas para humanos, custo e tempo por conversa |

As regras de permissão seguem o [guia de agentes da OpenAI](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf), que recomenda classificar cada ferramenta por risco, considerando se ela só lê ou também altera dados, se a ação pode ser desfeita e qual o impacto financeiro. O mesmo guia indica dois gatilhos para chamar uma pessoa: ultrapassar um limite de falhas e ações de alto risco, como cancelar pedidos, autorizar reembolsos altos ou fazer pagamentos.

Os dados de atendimento são dados pessoais. Os casos de teste precisam ser anonimizados, e o projeto deve seguir o que explicamos no guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

## Como começar sem um projeto enorme

A Anthropic recomenda começar com ["20 a 50 tarefas simples, tiradas de falhas reais"](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Não é preciso um laboratório: os atendimentos que hoje dão errado, ou que a sua equipe acha difíceis, já são o primeiro conjunto de testes. A OpenAI acrescenta: [registre tudo desde o desenvolvimento](https://developers.openai.com/api/docs/guides/evaluation-best-practices), para garimpar bons casos nos registros.

Dois cuidados práticos:

- **Leia as conversas.** Segundo a Anthropic, não dá para saber se os corretores estão funcionando sem ler as transcrições. Uma nota alta com respostas ruins é sinal de prova mal feita.
- **Fuja da avaliação "no olho".** A OpenAI chama de antipadrão os testes baseados em impressão, como conversar com o agente algumas vezes e achar que está bom.

## Os evals não acabam quando o agente entra no ar

Cada mudança de modelo, de instruções ou de ferramenta pode quebrar o que funcionava. Por isso existem os evals de regressão, os testes do que já funcionava, que segundo a Anthropic devem ficar perto de 100% de aprovação. E as conversas reais em produção viram casos novos para o conjunto de testes.

Também vale saber que as ferramentas mudam. A OpenAI [encerrou a sua API e o painel de evals em 30 de novembro de 2026](https://developers.openai.com/api/docs/guides/evals), e a Microsoft mantém [vários dos seus avaliadores de agentes em fase de prévia](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators), que ela própria não recomenda para produção. Por isso, o conjunto de testes deve ficar com a sua empresa, num formato que não dependa de uma única ferramenta.

## Checklist para quem vai contratar um agente

1. **Conjunto de testes com casos reais** do seu negócio, de 20 a 50 para começar.
2. **Critério de aprovação escrito,** incluindo consistência, e não só acerto.
3. **Quem corrige e como,** com calibragem por pessoas que conhecem o negócio.
4. **Leitura periódica das conversas,** e não só dos painéis de nota.
5. **Limites de custo e de tempo de resposta,** com alerta e teto. Detalhamos isso no guia de [custos de IA](/blog/custos-de-ia-orcamento-e-roi).
6. **Permissões por ferramenta** e gatilhos claros para passar a conversa a um humano.
7. **Monitoramento em produção,** com os casos novos voltando para os testes.
8. **Reavaliação a cada troca** de modelo, instruções ou ferramentas.
9. **De quem são os testes e o harness** no fim do contrato, e como eles serão entregues.

> **Quer um agente de IA que siga as regras do seu negócio?** Conte o que ele precisa fazer, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps trabalha com harness e evals

Nos projetos de [IA aplicada e agentes](/servicos/inteligencia-artificial), o conjunto de testes começa no Discovery da nossa [Metodologia 4Ds](/metodo), com casos reais do cliente, e as permissões são definidas junto com o responsável pela área. O conjunto de testes, as instruções e as configurações do agente ficam no repositório do cliente, para que ele possa trocar de modelo, ou de fornecedor, sem começar do zero.

Um exemplo: um e-commerce de suplementos nos pediu um agente para responder às dúvidas sobre pedidos. Montamos com a equipe de atendimento 35 casos tirados de conversas reais, com os dados pessoais removidos. Na primeira rodada, o agente acertava a maioria, mas, em alguns casos, oferecia cupom de desconto para clientes irritados, coisa que a política da loja não previa. Esses casos viraram testes obrigatórios, a permissão de gerar cupom foi retirada do agente e passou a exigir uma pessoa. Só depois de passar em todos os casos, repetidas vezes, o agente entrou no ar, primeiro em parte das conversas.

## Perguntas frequentes

### O que é agent harness?

É tudo o que envolve o modelo de IA para que ele trabalhe como agente: instruções, ferramentas, permissões, memória e registros. A Anthropic o define como o sistema que permite a um modelo agir como agente.

### O que são evals de IA?

São testes para sistemas de IA: uma entrada e uma regra para corrigir a saída, repetidos a cada mudança de modelo, instruções ou ferramentas. Como a IA pode responder diferente à mesma pergunta, os evals medem taxa de acerto e consistência.

### Qual a diferença entre evals e testes de software comuns?

Um sistema comum responde sempre igual à mesma entrada; a IA, não. Por isso, os evals rodam cada caso mais de uma vez, medem taxas e usam também correção por outro modelo e por pessoas, além das regras objetivas.

### Quantos casos de teste preciso para começar?

A Anthropic sugere de 20 a 50 tarefas simples, tiradas de falhas reais. Os atendimentos que hoje dão errado, ou que a equipe considera difíceis, são um bom ponto de partida.

### Quando o agente de IA deve passar a conversa para um humano?

Segundo o guia de agentes da OpenAI, em dois casos: quando ultrapassa um limite de falhas e em ações de alto risco, sensíveis ou irreversíveis, como cancelar pedidos, autorizar reembolsos altos ou fazer pagamentos.

### Os evals acabam quando o agente entra no ar?

Não. Os testes de regressão devem continuar perto de 100% de aprovação a cada mudança, e as conversas reais em produção viram casos novos para o conjunto de testes.

## Resumo e próximo passo

O harness é o manual, o crachá e o supervisor do agente. Os evals são a prova do período de experiência, refeita a cada mudança. Ao contratar um agente de IA, peça casos de teste reais, critérios escritos, permissões limitadas, regras para passar a conversa a um humano e a garantia de que os testes e as configurações ficam com a sua empresa.

Quer avaliar um agente para o seu negócio? [Fale com a Kafé Apps](/contato).

## Fontes

- Anthropic: [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) e [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- OpenAI: [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), [Evals](https://developers.openai.com/api/docs/guides/evals) e [A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Microsoft Learn: [Agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators)
- Thoughtworks: [Technology Radar](https://www.thoughtworks.com/radar)
