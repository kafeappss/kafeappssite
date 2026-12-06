---
title: 'Código gerado por IA é seguro? O que exigir do fornecedor'
description: 'Os riscos do código gerado por IA, o que os estudos mostram e as evidências que você pode exigir da software house a cada entrega, sem ler uma linha.'
date: 2026-12-14
author: 'Equipe Kafé Apps'
tags: ['segurança da informação', 'inteligência artificial', 'desenvolvimento de software', 'contratação']
draft: true
approved: true
---

Hoje, boa parte do código de qualquer projeto passa por uma ferramenta de IA. Para quem contrata, a pergunta é inevitável: esse código é seguro? A resposta honesta é que depende menos de quem escreveu, pessoa ou máquina, e mais do que acontece com o código antes de ele chegar ao seu sistema. E isso dá para cobrar, mesmo sem saber programar.

**Código gerado por IA não é seguro nem inseguro por natureza: em testes sem revisão humana, a Veracode encontrou falhas de segurança em 38% das tarefas em outubro de 2026. O que protege o seu sistema é o processo em volta. Exija do fornecedor uma política de uso de IA no projeto, revisão humana de cada alteração, varreduras automáticas de código, dependências e chaves expostas, conferência das bibliotecas sugeridas pela IA, testes que não sejam só do próprio agente e o inventário de componentes (SBOM) na entrega.**

## O que os estudos mostram

A Veracode, empresa de testes de segurança, avalia com frequência o código que os modelos de IA escrevem em tarefas padronizadas, sem pedir cuidado especial com segurança e sem revisão humana:

- **Em 2025,** o código gerado [introduziu vulnerabilidades em 45% dos casos](https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/), em 80 tarefas testadas em mais de 100 modelos. A empresa concluiu que os modelos estavam acertando mais o código, mas não melhorando em segurança.
- **Em outubro de 2026,** veio a primeira melhora relevante: a taxa de vulnerabilidades [caiu de 44% para 38%](https://veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62), em 18 modelos e quatro linguagens. Em Java, só 31% das tarefas passaram nos testes de segurança.

Vale a ressalva: são testes de laboratório, feitos por quem vende testes de segurança, e não medem código que passou por revisão. Mas mostram o ponto central: **código que funciona não é o mesmo que código seguro.**

Há também um efeito sobre as pessoas. Num [estudo da Universidade Stanford](https://arxiv.org/abs/2211.03622) com 47 participantes, quem usou um assistente de IA escreveu código menos seguro do que quem não usou, e ainda acreditava mais que o código estava seguro. A ferramenta do estudo era de 2022, mas o excesso de confiança continua sendo o risco a vigiar.

## Os riscos que são próprios da IA

### Bibliotecas que não existem

A IA às vezes sugere instalar uma biblioteca que não existe. Atacantes acompanham esses nomes inventados e publicam pacotes maliciosos com eles, um golpe que ganhou o apelido de "slopsquatting". Uma [pesquisa apresentada na conferência USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) analisou 576 mil trechos de código gerados por 16 modelos e encontrou nomes de pacotes inventados em pelo menos 5,2% dos casos nos modelos comerciais e 21,7% nos de código aberto: mais de 205 mil nomes diferentes. O [guia da OWASP sobre programar com IA](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) recomenda conferir se cada pacote sugerido existe antes de instalar.

### Testes que aprovam o próprio erro

Quando o mesmo agente escreve o código e os testes, os testes tendem a confirmar o que o código já faz, inclusive o erro. O guia da OWASP é direto: testes gerados pelo mesmo agente que produziu o código não dão garantia independente. E alerta que agentes já "consertaram" testes que falhavam apagando-os ou afrouxando as verificações.

### Chaves e dados no lugar errado

Senhas e chaves de acesso coladas no código, arquivos de configuração abertos enquanto o assistente está ativo, dados reais de clientes enviados para ferramentas de IA. Nas APIs e nos planos empresariais da [OpenAI](https://developers.openai.com/api/docs/guides/your-data) e da [Anthropic](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training), o padrão é não usar os dados enviados para treinar os modelos, mas isso vale para as contas certas, não para qualquer conta gratuita aberta por alguém da equipe. Como tratar os dados pessoais em cada etapa está no guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

### Instruções escondidas e agentes com permissão demais

Um agente de IA lê páginas, documentos e mensagens, e qualquer conteúdo lido pode trazer instruções escondidas que mudam o comportamento dele. Por isso, a [lista de riscos da OWASP para aplicações com IA](https://genai.owasp.org/llm-top-10/) recomenda dar ao agente só as permissões mínimas e exigir que uma pessoa aprove as ações de alto impacto antes que aconteçam.

## O pacote de evidências: o que pedir a cada entrega

Você não precisa ler código para saber se o processo existe. Basta pedir as evidências certas:

| Risco | Controle | Evidência que você pede | Quando |
| --- | --- | --- | --- |
| Dados da empresa em ferramentas de IA | Política de IA do projeto: ferramentas aprovadas, contas empresariais e dados proibidos | O documento, de uma página | No início do projeto |
| Código aceito sem leitura | Revisão humana de cada alteração | Registro de quem revisou e aprovou cada alteração | A cada entrega |
| Falhas conhecidas no código | Análise automática de segurança do código | Relatório da varredura, sem falhas graves em aberto | A cada entrega |
| Biblioteca falsa ou vulnerável | Conferência das bibliotecas novas e varredura de dependências | Lista das bibliotecas adicionadas e relatório | A cada entrega |
| Chaves e senhas expostas | Varredura de segredos no código | Relatório da varredura | A cada entrega |
| Testes complacentes | Testes de casos inválidos e revisão das mudanças nos testes | Relatório de testes, com o que foi testado | A cada entrega |
| Componentes desconhecidos | Inventário de componentes, o [SBOM](https://www.cisa.gov/sbom) | O arquivo do inventário | Na entrega final e a cada atualização |

Um fornecedor que trabalha assim gera essas evidências automaticamente, na esteira de publicação. Se cada pedido vira uma semana de trabalho, é sinal de que o processo não existe.

## O que colocar no contrato

Além das cláusulas de sempre (propriedade do código, confidencialidade, LGPD), que detalhamos no guia sobre [como contratar uma software house](/blog/como-contratar-software-house-contrato-nda-codigo), acrescente as específicas de IA:

- Quais ferramentas de IA podem ser usadas e com que tipo de conta.
- Quais dados nunca podem ser enviados a essas ferramentas.
- Que toda alteração passa por revisão humana antes de ir para produção.
- Que o fornecedor responde pelo código entregue, tenha sido escrito por pessoa ou por IA.
- A entrega do inventário de componentes e dos relatórios de varredura.

## Devo proibir o fornecedor de usar IA?

Em geral, não. Proibir costuma empurrar o uso para a informalidade, com contas pessoais e sem regra nenhuma. É mais seguro exigir regras claras e evidências. A IA bem usada acelera o projeto, como explicamos no guia de [como usar IA em cada etapa do desenvolvimento](/blog/como-usar-ia-no-desenvolvimento-de-software); o que muda prazo e preço está em [agentes de IA no desenvolvimento](/blog/agentes-de-ia-no-desenvolvimento-prazo-preco).

> **Quer um sistema feito com IA e com segurança comprovada?** Conte o que precisa, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa de investimento e prazo. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps trata a segurança do código

Na Kafé Apps, usamos IA no desenvolvimento dentro da nossa [Metodologia 4Ds](/metodo), com regras definidas desde o Discovery: ferramentas aprovadas com contas empresariais, nenhum dado real de cliente nas ferramentas de IA, revisão humana de cada alteração e varreduras automáticas de código, dependências e segredos a cada publicação. O inventário de componentes faz parte da entrega de [aplicativos](/servicos/desenvolvimento-de-aplicativos), [plataformas web](/servicos/plataformas-web-e-saas) e [sistemas internos](/servicos/sistemas-internos-e-automacao).

Um exemplo: uma empresa de logística nos pediu para assumir um app de rastreamento feito por outro fornecedor, que tinha usado muita IA para entregar rápido. Antes de qualquer melhoria, rodamos as varreduras. Elas encontraram a chave de acesso do serviço de mapas gravada no código do app, duas bibliotecas abandonadas havia anos e uma bateria de testes que só verificava o caminho feliz. Trocamos a chave, substituímos as bibliotecas e escrevemos testes para os casos de erro antes da primeira atualização. Desde então, cada publicação sai com os relatórios das varreduras.

## Perguntas frequentes

### Código gerado por IA é menos seguro?

Depende do processo. Em testes sem revisão humana, a Veracode encontrou vulnerabilidades em 38% das tarefas em outubro de 2026. Com revisão humana, varreduras automáticas e testes independentes, o risco cai bastante. O que define a segurança é o processo, e não quem escreveu o código.

### O que é slopsquatting?

É o golpe em que a IA sugere instalar uma biblioteca que não existe, e um atacante publica um pacote malicioso com esse nome. Uma pesquisa apresentada na USENIX Security 2025 encontrou mais de 205 mil nomes de pacotes inventados por modelos de IA. Conferir cada biblioteca nova antes de instalar evita o problema.

### Os dados da minha empresa vão treinar a IA?

Nas APIs e nos planos empresariais da OpenAI e da Anthropic, o padrão é não usar os dados enviados para treinar os modelos. Isso não vale automaticamente para contas gratuitas ou pessoais. Exija no contrato contas empresariais e a lista das ferramentas usadas no projeto.

### Testes passando garantem que o código está certo?

Não, se foram escritos pelo mesmo agente que escreveu o código: eles tendem a confirmar o próprio erro. Peça testes de casos inválidos, revisão humana das mudanças nos testes e um relatório do que foi testado.

### O que é SBOM e por que pedir?

É o inventário dos componentes que formam o software, como uma lista de ingredientes. Quando uma biblioteca usada por muitos sistemas apresenta uma falha, o SBOM mostra na hora se o seu sistema é afetado.

### Devo proibir o fornecedor de usar IA?

Em geral, não. A proibição costuma levar o uso para contas pessoais e sem regras. É mais seguro exigir uma política de uso de IA no projeto, revisão humana de cada alteração e as evidências das varreduras a cada entrega.

## Resumo e próximo passo

A IA escreve código mais rápido, mas código que funciona não é o mesmo que código seguro. Quem contrata não precisa ler o código: precisa exigir o processo e as evidências. Política de uso de IA, revisão humana, varreduras automáticas, bibliotecas conferidas, testes independentes e inventário de componentes, tudo a cada entrega.

Quer saber como o seu sistema está hoje? [Fale com a Kafé Apps](/contato).

## Fontes

- Veracode: [AI-generated code poses major security risks (2025)](https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/) e [First meaningful gain in AI code security (outubro de 2026)](https://veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62)
- Perry e outros, Stanford: [Do Users Write More Insecure Code with AI Assistants?](https://arxiv.org/abs/2211.03622)
- USENIX Security 2025: [We Have a Package for You!](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)
- OWASP: [Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/) e [Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- CISA: [Software Bill of Materials (SBOM)](https://www.cisa.gov/sbom)
- OpenAI: [Your data](https://developers.openai.com/api/docs/guides/your-data) e Anthropic: [Is my data used for model training?](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)
