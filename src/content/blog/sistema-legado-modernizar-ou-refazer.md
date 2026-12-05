---
title: 'Sistema legado: modernizar aos poucos ou refazer do zero?'
description: 'Quando modernizar um sistema legado aos poucos e quando refazer do zero: sinais, caminhos possíveis, os riscos da troca em bloco e um plano por etapas.'
date: 2026-12-13
author: 'Equipe Kafé Apps'
tags: ['sistema legado', 'modernização de sistemas', 'software sob medida', 'integração de sistemas']
draft: true
approved: true
---

Todo sistema antigo chega a um ponto em que a conversa aparece na reunião: "e se a gente fizesse tudo de novo, do jeito certo?". A ideia é sedutora. Um sistema novo, moderno, sem as gambiarras de dez anos. Mas refazer do zero é também o caminho com mais chance de estourar prazo e orçamento, e de perder regras de negócio que só existem dentro do código antigo.

**Modernize aos poucos quando o sistema ainda reflete bem as regras do negócio e o problema está na tecnologia, na infraestrutura ou na falta de integração. Refaça do zero só quando a base não tem mais suporte, ninguém consegue alterá-la com segurança e manter já custa mais do que construir de novo.** Nos dois casos, a troca deve ser feita por partes, com o sistema antigo funcionando até o novo ser validado.

## O que é um sistema legado

Legado não é sinônimo de antigo. Um sistema de 15 anos que faz bem o seu trabalho e aceita mudanças sem drama não é um problema. Um sistema de três anos em que qualquer ajuste vira um projeto de semanas já é.

O melhor critério é o **custo de mudar**: quanto tempo, dinheiro e risco a empresa gasta para alterar, integrar ou manter o sistema funcionando. Quando esse custo trava o negócio, o sistema virou legado, tenha a idade que tiver.

## Sinais de que o sistema virou um problema

- Mudanças simples levam semanas, e cada correção quebra outra coisa.
- Só uma pessoa (ou um fornecedor) entende o sistema, e todo mundo tem medo de quando ela sair.
- O sistema não conversa com as outras ferramentas, e a equipe copia dados de um lado para o outro.
- A tecnologia, o banco de dados ou o servidor não recebem mais atualizações de segurança.
- A equipe mantém planilhas paralelas porque não confia no que o sistema mostra.
- Não há como acessar fora do escritório, pelo celular ou por clientes e parceiros.
- O custo de manter cresce ano após ano, sem nenhuma melhoria visível.

Um sinal isolado pede atenção. Vários juntos pedem um plano.

## Os caminhos possíveis, do mais leve ao mais pesado

Modernizar não é uma decisão binária entre "deixar como está" e "reescrever". Há uma escada de opções, e a decisão é por sistema, não para a empresa inteira. A AWS, por exemplo, organiza as estratégias de migração em [sete caminhos](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html), que vão de aposentar o sistema a redesenhá-lo. Em linguagem de negócio, eles se resumem assim:

| Caminho | O que é | Quando faz sentido | Risco |
| --- | --- | --- | --- |
| Manter e corrigir | Correções pontuais, sem mudar a base | O sistema atende e tem data para ser revisto | Baixo, mas o problema continua |
| Integrar | Criar uma API ou camada de integração em volta do sistema | A queixa é "não conversa com nada" | Baixo |
| Mudar a infraestrutura | Levar para a nuvem ou trocar o servidor, com pouca ou nenhuma mudança no código | O problema é servidor, disponibilidade ou acesso remoto | Baixo a médio |
| Refatorar | Reorganizar o código sem mudar o que o usuário vê | O código é difícil de manter, mas as regras estão certas | Médio |
| Rearquitetar | Mudar a estrutura, por exemplo dividir o sistema em módulos independentes | O sistema não aguenta crescer ou mudar por partes | Médio a alto |
| Trocar por software pronto | Substituir por um produto de mercado ([quando vale](/blog/sistema-sob-medida-ou-software-pronto)) | O processo é padrão e existe um bom produto pronto | Médio (migração de dados) |
| Reescrever | Construir um sistema novo | A base não tem mais suporte e as regras precisam mudar | Alto |
| Aposentar | Desligar o sistema | Ninguém mais depende dele | Baixo |

## Modernizar ou refazer: como decidir

Responda a cinco perguntas:

1. **O sistema ainda gera valor para o negócio?** Se ninguém mais depende dele, a resposta pode ser aposentar, não modernizar.
2. **Onde está o problema: infraestrutura, integração ou código?** Problema de servidor se resolve com infraestrutura. Problema de integração, com uma camada de API. Só problema de código e de regras pede refatorar ou reescrever.
3. **As regras de negócio estão documentadas ou só existem no código?** Quanto mais regras escondidas, mais arriscado reescrever, porque cada uma precisa ser redescoberta.
4. **Quanto tempo a operação aguenta parada?** Se a resposta é "nenhum", a troca precisa ser gradual.
5. **Qual é o horizonte e o orçamento?** Modernizar por partes mostra resultado mais cedo. Reescrever concentra o investimento antes de qualquer retorno.

Na prática: se a reclamação é "o sistema não conversa com nada", modernizar por camadas costuma bastar, e o primeiro passo é uma boa [integração via API](/blog/integracao-de-sistemas-api-erp-crm). Se é "ninguém consegue mais mexer e a tecnologia morreu", a conversa é sobre reconstruir, mas ainda assim por partes.

## Por que a troca em bloco é tão arriscada

Reescrever o sistema inteiro e virar a chave num dia só (o chamado "big bang") concentra todos os riscos no mesmo momento:

- **Regras escondidas.** Descontos, exceções e cálculos que ninguém documentou só aparecem quando o sistema novo erra.
- **Funcionalidades esquecidas.** Relatórios e rotinas que pouca gente usa, mas que alguém usa, ficam de fora do escopo.
- **Migração de dados.** Cadastros duplicados, campos usados para outra finalidade e históricos incompletos travam a virada.
- **Prazo longo sem retorno.** Durante meses, a empresa paga dois sistemas e não vê nenhuma melhoria em uso.
- **Pressão no dia da virada.** Qualquer problema vira parada da operação, com a equipe aprendendo o sistema novo ao mesmo tempo.

## A troca por partes: o novo cresce em volta do antigo

A alternativa mais segura tem até nome: o padrão "strangler fig", ou figueira estranguladora, descrito por [Martin Fowler](https://martinfowler.com/bliki/StranglerFigApplication.html). Como a figueira que cresce em volta de uma árvore até substituí-la, o sistema novo é construído ao redor do antigo, e as funções migram uma de cada vez.

Funciona assim: uma camada na frente dos dois sistemas decide para onde vai cada pedido. No começo, quase tudo vai para o antigo. Um módulo é reconstruído, testado e passa a atender. Depois outro. Quando o último módulo migra, o sistema antigo é desligado, sem nenhum dia de virada traumática.

> **Tem um sistema antigo travando a empresa?** Conte como ele funciona hoje e receba uma primeira estimativa com a Kafeína. [Fazer o pré-orçamento](/orcamento).

## Um plano em seis etapas

1. **Diagnóstico.** Inventário do que o sistema faz, dos dados, das regras, das integrações e de quem usa cada parte. É aqui que as regras escondidas aparecem.
2. **Escolha do primeiro recorte.** O módulo que mais dói e oferece menos risco. Pode ser uma integração, um relatório ou uma tela usada por clientes.
3. **Piloto com métricas definidas antes.** Tempo de execução, erros, horas economizadas. Sem métrica, não há como saber se o novo é melhor.
4. **Convivência.** O novo roda junto com o antigo, e o antigo só é desligado naquele ponto quando o novo estiver validado por quem usa.
5. **Ondas.** Repita o ciclo, um módulo por vez, ajustando o plano com o que foi aprendido.
6. **Sustentação.** Defina quem mantém o sistema novo, como ele é monitorado e como as próximas mudanças serão feitas, para ele não virar o legado de amanhã. Veja [o que um contrato de manutenção precisa cobrir](/blog/manutencao-de-software-suporte-pos-lancamento).

## Como a Kafé Apps moderniza sistemas

Na Kafé Apps, modernização começa pelo diagnóstico do Discovery da nossa [Metodologia 4Ds](/metodo): entendemos o que o sistema faz, onde estão as regras e o que realmente trava a operação. Depois, propomos o caminho mais leve que resolve o problema, em entregas por etapas, com o sistema antigo funcionando até o novo ser aprovado. Fazemos isso em projetos de [sistemas internos e automação](/servicos/sistemas-internos-e-automacao) e de [plataformas web](/servicos/plataformas-web-e-saas).

Um exemplo: uma transportadora que atendemos usava um sistema de controle de fretes feito havia mais de dez anos, que rodava num servidor dentro do escritório e só um programador sabia alterar. A primeira ideia era reescrever tudo. No diagnóstico, vimos que as regras de cálculo de frete estavam certas e eram o coração do negócio; o problema era o acesso remoto e a falta de integração. Começamos com uma camada de API em volta do banco de dados e um portal web para os clientes acompanharem as cargas. Depois, migramos o cadastro e a emissão de documentos, um de cada vez. O cálculo de frete antigo continuou funcionando enquanto o novo era comparado com ele, até os resultados baterem.

## Perguntas frequentes

### O que é um sistema legado?

É um sistema que se tornou caro ou arriscado de mudar, manter ou integrar, seja pela tecnologia sem suporte, pelo código difícil de alterar ou pela dependência de poucas pessoas. A idade não é o critério principal: o que define um legado é o custo de mudar.

### Vale mais a pena modernizar ou refazer do zero?

Depende de onde está o problema. Se as regras do negócio estão certas e a dor é de tecnologia, infraestrutura ou integração, modernizar por partes tende a ser mais barato e seguro. Refazer faz sentido quando a base não tem suporte e ninguém consegue alterá-la com segurança.

### Preciso parar a operação para modernizar o sistema?

Não, se a modernização for feita por etapas. O sistema novo cresce ao lado do antigo, e cada parte só é desligada no antigo depois de validada no novo. A troca de tudo de uma vez é a que mais causa paradas.

### Dá para integrar um sistema antigo que não tem API?

Na maioria dos casos, sim. É possível criar uma camada de API sobre o banco de dados ou sobre os arquivos que o sistema já gera, com cuidado redobrado com segurança e testes. Muitas vezes essa camada é o primeiro passo da modernização.

### Quanto custa modernizar um sistema legado?

Depende do caminho escolhido, do tamanho do sistema e do estado do código e dos dados. Uma estimativa confiável vem de um diagnóstico, e não de uma faixa genérica. A vantagem da modernização por etapas é que o investimento também é dividido e cada etapa já entrega resultado.

### Quanto tempo leva para modernizar um sistema?

Uma integração ou um primeiro módulo podem ficar prontos em semanas. A modernização completa de um sistema grande pode levar meses, mas, feita por partes, a empresa começa a usar as melhorias desde as primeiras entregas.

## Resumo e próximo passo

Antes de decidir por reescrever, descubra onde está o problema: muitas vezes uma camada de integração ou uma mudança de infraestrutura resolvem a dor com uma fração do risco. Quando reconstruir for mesmo necessário, faça por partes, com o sistema antigo funcionando até o novo provar que está pronto.

Quer um diagnóstico do seu sistema? [Fale com a Kafé Apps](/contato) e conte o que mais trava a sua operação hoje.

## Fontes

- Martin Fowler: [Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html)
- AWS Prescriptive Guidance: [Migration strategies](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html)
