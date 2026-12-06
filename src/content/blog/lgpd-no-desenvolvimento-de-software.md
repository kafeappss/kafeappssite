---
title: 'LGPD no desenvolvimento de software: privacidade por etapa'
description: 'Como aplicar a LGPD em cada etapa do desenvolvimento: quem decide e quem executa, dados de teste, SDKs, uso de IA e as declarações da Apple e do Google.'
date: 2026-12-30
author: 'Equipe Kafé Apps'
tags: ['lgpd', 'privacidade', 'desenvolvimento de software', 'aplicativos']
draft: true
approved: true
---

"A gente vê a LGPD no final, antes de publicar." Essa frase costuma custar caro. Quando a privacidade fica para o fim, ela vira remendo: um aviso de cookies colado na tela, uma política de privacidade copiada de outro site e um sistema que guarda dados que ninguém sabe para que servem. A própria lei pede o contrário: que a proteção dos dados seja pensada desde a concepção do produto.

**Aplicar a LGPD no desenvolvimento de software é decidir, em cada etapa do projeto, quais dados pessoais entram, para quê, quem acessa e como saem: inventário de dados na descoberta, telas com o mínimo de campos, registros sem dados pessoais, testes com dados fictícios, declarações das lojas conferidas e fornecedores autorizados pelo cliente.** Na maioria dos projetos, o cliente é o controlador, que decide sobre os dados, e a software house é a operadora, que executa seguindo as instruções dele.

## Quem decide e quem executa

A LGPD separa dois papéis, e entender qual é o seu evita a maior parte das confusões num projeto:

- **Controlador** é quem toma as decisões sobre o tratamento dos dados pessoais ([artigo 5º, VI](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)). Num sistema feito sob encomenda, em geral é a empresa que contrata: ela define para que os dados servem e com qual base legal.
- **Operador** é quem trata os dados em nome do controlador (artigo 5º, VII) e deve seguir as instruções dele (artigo 39). É o papel típico da software house que desenvolve e mantém o sistema.

O guia da ANPD sobre agentes de tratamento traz exatamente esse caso: quando um órgão contrata uma empresa para desenvolver um software, o órgão é o controlador e a empresa, a operadora. O mesmo guia diz que o operador pode decidir elementos não essenciais, como as ferramentas e o detalhamento das medidas de segurança, sem virar controlador.

Isso não tira a responsabilidade de quem desenvolve: o operador responde junto com o controlador pelos danos quando descumpre a lei ou as instruções lícitas que recebeu (artigo 42, §1º, I). Por isso, os dois lados ganham quando os papéis estão escritos no contrato, como mostramos no guia sobre [como contratar uma software house](/blog/como-contratar-software-house-contrato-nda-codigo).

## "Desde a concepção": o que a lei pede

A expressão "privacy by design" não aparece na LGPD, mas a ideia está lá. O artigo 46 manda adotar medidas de segurança técnicas e administrativas, e o seu §2º diz que elas devem ser observadas **desde a fase de concepção do produto ou do serviço** até a sua execução. O artigo 49 completa: os sistemas que tratam dados pessoais devem ser estruturados para atender aos requisitos de segurança e aos princípios da lei.

Entre esses princípios (artigo 6º), três pesam mais no dia a dia de quem desenvolve: **necessidade** (tratar só o mínimo de dados para a finalidade), **segurança** e **prevenção** (agir antes de o problema acontecer).

## Privacidade em cada etapa do projeto

| Etapa | O que se decide | Quem decide | O que fica registrado |
| --- | --- | --- | --- |
| Descoberta | Quais dados pessoais, para quê e com qual base legal | O cliente (controlador), com apoio técnico | Inventário de dados |
| Design | Quais campos cada tela pede e como o usuário consente, consulta e exclui | O cliente aprova; a equipe propõe | Telas aprovadas e textos de consentimento |
| Desenvolvimento | Permissões, registros do sistema, bibliotecas e SDKs, uso de IA | A equipe, dentro das instruções do cliente | Lista de SDKs e regras de acesso |
| Testes | Com quais dados o sistema é testado | A equipe, com a regra combinada | Origem da base de testes |
| Publicação | O que é declarado às lojas e na política de privacidade | O cliente, com a equipe conferindo | Declarações da Apple e do Google |
| Operação | Fornecedores que tocam os dados, retenção e incidentes | O cliente autoriza; a equipe opera | Lista de fornecedores e plano de incidentes |

### 1. Descoberta: o inventário de dados

Antes de qualquer tela, liste cada dado pessoal que o produto vai tratar: o que é, para que serve, qual a base legal, quem acessa, onde fica guardado, por quanto tempo e quais fornecedores tocam nele. Esse inventário é a base do registro das operações que a lei exige do controlador e do operador (artigo 37) e adianta o trabalho se a ANPD pedir um relatório de impacto (artigo 38).

É também o momento de cortar: todo dado que não tem finalidade clara sai do escopo. Dado que não é coletado não vaza.

### 2. Design: só os campos necessários

- Cada campo do cadastro precisa de um motivo. Data de nascimento, CPF e endereço completo só entram se o produto realmente usar.
- Quando a base legal for o consentimento, a tela precisa deixar claro o que a pessoa aceita, e revogar deve ser tão fácil quanto aceitar.
- Desenhe desde já as telas para o titular consultar, corrigir e apagar os próprios dados.
- **Se houver app com login, a exclusão de conta é obrigatória nas duas lojas:** a Apple exige que o usuário possa [iniciar a exclusão dentro do app](https://developer.apple.com/support/offering-account-deletion-in-your-app/), e o Google pede um caminho no app [e também um link na web](https://support.google.com/googleplay/android-developer/answer/13327111) para pedir a exclusão.

### 3. Desenvolvimento: registros, SDKs e IA

- **Registros do sistema (logs) sem dados pessoais.** É comum o log guardar o pedido inteiro, com nome, CPF e endereço. Registre identificadores, não o conteúdo.
- **Permissões por perfil,** para que cada pessoa veja só o que precisa, e histórico de quem acessou e alterou dados pessoais.
- **Uma lista de SDKs e bibliotecas, com o que cada um coleta.** Ferramentas de análise, anúncios, mapas e mensagens podem coletar dados por conta própria. Essa lista será usada de novo na publicação.
- **Uma regra para ferramentas de IA.** Colar dados reais de clientes num assistente de IA é tratamento de dados feito por um terceiro. A nossa recomendação é não usar dados reais e só usar fornecedores autorizados pelo cliente. Falamos mais sobre isso no guia de [como usar IA no desenvolvimento de software](/blog/como-usar-ia-no-desenvolvimento-de-software).

### 4. Testes: dados fictícios

Testar com uma cópia do banco de produção é tratamento de dados pessoais, porque a lei considera tratamento "toda operação realizada com dados pessoais" (artigo 5º, X). Isso traz todas as obrigações da lei para o ambiente de testes, que costuma ser o menos protegido.

O caminho seguro é usar dados fictícios, gerados automaticamente, ou uma base anonimizada. Quando um problema só aparece com dados reais, o acesso deve ser pontual, registrado e combinado com o cliente.

### 5. Publicação: as declarações da Apple e do Google

As duas lojas exigem que o app declare quais dados coleta:

- **Apple (App privacy details):** exigido para enviar apps novos e atualizações. É preciso informar os tipos de dados, a finalidade de cada um, se estão ligados à identidade do usuário e se são usados para rastreamento, [incluindo o que os SDKs de parceiros coletam](https://developer.apple.com/app-store/app-privacy-details/). E a responsabilidade de manter as respostas atualizadas é de quem publica.
- **Google Play (Data safety):** todo app publicado precisa preencher, [mesmo o que não coleta nenhum dado](https://support.google.com/googleplay/android-developer/answer/10787469), e informar uma política de privacidade. O formulário deve refletir também o que o código de terceiros coleta ou compartilha. Se a declaração estiver errada, o Google exige a correção e pode bloquear atualizações ou remover o app.

Esses formulários funcionam como um teste: **se a equipe não consegue preenchê-los com segurança, é porque não tem o inventário de dados.** Com o inventário e a lista de SDKs em mãos, eles são preenchidos em minutos.

### 6. Operação: fornecedores, retenção e incidentes

- **Fornecedores que tocam os dados,** como nuvem, envio de e-mails e ferramentas de IA, atuam como suboperadores. O guia da ANPD recomenda que o operador obtenha autorização formal do controlador antes de contratá-los.
- **Prazos de retenção** com rotinas automáticas para eliminar ou anonimizar o que não é mais necessário.
- **Um plano de resposta a incidentes,** porque um incidente com risco relevante deve ser comunicado à ANPD e aos titulares em três dias úteis. Detalhamos esse ponto no guia [LGPD e multas da ANPD](/blog/lgpd-multas-anpd-o-que-o-sistema-precisa-ter).

> **Vai desenvolver um sistema ou app com dados de clientes?** Conte o que ele precisa fazer, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa de investimento e prazo. [Fazer o pré-orçamento](/orcamento).

## Pequena empresa precisa de tudo isso?

A lógica vale para todos, mas a ANPD simplificou algumas obrigações para os agentes de pequeno porte, como microempresas, empresas de pequeno porte e startups. Pela [Resolução CD/ANPD nº 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022):

- Eles **não são obrigados a indicar um encarregado** (o DPO), mas precisam oferecer um canal de comunicação com o titular.
- O registro das operações pode ser simplificado.
- Os prazos para atender os titulares e responder à ANPD são contados em dobro, com exceções.

As simplificações não valem para quem faz tratamento de alto risco, como o uso de dados sensíveis (de saúde, por exemplo) em larga escala, nem para quem passa dos limites de receita previstos. E a ANPD tem um [guia de segurança da informação para agentes de pequeno porte](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/anonimizado___guia_orientat-_seg_da_inf_p_atpp.pdf), que recomenda incluir cláusulas de segurança nos contratos com fornecedores de tecnologia.

## Como a Kafé Apps trata a privacidade nos projetos

Na Kafé Apps, a privacidade entra no Discovery da nossa [Metodologia 4Ds](/metodo), e não na véspera da publicação. O inventário de dados é um dos entregáveis da descoberta, os testes rodam com dados fictícios, e a lista de SDKs é mantida junto com o código. Fazemos isso em [aplicativos](/servicos/desenvolvimento-de-aplicativos), [plataformas web e SaaS](/servicos/plataformas-web-e-saas) e [sistemas internos](/servicos/sistemas-internos-e-automacao).

Um exemplo: uma rede de clínicas de fisioterapia nos contratou para refazer o app de agendamento dos pacientes. O inventário de dados da descoberta encontrou três problemas no app antigo: um SDK de análise coletava a localização precisa dos pacientes sem que ninguém soubesse, a homologação rodava com uma cópia da base real, com dados de saúde, e não havia como excluir a conta pelo app. No app novo, a localização saiu, a homologação passou a usar pacientes fictícios gerados automaticamente e a exclusão de conta ficou no perfil do paciente. As declarações da Apple e do Google foram preenchidas a partir do inventário, e não de memória.

## Perguntas frequentes

### A software house é controladora ou operadora dos dados?

Em geral, operadora: ela trata os dados em nome do cliente e segue as instruções dele, que é o controlador. O guia da ANPD sobre agentes de tratamento traz esse exemplo. A software house pode decidir ferramentas e medidas de segurança sem virar controladora, mas responde junto com o cliente se descumprir a lei ou as instruções.

### O que é privacy by design na LGPD?

É pensar a proteção dos dados desde o início do projeto. A expressão não aparece na lei, mas o artigo 46, §2º, determina que as medidas de segurança sejam observadas desde a fase de concepção do produto ou do serviço até a sua execução.

### Posso testar o sistema com uma cópia do banco de produção?

Usar dados reais em testes é tratamento de dados pessoais, com todas as obrigações da LGPD, num ambiente que costuma ser menos protegido. O mais seguro é testar com dados fictícios ou anonimizados e liberar o acesso a dados reais só de forma pontual e registrada.

### Pequena empresa precisa de encarregado de dados (DPO)?

Pela Resolução CD/ANPD nº 2/2022, os agentes de pequeno porte, como microempresas, empresas de pequeno porte e startups, não são obrigados a indicar encarregado, mas precisam oferecer um canal de comunicação com o titular. A dispensa não vale para tratamento de alto risco.

### Os dados coletados por SDKs entram nas declarações das lojas?

Sim. A Apple pede que o app declare os dados coletados por ele e pelos parceiros cujo código está integrado, e o Google exige que o formulário Data safety reflita o que o código de terceiros coleta ou compartilha. Por isso, a lista de SDKs precisa ser mantida durante todo o projeto.

### O app precisa permitir excluir a conta?

Sim, se o app permite criar conta. A Apple exige que o usuário possa iniciar a exclusão dentro do app, e o Google pede um caminho no app e também um link na web para solicitar a exclusão da conta e dos dados.

## Resumo e próximo passo

A LGPD no desenvolvimento não é uma etapa, é uma pergunta feita em todas as etapas: quais dados, para quê, quem acessa e como saem. Com papéis claros entre cliente e software house, inventário de dados desde a descoberta, testes com dados fictícios e declarações das lojas conferidas, a privacidade vira parte do produto, e não um remendo.

Quer desenvolver com a privacidade pensada desde o início? [Fale com a Kafé Apps](/contato).

## Fontes

- Planalto: [Lei nº 13.709/2018 (LGPD), texto compilado](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- ANPD: [Resolução CD/ANPD nº 2/2022 (agentes de tratamento de pequeno porte)](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022)
- ANPD: [Guia orientativo para definições dos agentes de tratamento e do encarregado](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/Segunda_Versao_do_Guia_de_Agentes_de_Tratamento_retificada.pdf)
- ANPD: [Guia de segurança da informação para agentes de tratamento de pequeno porte](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/anonimizado___guia_orientat-_seg_da_inf_p_atpp.pdf)
- Apple: [App privacy details](https://developer.apple.com/app-store/app-privacy-details/) e [Offering account deletion in your app](https://developer.apple.com/support/offering-account-deletion-in-your-app/)
- Google Play: [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469) e [Exclusão de contas](https://support.google.com/googleplay/android-developer/answer/13327111)
