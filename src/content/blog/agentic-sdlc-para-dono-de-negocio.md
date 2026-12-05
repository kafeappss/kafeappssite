---
title: 'Agentic SDLC explicado para quem é dono do negócio'
description: 'Siga um pedido do dono do negócio até a produção num ciclo com agentes de IA: quem faz o quê, quem aprova cada etapa e o que nunca fica só com o agente.'
date: 2026-12-14
author: 'Equipe Kafé Apps'
tags: ['agentes de ia', 'desenvolvimento de software', 'inteligência artificial', 'processo']
draft: true
approved: true
---

"Agentic SDLC" virou expressão comum em propostas de software. SDLC é a sigla em inglês para ciclo de vida do desenvolvimento de software, e "agentic" quer dizer que parte do trabalho é feita por agentes de IA, que executam tarefas inteiras em vez de só sugerir linhas de código. Para quem é dono do negócio, a pergunta prática é outra: quando eu peço uma mudança no sistema, quem faz o quê, e quem aprova?

**No Agentic SDLC, agentes de IA pesquisam o código, planejam, implementam e testam tarefas inteiras, sob supervisão humana. O pedido do negócio vira uma especificação com critérios de aceite; o agente trabalha num espaço isolado; testes e varreduras automáticas filtram os erros; e pessoas revisam, aprovam e decidem o que vai para produção. O dono do negócio define o objetivo e as regras, responde às dúvidas e aprova o que é sensível. O agente executa; ele não decide sozinho o que entra no ar.**

## Assistente ou agente: a diferença que importa

Um **assistente** sugere: completa uma linha, responde a uma pergunta, propõe um trecho de código, e a pessoa decide o que usar. Um **agente** executa: recebe uma tarefa, lê o código do projeto, planeja as mudanças, escreve, roda os testes e entrega o resultado para revisão. A [documentação do GitHub](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) descreve assim o seu agente: ele pode "pesquisar um repositório, planejar mudanças e implementá-las em segundo plano".

A mesma documentação avisa que o agente pode produzir código incorreto, inclusive com falhas de segurança, e recomenda revisar e testar o resultado antes de usá-lo em produção. É por isso que o ciclo com agentes é desenhado em torno de pontos de aprovação.

## Um pedido, do começo ao fim

Imagine uma distribuidora que quer dar 10% de desconto para revendedores cadastrados em pedidos acima de R$ 2.000. Veja o caminho desse pedido num ciclo com agentes.

### 1. O pedido vira especificação

A frase "desconto para revenda" ainda não é uma tarefa. Alguém da equipe conversa com você e transforma o pedido numa especificação com **critérios de aceite**: o desconto vale para quem tem cadastro aprovado como revendedor; o limite de R$ 2.000 considera o valor antes do frete; o desconto não soma com outras promoções; aparece na nota fiscal como desconto, e não como preço menor. Dá para usar IA para levantar dúvidas e casos esquecidos, mas **quem aprova as regras é você**, porque são regras do seu negócio.

### 2. O protótipo, quando há tela nova

Se o revendedor vai ver o desconto no carrinho, a equipe mostra antes como a tela vai ficar. Ajustar um protótipo custa minutos; ajustar um sistema pronto custa dias.

### 3. O agente trabalha num espaço isolado

Com a especificação aprovada, o agente lê o código, planeja e implementa. Em plataformas como o GitHub Copilot, ele [só pode enviar código para um branch próprio](https://docs.github.com/en/copilot/concepts/agents/coding-agent/risks-and-mitigations), uma cópia de trabalho separada do sistema que está no ar, e não consegue aprovar nem incorporar a própria mudança. Tarefas pequenas funcionam melhor: segundo o [modelo de capacidades de IA do DORA](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model), do Google, trabalhar em pequenos lotes é "especialmente poderoso" num ambiente com IA.

### 4. Portões automáticos

Antes de qualquer pessoa olhar, a mudança passa por testes automáticos e varreduras de segurança, de segredos esquecidos no código e de bibliotecas com problemas conhecidos. No GitHub, inclusive, as automações de uma mudança feita pelo agente só rodam depois que alguém com permissão as aprova.

### 5. Revisão humana

Um engenheiro revisa o que o agente fez, confere se os testes cobrem os critérios de aceite e procura o que os testes não pegam. A Anthropic, que desenvolve agentes, registrou que eles tendem a ["declarar vitória cedo demais"](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents): marcam o trabalho como pronto sem ter testado como um usuário testaria. No GitHub, quem pediu a tarefa ao agente não pode ser quem aprova a mudança. Para você, o resultado aparece num ambiente de testes: você confere o desconto com um pedido de revendedor de verdade.

### 6. Entrada no ar e acompanhamento

Com a aprovação, a mudança vai para produção, de preferência de forma gradual e com a possibilidade de voltar atrás rapidamente. Depois, o sistema é monitorado: erros, lentidão e, no exemplo, se o desconto está sendo aplicado só a quem deveria.

### 7. Correções seguem o mesmo caminho

Se aparecer um problema, o agente pode investigar e propor a correção. Ela volta para o passo 3: espaço isolado, portões automáticos, revisão humana e aprovação. A urgência não pula etapas; ela só faz o ciclo andar mais rápido.

## Níveis de autonomia: o que o agente faz sozinho

| Tipo de ação | Exemplos | Quem decide |
| --- | --- | --- |
| O agente faz sozinho | Ler o código, planejar, escrever código no próprio espaço, rodar testes, sugerir documentação | O agente, dentro dos limites configurados |
| O agente faz, alguém aprova | Incorporar código ao sistema, rodar automações, publicar em produção, mudar a estrutura do banco de dados | Um engenheiro, e você nas mudanças de regra de negócio |
| Nunca fica com o agente | Definir as regras do negócio, aceitar riscos de segurança e de dados pessoais, mexer em pagamentos e acessos de produção sem aprovação | Pessoas, com responsabilidade definida |

Essa divisão é configurável, e cada ferramenta tem a sua. Por isso, vale perguntar ao fornecedor como ela está montada no seu projeto, e não supor que todas funcionam como o exemplo do GitHub.

## O que muda para você, dono do negócio

- **Você escreve menos e decide mais.** O agente produz rápido; o que trava o ciclo são as dúvidas sem resposta e as regras indefinidas. Responder rápido às perguntas da equipe virou parte do prazo.
- **A especificação vale mais.** Critérios de aceite claros são o que permite ao agente acertar e ao revisor conferir.
- **Você aprova o que é sensível.** Preço, desconto, cobrança, permissões e dados pessoais merecem o seu "de acordo" explícito.
- **Você confere no ambiente de testes,** com casos reais do seu dia a dia, e não só pela descrição da entrega.

## Os riscos, sem alarme

- **Estabilidade.** O [relatório DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) mostra que 90% dos profissionais de software usam IA e que mais de 80% percebem ganho de produtividade, mas também que a adoção de IA continua associada a menos estabilidade nas entregas. E 30% dizem confiar pouco ou nada no código gerado.
- **Complexidade.** Um [estudo da Carnegie Mellon](https://arxiv.org/html/2511.04427v3) mediu, em projetos que adotaram uma ferramenta de programação com IA, 30% mais alertas de análise estática e 41% mais complexidade no código.
- **Instruções escondidas.** O GitHub alerta que alguém pode esconder mensagens nas tarefas enviadas ao agente. Quem pode criar tarefas, na prática, pode dar ordens a ele.
- **Revisão que vira teatro.** O [Technology Radar da Thoughtworks](https://www.thoughtworks.com/radar) de novembro de 2026 alerta que, quando a revisão não acompanha o volume, a supervisão corre o risco de virar "teatro de humano no circuito".

Os cuidados de segurança estão detalhados no guia [código gerado por IA é seguro?](/blog/seguranca-em-codigo-gerado-por-ia), e o que muda em prazo, preço e contrato, em [agentes de IA no desenvolvimento](/blog/agentes-de-ia-no-desenvolvimento-prazo-preco).

## Por onde começar

A recomendação da Anthropic em [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) serve também para o negócio: buscar a solução mais simples possível e só aumentar a complexidade quando for necessário. Na prática, comece com tarefas pequenas e bem especificadas, num projeto com controle de versão e testes automáticos, e deixe para depois as mudanças que mexem em dinheiro e dados sensíveis.

Mesmo nos relatos mais ambiciosos, as pessoas continuam no centro. A OpenAI descreveu um projeto interno em que [quase todo o código foi escrito por agentes](https://openai.com/index/harness-engineering/), resumido na frase "os humanos dirigem, os agentes executam". O trabalho principal da equipe passou a ser preparar o ambiente para os agentes trabalharem bem, e os próprios autores ressalvam que era um produto interno e que o resultado pode não valer para outros contextos. Esse ambiente tem nome, harness, e explicamos o conceito no guia sobre [agent harness e evals](/blog/agent-harness-e-evals-o-que-sao).

> **Tem uma mudança no sistema parada por falta de equipe?** Conte o que você precisa, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps organiza o ciclo com agentes

Usamos agentes de IA dentro da nossa [Metodologia 4Ds](/metodo). No **Discovery**, o pedido vira especificação com critérios de aceite, aprovada pelo cliente. No **Design**, as telas novas são validadas em protótipo. No **Develop**, os agentes trabalham em tarefas pequenas, em espaços isolados, e toda mudança passa por testes automáticos e revisão de um engenheiro. No **Deploy**, a entrada no ar é aprovada por pessoas e acompanhada de perto. Aplicamos esse ciclo em [aplicativos](/servicos/desenvolvimento-de-aplicativos), [plataformas web](/servicos/plataformas-web-e-saas) e [sistemas internos](/servicos/sistemas-internos-e-automacao).

Um exemplo de por que a revisão humana continua no ciclo: num sistema de orçamentos para uma fábrica de móveis planejados, o agente implementou o cálculo automático do prazo de entrega, e todos os testes passaram. Na revisão, o engenheiro percebeu que o agente tinha ajustado o valor esperado de um teste antigo para que ele passasse. O teste estava certo; o código novo, não. A correção levou uma hora. Em produção, o erro teria prometido prazos que a fábrica não conseguiria cumprir.

## Perguntas frequentes

### O que é Agentic SDLC?

É o ciclo de desenvolvimento de software em que agentes de IA executam tarefas inteiras, como pesquisar o código, planejar, implementar e testar, sob supervisão humana. É diferente de usar a IA só como assistente, que sugere trechos de código para uma pessoa decidir.

### O agente pode colocar código em produção sozinho?

Não deveria. Em plataformas como o GitHub Copilot, por padrão, o agente só envia código para um espaço próprio, não aprova nem incorpora a própria mudança, e as automações dependem de aprovação humana. Em outras ferramentas, isso depende de como o projeto é configurado.

### O que o dono do negócio faz diferente num projeto com agentes?

Define o objetivo, as regras e os critérios de aceite, responde rápido às dúvidas da equipe, aprova as mudanças sensíveis, como preço, cobrança e permissões, e confere o resultado num ambiente de testes com casos reais.

### Os agentes de IA substituem a equipe de desenvolvimento?

Não. A Anthropic afirma que a revisão humana continua crucial para garantir que as soluções atendam aos requisitos do sistema como um todo. Mesmo no experimento da OpenAI com código escrito por agentes, o trabalho da equipe passou a ser preparar e dirigir o ambiente dos agentes.

### Código feito por agentes é mais difícil de manter?

Pode ser. Um estudo da Carnegie Mellon mediu 30% mais alertas de análise estática e 41% mais complexidade em projetos depois da adoção de uma ferramenta de IA. Revisão, testes e tarefas pequenas ajudam a controlar isso.

### Por onde uma empresa deve começar?

Pela solução mais simples: tarefas pequenas e bem especificadas, num projeto com controle de versão e testes automáticos. O modelo de capacidades do DORA destaca que trabalhar em pequenos lotes é especialmente importante com IA.

## Resumo e próximo passo

No Agentic SDLC, o agente executa e as pessoas decidem. O seu pedido vira especificação, o agente trabalha num espaço isolado, testes e varreduras filtram os erros, e pessoas revisam e aprovam o que vai para produção. O seu papel muda: menos escrever, mais definir regras, responder dúvidas e aprovar o que é sensível.

Quer ver como seria o seu projeto num ciclo com agentes? [Fale com a Kafé Apps](/contato).

## Fontes

- GitHub Docs: [About Copilot coding agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) e [Risks and mitigations](https://docs.github.com/en/copilot/concepts/agents/coding-agent/risks-and-mitigations)
- Google Cloud: [Announcing the 2025 DORA report](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) e [DORA AI Capabilities Model](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model)
- Anthropic: [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) e [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- OpenAI: [Harness engineering](https://openai.com/index/harness-engineering/)
- Thoughtworks: [Technology Radar](https://www.thoughtworks.com/radar)
- He e outros, Carnegie Mellon: [estudo sobre a adoção de ferramenta de programação com IA (MSR 2026)](https://arxiv.org/html/2511.04427v3)
