---
title: 'Como aparecer nas respostas de IA do Google, sem mitos'
description: 'O que o Google diz oficialmente sobre aparecer nos AI Overviews e no AI Mode, os mitos de GEO e AEO, como medir no Search Console e o caso do ChatGPT.'
date: 2026-12-09
author: 'Equipe Kafé Apps'
tags: ['seo', 'inteligência artificial', 'google', 'marketing digital']
draft: true
approved: true
---

Com as respostas de IA ocupando o topo da busca, surgiu um mercado de siglas: GEO, AEO, LLMO. E, com ele, promessas de arquivos especiais, marcações secretas e textos "otimizados para IA". Em dezembro de 2026, o Google consolidou a sua orientação oficial sobre o assunto, e a mensagem é menos mágica do que muita agência gostaria: o que funciona é o bom e velho SEO, com conteúdo que ninguém mais tem.

**Para aparecer nas respostas de IA do Google (AI Overviews e AI Mode), a página precisa estar indexada e apta a aparecer com trecho na busca, o site não pode ter desligado o controle de IA generativa no Search Console e o conteúdo precisa ser original e útil para pessoas. Segundo o Google, não é preciso criar llms.txt, marcação especial, dados estruturados nem dividir o texto em pedaços. O resultado pode ser acompanhado no relatório de IA generativa do Search Console, que desde 1º de dezembro de 2026 mostra cliques e CTR.**

## Para o Google, GEO e AEO são SEO

Em 1º de dezembro de 2026, Danny Sullivan, do Google, escreveu que [a orientação de SEO dada ao longo dos anos continua válida](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) e que nem existe um nome universalmente aceito para a prática. Os [princípios de ranqueamento do Google](https://developers.google.com/search/docs/ranking/principles-for-ranking-results) dizem que as páginas na lista de resultados e os outros resultados, como os AI Overviews, são avaliados pelos mesmos critérios.

Ou seja: não existe um segundo jogo com regras próprias. Quem faz bem o primeiro já está jogando o segundo.

## Mitos e o que o Google diz

| O que se ouve por aí | O que diz o [guia oficial do Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| --- | --- |
| "Você precisa de um arquivo llms.txt" | Não é preciso criar novos arquivos legíveis por máquina, arquivos de texto para IA, marcações ou Markdown para aparecer na Pesquisa |
| "Precisa de um schema especial para IA" | Dados estruturados não são exigidos, e não há marcação schema.org especial para adicionar |
| "Quebre o texto em pedacinhos para a IA entender" | Não há exigência de dividir o conteúdo em pequenos pedaços |
| "Escreva de um jeito próprio para IA" | Não é preciso escrever de um jeito específico só para a busca com IA |
| "Compre menções em outros sites" | Buscar menções não autênticas pela web não ajuda tanto quanto parece |
| "O Google-Extended controla os AI Overviews" | O Google-Extended [não é sinal de ranqueamento nem afeta a inclusão na Pesquisa](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) |

## As três condições reais

1. **A página precisa estar indexada e apta a aparecer com trecho (snippet) na busca.** Se ela não aparece nos resultados comuns, não aparece nas respostas de IA.
2. **O controle de IA generativa no Search Console precisa estar ligado.** Ele já vem ligado: desde 31 de agosto de 2026, o controle está disponível para todos os sites, e quem o desliga [deixa de receber tráfego e impressões desses recursos](https://support.google.com/webmasters/answer/16908024).
3. **O conteúdo não pode estar bloqueado para trechos.** As diretivas nosnippet, max-snippet e data-nosnippet limitam o uso do conteúdo como base das respostas, e noindex tira a página de tudo.

## Como o Google escolhe as fontes

Para montar uma resposta, o modelo faz várias buscas relacionadas ao mesmo tempo, o que o Google chama de "query fan-out", e [sintetiza a resposta com os resultados encontrados](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality). Avaliações automáticas conferem se cada afirmação é sustentada pelas fontes.

Na prática, isso favorece a página que responde bem não só à pergunta principal, mas às perguntas ao redor dela, com fatos que podem ser conferidos. É o oposto de reciclar o que todo mundo já disse: o guia do Google pede, literalmente, para não apenas repetir o que outros já publicaram.

## O que fazer na prática

- **Escreva o que só você sabe:** experiência própria, dados, casos, opinião fundamentada. Conteúdo genérico, que qualquer um poderia ter escrito, é justamente o que a IA não precisa citar.
- **Responda às perguntas reais dos clientes,** de preferência logo no início do texto, e depois aprofunde.
- **Mostre quem escreveu** e de onde vêm os números, com links para as fontes.
- **Use imagens e vídeos próprios** quando ajudam a explicar.
- **Garanta o básico técnico:** páginas que entregam o conteúdo em HTML legível, rápidas, com endereço estável e sem bloqueios acidentais.

E evite o atalho de publicar centenas de páginas quase iguais para cada variação de busca: as [políticas de spam do Google](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content) tratam isso como abuso de conteúdo em escala.

## Como medir: o novo relatório do Search Console

Desde 1º de dezembro de 2026, os [relatórios de desempenho de IA generativa](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) do Search Console mostram **cliques e CTR** dos AI Overviews e do AI Mode; antes, só mostravam impressões. Há também um novo card em Insights, "Generative AI features", com grupos de consultas em alta, em queda e principais, e o **impression share**: a porcentagem das respostas de IA de cada grupo que trouxe pelo menos um link para o seu site. Ele aparece em faixas, só para grupos com mais de 100 impressões, e não mostra consultas individuais.

## E o core update de dezembro?

O Google [pré-anunciou em 24 de novembro de 2026](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X) uma atualização central do algoritmo para dezembro, com foco em entender e ranquear consultas longas e complexas e em resultados personalizados. Até 5 de dezembro, o início ainda não tinha sido anunciado. Duas orientações oficiais valem aqui: atualizações centrais [não miram sites específicos](https://developers.google.com/search/docs/appearance/core-updates), e o Google recomenda esperar pelo menos uma semana depois do fim da atualização antes de analisar os dados do site.

## E o ChatGPT, o Perplexity e o Claude?

As outras IAs usam robôs próprios, e cada empresa separa o robô que busca páginas para citar do robô que coleta dados para treinar modelos:

| Empresa | Robô de busca (para ser citado) | Robô de treino |
| --- | --- | --- |
| OpenAI | [OAI-SearchBot](https://developers.openai.com/api/docs/bots), para aparecer na busca do ChatGPT | GPTBot |
| Perplexity | [PerplexityBot](https://docs.perplexity.ai/guides/bots), que não é usado para treinar modelos | (não usa o PerplexityBot para treino) |
| Anthropic | [Claude-SearchBot](https://support.claude.com/en/articles/8896518) | ClaudeBot |

São controles independentes no arquivo robots.txt: dá para bloquear o treino e continuar aparecendo na busca, desde que o robô de busca esteja liberado. A OpenAI e a Perplexity informam que mudanças no robots.txt levam até 24 horas para valer.

## O que pedir a quem faz o seu site

- Páginas que entregam o conteúdo em HTML, e não só depois de rodar JavaScript no navegador.
- Acesso ao Search Console no nome da sua empresa, e não da agência.
- Um robots.txt que não bloqueie, por engano, o Google e os robôs de busca das outras IAs.
- Nenhuma diretiva nosnippet ou noindex esquecida em páginas importantes.

> **O seu site não aparece nem na busca comum?** Conte como ele foi feito, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa para resolver. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps faz no próprio site

Este site é o nosso laboratório. As páginas são geradas em HTML, o robots.txt libera os robôs de busca, e cada artigo do blog responde à pergunta principal logo no começo, cita fontes oficiais e reúne as dúvidas que os clientes realmente fazem. Também publicamos um arquivo llms.txt, como índice do conteúdo, sabendo que o Google diz que ele não é necessário: não prometemos efeito dele em nenhuma IA. Aplicamos o mesmo cuidado nas [plataformas web](/servicos/plataformas-web-e-saas) e no [design de produtos](/servicos/ux-ui-design) que desenvolvemos.

Um exemplo: um escritório de contabilidade nos procurou depois de contratar um "pacote GEO" de uma agência. Tinham sido criadas centenas de páginas quase iguais, uma para cada bairro da cidade, e o site carregava todo o texto por JavaScript, o que fazia as páginas chegarem praticamente vazias aos robôs. Juntamos as páginas repetidas, passamos a gerar o conteúdo em HTML e escrevemos, com os contadores, guias sobre as dúvidas que mais chegavam ao escritório, com a experiência deles. O escritório agora acompanha no novo relatório do Search Console as consultas em que aparece nas respostas de IA.

## Perguntas frequentes

### Preciso de llms.txt para aparecer no AI Overviews?

Não. O guia oficial do Google diz que não é preciso criar novos arquivos legíveis por máquina, arquivos de texto para IA, marcações ou Markdown para aparecer na Pesquisa, incluindo as respostas de IA.

### Preciso de dados estruturados ou schema especial para a IA do Google?

Não. Segundo o Google, dados estruturados não são exigidos para a busca com IA generativa, e não existe marcação schema.org especial para isso. Eles continuam úteis para outros recursos da busca.

### GEO e AEO são diferentes de SEO?

Para o Google, não na prática: a orientação de SEO continua válida, e os AI Overviews são avaliados pelos mesmos critérios dos outros resultados. O próprio Google diz que não existe um termo universalmente aceito para a prática.

### Como saber se o meu site aparece nas respostas de IA do Google?

Pelo relatório de desempenho de IA generativa do Search Console, que desde 1º de dezembro de 2026 mostra impressões, cliques e CTR dos AI Overviews e do AI Mode, e pelo card de Insights com o impression share por grupo de consultas.

### O core update de dezembro de 2026 já começou?

O Google o pré-anunciou em 24 de novembro para dezembro de 2026, e até 5 de dezembro o início não tinha sido anunciado no painel de status. Depois que ele terminar, o Google recomenda esperar pelo menos uma semana antes de analisar os dados do site.

### Bloquear o GPTBot tira o meu site do ChatGPT?

Não necessariamente. O GPTBot coleta dados para treino, e o OAI-SearchBot busca páginas para a busca do ChatGPT. São controles independentes: para aparecer na busca do ChatGPT, basta manter o OAI-SearchBot liberado.

## Resumo e próximo passo

Não há atalho secreto para as respostas de IA do Google. Página indexada e apta a trechos, controle de IA ligado no Search Console e conteúdo original e útil, medido no novo relatório. Para as outras IAs, libere os robôs de busca que você quer, separados dos robôs de treino.

Quer um site que a busca, com ou sem IA, consiga ler? [Fale com a Kafé Apps](/contato).

## Fontes

- Google Search Central: [Guia de otimização para IA](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Controles de IA](https://developers.google.com/search/docs/fundamentals/gen-ai-controls), [Atribuição e factualidade](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) e [Princípios de ranqueamento](https://developers.google.com/search/docs/ranking/principles-for-ranking-results)
- Google Search Central Blog: [The AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) e [Search generative AI insights](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)
- Google: [Controle de IA generativa no Search Console](https://support.google.com/webmasters/answer/16908024), [core update de dezembro de 2026](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X), [Core updates](https://developers.google.com/search/docs/appearance/core-updates) e [Políticas de spam](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content)
- OpenAI: [Bots](https://developers.openai.com/api/docs/bots); Perplexity: [Bots](https://docs.perplexity.ai/guides/bots); Anthropic: [Robôs da Anthropic](https://support.claude.com/en/articles/8896518)
