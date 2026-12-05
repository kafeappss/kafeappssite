---
title: 'Custos de IA: como controlar a conta e provar o retorno'
description: 'Como a conta de uma IA no seu sistema se forma, cinco formas de baixá-la, por que alerta não é limite e como calcular o retorno pelo custo por resultado.'
date: 2026-12-15
author: 'Equipe Kafé Apps'
tags: ['inteligência artificial', 'custos', 'roi', 'gestão']
draft: true
approved: true
---

O piloto de IA funcionou, a equipe gostou e a funcionalidade foi para produção. No fim do mês, chega uma fatura três vezes maior do que a prevista, e ninguém consegue dizer qual parte do sistema gastou o quê. É uma história comum, e quase sempre evitável. O custo de uma IA dentro do sistema não é o do projeto que a construiu: é a conta mensal de uso, que cresce com cada cliente, cada pergunta e cada documento.

**Para controlar os custos de IA, entenda que a conta é cobrada por volume de texto processado (tokens), com a resposta custando mais que a pergunta; escolha o modelo certo para cada tarefa, use cache e processamento em lote, enxugue o que é enviado e configure um teto rígido de gasto, porque alerta não bloqueia nada. Para provar o retorno, meça a situação antes, some todos os custos (não só a API) e acompanhe o custo por resultado bem-sucedido.**

## Como a conta de uma IA se forma

As APIs de IA cobram por **tokens**, pedaços de palavras. Tudo o que o sistema envia ao modelo (instruções, histórico, documentos) é entrada; tudo o que o modelo escreve é saída. Os preços são por milhão de tokens, e a saída custa mais.

Um exemplo da [tabela oficial da Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), em dezembro de 2026: o Claude Opus 5.5 custava US$ 4 por milhão de tokens de entrada e US$ 20 por milhão de saída; o Claude Haiku 5.5, modelo menor, US$ 0,10 e US$ 0,50. São 40 vezes de diferença entre dois modelos do mesmo fornecedor.

Três detalhes que pegam muita gente:

- **O raciocínio também é cobrado.** Nos modelos que "pensam" antes de responder, esse raciocínio entra como saída. O Google, por exemplo, informa que o [preço de saída inclui os tokens de raciocínio](https://aistudio.google.com/docs/pricing).
- **Ferramentas têm preço próprio.** Uma busca na web feita pelo modelo, por exemplo, custa à parte: na Anthropic, US$ 10 por mil buscas.
- **Token não é igual entre modelos.** Cada modelo divide o texto de um jeito, e o mesmo texto pode virar mais tokens num modelo novo. Por isso, compare o custo por tarefa, e não o preço por token.

## Os custos que não aparecem na fatura da API

A fatura do fornecedor de IA é só uma parte. O custo total de uma funcionalidade com IA inclui:

- **Hospedagem e infraestrutura** do sistema que chama a IA.
- **Pessoas:** quem revisa as respostas, trata as exceções e acompanha a qualidade.
- **Manutenção:** ajustar instruções, trocar de modelo quando um novo sai ou um antigo é descontinuado, refazer os testes.
- **Monitoramento:** registrar o consumo e a qualidade de cada funcionalidade.

## Cinco formas de baixar a conta

### 1. O modelo certo para cada tarefa

Classificar um e-mail, extrair um CPF ou resumir um texto curto raramente precisa do modelo mais caro. Use o modelo maior onde ele faz diferença e o menor no resto, medindo a qualidade nos dois casos.

### 2. Cache para o que se repete

Quando toda chamada envia o mesmo trecho inicial (as instruções, um manual, o catálogo de produtos), o cache evita pagar o preço cheio de novo. Na Anthropic, ler do cache custa 10% do preço normal de entrada na maioria dos modelos, mas gravar no cache custa 25% a mais (ou o dobro, no cache de uma hora). Na [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching), o cache é automático e o desconto chega a 95%. O desconto vale só para a parte repetida, não para a conta toda.

### 3. Lote para o que não é urgente

Relatórios noturnos, classificação de documentos antigos, geração de conteúdo em massa: o processamento em lote custa metade do preço na Anthropic, na OpenAI e no Google. Na [OpenAI](https://developers.openai.com/api/docs/guides/batch), cada lote fica pronto em até 24 horas.

### 4. Enviar menos e pedir menos

Mandar o histórico inteiro da conversa ou o documento completo a cada pergunta multiplica a entrada. Envie só o trecho relevante e peça respostas do tamanho necessário.

### 5. Um teto rígido de gasto

Configure um limite que bloqueia o uso ao ser atingido, por projeto ou por chave de acesso, e limites por usuário. A OWASP chama de "Denial of Wallet" o ataque que explora a cobrança por uso para inflar a conta, e recomenda [limitar requisições e cotas por usuário](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/).

## Alerta não é limite

Esse é o erro mais caro. Muitas empresas configuram um "orçamento" e acham que estão protegidas, mas, em vários provedores, o orçamento só manda um aviso:

| Provedor | O que existe | Bloqueia o gasto? |
| --- | --- | --- |
| OpenAI | Alertas de gasto e limite rígido | O alerta [não bloqueia](https://developers.openai.com/api/docs/guides/spend-limits); o limite rígido sim, mas não é instantâneo |
| Google Cloud | Orçamentos com alerta | Um orçamento só com alerta [não limita o uso](https://docs.cloud.google.com/billing/docs/how-to/budgets) |
| Anthropic | Limite de gasto mensal da organização e por workspace | Sim, define um [gasto máximo mensal](https://platform.claude.com/docs/en/api/rate-limits) |

Confira, na sua conta, qual dos dois você configurou.

## Como provar o retorno

1. **Meça antes.** Quanto tempo a tarefa leva hoje, quanto custa, quantos erros acontecem. Sem linha de base, não existe retorno a provar.
2. **Some o custo total:** API, infraestrutura, pessoas e manutenção.
3. **Calcule o custo por resultado bem-sucedido.** A FinOps Foundation resume: [meça o caso de uso, não o token](https://www.finops.org/wg/finops-for-ai-overview/). O que importa é quanto custa cada atendimento resolvido, cada documento processado certo, cada proposta aprovada.
4. **Revise todo mês,** porque volume, preços e modelos mudam.

Uma conta ilustrativa: um assistente responde 3.000 perguntas de clientes por mês. A API custa R$ 600 e a hospedagem, o monitoramento e a revisão humana, R$ 1.400: R$ 2.000 no total. Se 2.000 perguntas são resolvidas sem atendente, o custo por resolução é de R$ 1. Se cada atendimento humano custava R$ 6 em tempo de equipe, são R$ 12.000 que deixam de ser gastos, contra R$ 2.000 de custo: R$ 10.000 por mês de economia. Se só 300 perguntas fossem resolvidas, a mesma conta daria prejuízo. Para acompanhar esses números todo mês, um [dashboard de indicadores](/blog/dashboard-de-indicadores-o-que-medir) ligado ao sistema ajuda.

## E os "95% dos projetos de IA que fracassam"?

O número vem de um relatório do MIT NANDA de 2025, ["The GenAI Divide"](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf), que afirmou que 95% das organizações não estavam tendo retorno com IA generativa. Antes de usar o dado, veja o que ele mediu: o próprio relatório se apresenta como preliminar, baseado em entrevistas e não em balanços, com possível viés de seleção e um período de observação de seis meses que ele mesmo considera curto. Críticos lembraram que [80% das empresas nem chegaram a testar ferramentas próprias](https://80000hours.org/podcast/episodes/ai-workplace-mit-study/).

Outro dado vai na mesma direção, com mais cuidado: num [estudo da IBM com 2.000 CEOs](https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles), só 25% das iniciativas de IA tinham entregado o retorno esperado. A lição não é que IA não funciona, e sim que poucos projetos começam com linha de base, custo total e meta clara.

## O que pedir ao fornecedor

- Uma estimativa do custo de IA por transação **antes** de construir.
- Registro do consumo por funcionalidade, para saber qual parte do sistema gasta o quê.
- A conta da API no nome da sua empresa, com acesso aos relatórios do fornecedor.
- Um teto rígido de gasto configurado, e não só alertas.
- Um relatório mensal com custo total e custo por resultado.

> **Tem uma funcionalidade de IA com a conta fora de controle?** Conte como ela funciona, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa de como reorganizá-la. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps controla custos de IA

Nos projetos de [inteligência artificial](/servicos/inteligencia-artificial) da Kafé Apps, o custo de uso entra no Discovery da nossa [Metodologia 4Ds](/metodo): estimamos o custo por transação antes de construir, escolhemos o modelo por tarefa, configuramos teto rígido e registramos o consumo por funcionalidade desde a primeira versão. Depois do lançamento, o acompanhamento mensal faz parte da evolução contínua.

Um exemplo: uma plataforma de cursos online usava IA para gerar exercícios a partir das aulas e responder dúvidas dos alunos. Em um mês, a conta triplicou. Ao medir por funcionalidade, vimos que cada dúvida enviava a transcrição inteira do curso ao modelo mais caro. Passamos a enviar só o trecho da aula relacionado à pergunta, colocamos as instruções fixas em cache, levamos a geração de exercícios para o processamento em lote durante a noite e usamos um modelo menor para classificar as dúvidas. A conta caiu para cerca de um terço, e um conjunto de perguntas reais, testado antes e depois, mostrou que a qualidade das respostas se manteve.

## Perguntas frequentes

### Como uma API de IA é cobrada?

Por milhão de tokens, que são pedaços de palavras, com entrada e saída cobradas separadamente e a saída mais cara. Em dezembro de 2026, por exemplo, o Claude Opus 5.5 custava US$ 4 por milhão de tokens de entrada e US$ 20 por milhão de saída. Ferramentas, como buscas na web, podem ser cobradas à parte.

### Quanto o cache economiza?

Depende de quanto do texto se repete entre as chamadas. Na Anthropic, ler do cache custa 10% do preço normal de entrada na maioria dos modelos, e gravar custa 25% a mais. Na OpenAI, o cache é automático e o desconto chega a 95%. A economia vale só para a parte repetida.

### O que é processamento em lote?

É enviar pedidos que não precisam de resposta imediata para serem processados de uma vez, com 50% de desconto na Anthropic, na OpenAI e no Google. Na OpenAI, cada lote fica pronto em até 24 horas. Serve para relatórios, classificação de documentos e geração em massa.

### Dá para travar o gasto com IA?

Depende do que for configurado. Alertas e orçamentos só de aviso não bloqueiam o uso. Limites rígidos bloqueiam, como o limite de gasto mensal da Anthropic e o limite rígido da OpenAI, que não é instantâneo. Também vale limitar o uso por usuário dentro do próprio sistema.

### É verdade que 95% dos projetos de IA fracassam?

O número vem de um relatório preliminar do MIT NANDA de 2025, baseado em entrevistas, que mediu retorno em seis meses, e a maioria das empresas nem tinha testado ferramentas próprias. É um dado direcional, não uma taxa de fracasso. Um estudo da IBM indicou que 25% das iniciativas entregaram o retorno esperado.

### Como calcular o retorno de um projeto de IA?

Meça a situação antes, some o custo total (API, infraestrutura, pessoas e manutenção) e calcule o custo por resultado bem-sucedido, como cada atendimento resolvido. Compare com o custo do mesmo resultado sem IA e revise todo mês.

## Resumo e próximo passo

A conta de IA cresce com o uso, e não com o projeto. Para mantê-la sob controle, escolha o modelo por tarefa, use cache e lote, envie só o necessário e configure um teto rígido. Para provar o retorno, meça antes, some tudo e acompanhe o custo por resultado bem-sucedido.

Quer colocar a conta da sua IA em ordem? [Fale com a Kafé Apps](/contato).

## Fontes

- Anthropic: [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) e [Rate limits e spend limits](https://platform.claude.com/docs/en/api/rate-limits)
- OpenAI: [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching), [Batch API](https://developers.openai.com/api/docs/guides/batch) e [Spend limits](https://developers.openai.com/api/docs/guides/spend-limits)
- Google: [Gemini API pricing](https://aistudio.google.com/docs/pricing) e [Cloud Billing budgets](https://docs.cloud.google.com/billing/docs/how-to/budgets)
- OWASP: [LLM10:2025 Unbounded Consumption](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
- FinOps Foundation: [FinOps for AI](https://www.finops.org/wg/finops-for-ai-overview/)
- MIT NANDA: [The GenAI Divide: State of AI in Business 2025](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf) e 80,000 Hours: [análise do estudo](https://80000hours.org/podcast/episodes/ai-workplace-mit-study/)
- IBM: [CEO Study 2025](https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles)
