---
title: 'Como contratar uma software house: contrato, NDA e código'
description: 'Antes de assinar com uma software house, confira escopo, aceite, propriedade do código, NDA, LGPD e saída. O checklist do contrato para não se queimar.'
date: 2026-12-19
author: 'Gileade Bazilio'
tags: ['software house', 'contratos', 'propriedade intelectual', 'desenvolvimento de software']
draft: true
approved: true
---

Escolher a software house certa é metade do caminho. A outra metade está no contrato. É ele que decide o que acontece quando o escopo muda, quando uma entrega atrasa, quando a parceria termina e, principalmente, de quem é o sistema que a sua empresa pagou para construir. Muitas histórias de projeto que deu errado começam com um contrato de duas páginas assinado às pressas.

**Para contratar uma software house sem se queimar, o contrato precisa definir o escopo e os critérios de aceite, prever por escrito a cessão dos direitos sobre o código, deixar repositório, nuvem e domínio em nome da sua empresa, garantir confidencialidade e proteção de dados, e dizer como funciona a saída.** Sem essas cláusulas, a empresa pode pagar pelo sistema e ainda depender do fornecedor para usá-lo.

> Este artigo é um guia prático para quem contrata. Ele não substitui a revisão do contrato por um advogado.

## Antes do contrato: escolha bem o parceiro

O contrato protege, mas não transforma um fornecedor ruim em um bom. Antes de chegar nele, avalie como a empresa entende o problema, como trabalha, como testa e como cuida dos dados. Escrevemos um guia sobre isso: [como escolher uma empresa de tecnologia na era da IA](/blog/como-escolher-fornecedor-de-tecnologia-era-ia). Daqui para frente, o foco é o que precisa estar no papel.

## De quem é o código: o que diz a lei

A [Lei do Software (Lei nº 9.609/1998)](https://www.planalto.gov.br/ccivil_03/leis/l9609.htm), no artigo 4º, diz que, **salvo estipulação em contrário**, os direitos sobre um programa desenvolvido durante um contrato pertencem ao contratante quando o contrato é destinado a desenvolvimento, quando essa atividade está prevista ou quando ela decorre da natureza do serviço. Parece resolver tudo, mas há dois cuidados:

- **"Salvo estipulação em contrário"** significa que o próprio contrato pode dizer outra coisa. Se a proposta do fornecedor trouxer uma cláusula de licença, é ela que vale.
- **A regra depende das condições do artigo.** Em contratos vagos, sem objeto claro, pode haver discussão sobre se ela se aplica.

Além disso, a [Lei de Direitos Autorais (Lei nº 9.610/1998)](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm) exige contrato escrito para a transferência total e definitiva de direitos (artigo 49) e diz que a cessão se faz sempre por escrito (artigo 50). Até que ponto essas regras se aplicam a software é tema para o seu advogado, mas a conclusão prática é a mesma: **não conte com a regra geral, escreva a cessão no contrato.**

### Cessão ou licença: a diferença que pesa

- **Cessão:** os direitos sobre o código passam para a sua empresa. Você pode modificar, contratar outro fornecedor e evoluir o sistema como quiser.
- **Licença de uso:** a sua empresa pode usar o sistema, mas os direitos continuam com o fornecedor. Faz sentido para produtos prontos, não para um sistema sob medida que é o centro da operação.

Fique atento a propostas que vendem desenvolvimento sob medida e entregam licença de uso. A palavra no contrato decide.

## As cláusulas que o contrato precisa ter

### 1. Escopo, premissas e exclusões

O que será construído, em que plataformas, com quais integrações. E, tão importante quanto, o que **não** está incluído. Premissas também contam: se o orçamento supõe que a API do seu ERP já existe, isso precisa estar escrito.

### 2. Entregas por etapa e critérios de aceite

Entregas intermediárias, com demonstração, em vez de um único marco no final. Para cada entrega: como ela será avaliada, quanto tempo a sua empresa tem para aprovar e o que acontece se for reprovada.

### 3. Mudanças de escopo

Todo projeto muda. O contrato precisa dizer como uma mudança é pedida, estimada e aprovada antes de ser feita, e como ela afeta prazo e preço.

### 4. Pagamento ligado às entregas

Parcelas atreladas a marcos aprovados alinham os interesses das duas partes. Defina também o que acontece se o projeto for interrompido no meio: o que já foi pago dá direito a quê.

### 5. Propriedade intelectual

A cessão dos direitos patrimoniais sobre o código, a documentação e os demais materiais do projeto, com o momento em que ela acontece (por exemplo, a cada pagamento ou na entrega final). Se o fornecedor usar componentes próprios que já existiam antes, o contrato deve garantir uma licença para que a sua empresa continue usando o sistema.

### 6. Repositório, acessos e infraestrutura

Repositório de código, contas de nuvem, domínio, banco de dados, contas nas lojas de aplicativos e chaves de serviços em nome da sua empresa, desde o início. O fornecedor recebe acesso; a propriedade fica com você. Isso evita a cena clássica de ter que pedir ao antigo fornecedor a senha do próprio sistema.

### 7. Componentes de terceiros e código aberto

Todo sistema usa bibliotecas e serviços de terceiros. Peça um inventário com a licença de cada componente relevante, para não descobrir depois uma restrição de uso ou um custo recorrente.

### 8. Confidencialidade

Quem pode acessar as informações do projeto, para quê, por quanto tempo a obrigação dura e o que acontece com os dados e documentos quando o contrato termina. Ela pode estar no contrato principal ou em um NDA separado, como explicamos abaixo.

### 9. Proteção de dados (LGPD)

Se o fornecedor vai lidar com dados pessoais dos seus clientes ou funcionários, a [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) costuma colocá-lo no papel de **operador**: ele trata os dados em nome da sua empresa, que é a **controladora**, e deve seguir as instruções dela (artigos 5º e 39). O contrato precisa dizer quais dados ele acessa, para quê, com que medidas de segurança, como avisa sobre um incidente e como os dados são devolvidos ou eliminados no fim. Inclua também o uso de ferramentas de IA: os dados do projeto podem ou não ser enviados a esses serviços? Mostramos como isso funciona em cada etapa do projeto no guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

### 10. Garantia, suporte e SLA

Detalhamos esse ponto no guia de [manutenção e suporte depois do lançamento](/blog/manutencao-de-software-suporte-pos-lancamento).

Por quanto tempo o fornecedor corrige defeitos sem custo adicional, como é o canal de suporte, quais os tempos de resposta por gravidade e o que é correção e o que é evolução (que é orçada à parte). Pergunte, por exemplo: se o sistema cair às 23h de um domingo, quem atende?

### 11. Saída e transição

Prazo de aviso para encerrar, entrega do código atualizado, da documentação e de todos os acessos, e um período de apoio para a transição a outro time. É a cláusula que ninguém quer discutir no começo e que todo mundo agradece no fim.

> **Vai contratar um projeto de software?** Veja como a Kafé organiza escopo, entregas e acessos em cada etapa da [Metodologia 4Ds](/metodo), antes mesmo da primeira linha de código.

## NDA: quando assinar e o que ele deve dizer

O acordo de confidencialidade (NDA, do inglês *non-disclosure agreement*) faz sentido **antes** do contrato, quando você precisa contar detalhes do negócio para receber uma proposta. Um bom NDA define:

- O que é informação confidencial e o que não é (o que já é público, por exemplo).
- Para que a informação pode ser usada: só para avaliar e executar o projeto.
- Quem pode acessá-la dentro da empresa contratada.
- Por quanto tempo a obrigação vale, inclusive depois do fim da relação.
- A devolução ou destruição das informações ao final.

Um NDA não protege uma ideia por si só, mas cria um compromisso claro sobre o que é compartilhado. Se o fornecedor resiste a assinar um NDA razoável, isso já é uma informação.

## Sinais de alerta na proposta

- O contrato não fala de propriedade do código, ou fala em "licença de uso" para um sistema sob medida.
- O repositório e a nuvem ficam na conta do fornecedor.
- A entrega do código-fonte depende de "novo orçamento".
- Preço fechado antes de qualquer conversa sobre o seu processo.
- Um único marco de entrega, no final do projeto.
- Todo o conhecimento concentrado em uma única pessoa.
- Respostas como "a gente ajusta depois" para escopo, aceite ou suporte.

## Como a Kafé Apps trabalha

Na Kafé Apps, recomendamos (e ajudamos a configurar) que repositórios, contas de lojas, domínios e servidores fiquem em nome da sua empresa desde o início. O projeto segue a [Metodologia 4Ds](/metodo), com escopo definido no Discovery, entregas testáveis em poucas semanas e acompanhamento de cada tarefa. O código e as informações do projeto são tratados com confidencialidade e dentro da LGPD, seja em [desenvolvimento de aplicativos](/servicos/desenvolvimento-de-aplicativos), seja em [sistemas internos e automação](/servicos/sistemas-internos-e-automacao).

Uma história que já vivi mais de uma vez: um cliente chegou até mim com um aplicativo parado havia meses. O fornecedor anterior tinha deixado o projeto no meio, e o código, a conta da loja de aplicativos e o servidor estavam todos no nome dele. Antes de escrever uma linha de código, passamos as primeiras semanas só recuperando acessos: pedido formal de transferência da conta da loja, cópia do banco de dados e um repositório novo no nome da empresa. Parte do código não tinha documentação e precisou ser refeita. É por isso que, nos projetos da Kafé, o primeiro item do checklist de início é justamente esse: tudo no nome do cliente, desde o primeiro dia.

## Perguntas frequentes

### De quem é o código de um sistema feito por uma software house?

Pela Lei nº 9.609/1998, salvo estipulação em contrário, os direitos sobre o programa desenvolvido no contrato pertencem ao contratante, nas condições do artigo 4º. Como o contrato pode dispor de outro modo, o seguro é prever por escrito a cessão dos direitos sobre o código para a sua empresa.

### Pagar pelo desenvolvimento me torna dono do código?

Não automaticamente em todos os casos. Depende do que o contrato diz. Se ele prevê licença de uso, o fornecedor continua com os direitos. Para ter controle total, o contrato deve prever a cessão dos direitos patrimoniais e a entrega do código-fonte e da documentação.

### Qual a diferença entre cessão e licença de uso de software?

Na cessão, os direitos sobre o código passam para a sua empresa, que pode modificar e evoluir o sistema com qualquer fornecedor. Na licença de uso, a empresa só pode usar o sistema, e os direitos continuam com quem o desenvolveu.

### Preciso registrar o software no INPI para ser dono dele?

Não. A Lei nº 9.609/1998 diz que a proteção dos direitos sobre o programa independe de registro (artigo 2º, parágrafo 3º). O registro é opcional e pode ajudar como prova de autoria e data.

### Quando assinar um NDA com uma software house?

Antes de compartilhar informações sensíveis do negócio, normalmente na fase de proposta. Depois, a confidencialidade pode continuar em uma cláusula do contrato principal, valendo também após o fim da relação.

### O que fazer se eu quiser trocar de software house?

Se o contrato prevê cessão do código, acessos em nome da sua empresa e uma cláusula de transição, a troca é planejada: o fornecedor entrega código, documentação e acessos, e apoia o novo time por um período. Sem essas cláusulas, a troca tende a ser mais lenta e cara.

## Resumo e próximo passo

Um bom contrato com uma software house deixa claro o que será entregue, como será aprovado, de quem é o resultado e como sair se for preciso. Escreva a cessão do código, mantenha os acessos no nome da sua empresa e trate confidencialidade e dados pessoais desde a proposta. E leve o contrato a um advogado antes de assinar.

Está avaliando um projeto de software? [Conte para a Kafé Apps](/contato) o que você precisa construir.

## Fontes

- Planalto: [Lei nº 9.609/1998 (Lei do Software)](https://www.planalto.gov.br/ccivil_03/leis/l9609.htm)
- Planalto: [Lei nº 9.610/1998 (Lei de Direitos Autorais)](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm)
- Planalto: [Lei nº 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
