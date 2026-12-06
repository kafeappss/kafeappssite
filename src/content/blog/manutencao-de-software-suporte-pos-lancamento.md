---
title: 'Manutenção de software: o que o suporte precisa cobrir'
description: 'O que a manutenção de software e o suporte pós-lançamento devem cobrir: tipos de manutenção, SLA, o que fica de fora, modelos de contrato e as regras das lojas.'
date: 2026-12-31
author: 'Equipe Kafé Apps'
tags: ['manutenção de software', 'suporte', 'aplicativos', 'software sob medida']
draft: true
approved: true
---

O sistema foi entregue, a equipe começou a usar e o aplicativo está nas lojas. É tentador encarar isso como o fim do projeto. Mas software não fica pronto para sempre: o Android e o iOS mudam todo ano, as bibliotecas recebem correções de segurança, as APIs de parceiros trocam de versão e a própria empresa muda a forma de trabalhar. Sem manutenção, um sistema que funcionava bem começa a falhar sem que ninguém tenha mexido nele, até virar um [sistema legado](/blog/sistema-legado-modernizar-ou-refazer) que ninguém quer tocar.

**Manutenção de software é o trabalho contínuo de manter um sistema funcionando, seguro e atualizado depois do lançamento. Um bom contrato de suporte separa quatro tipos de trabalho: corrigir defeitos, adaptar o sistema a mudanças externas (como novas versões do Android e do iOS), prevenir problemas (atualizações e backups testados) e evoluir com novas funções. Ele também define prazos de atendimento por gravidade e diz, por escrito, o que fica de fora.**

## Por que um sistema pronto continua precisando de cuidado

- **Sistemas operacionais e lojas.** Google e Apple atualizam as regras para publicar e manter aplicativos, e um app que não acompanha pode deixar de aceitar atualizações ou de aparecer para novos usuários.
- **Bibliotecas e dependências.** Quase todo software usa componentes de terceiros, que recebem correções de segurança e deixam de ter suporte com o tempo.
- **Integrações.** Bancos, meios de pagamento, emissores de nota e APIs como a do WhatsApp mudam versões e regras (veja o que muda na [API do WhatsApp até 2027](/blog/whatsapp-api-2027-mensagens-de-marketing)).
- **Infraestrutura.** Servidores, bancos de dados e certificados precisam de atualização, monitoramento e renovação.
- **O próprio negócio.** Novas regras comerciais, novas leis e novos processos pedem ajustes.

## Os quatro tipos de manutenção

| Tipo | O que é | Exemplo |
| --- | --- | --- |
| Corretiva | Corrigir defeitos que aparecem em uso | Um relatório que soma errado em meses com 31 dias |
| Adaptativa | Ajustar o sistema a mudanças externas | Atualizar o app para a nova versão exigida pela Google Play |
| Preventiva | Evitar problemas antes que aconteçam | Atualizar bibliotecas com falhas conhecidas e testar a restauração do backup |
| Evolutiva | Criar ou mudar funcionalidades | Um novo relatório ou uma nova forma de pagamento |

As três primeiras são o que mantém o sistema de pé e costumam entrar no suporte. A evolutiva é desenvolvimento novo e, em geral, é contratada à parte, por pacote de horas ou por projeto. Misturar as duas no mesmo balde é a origem de boa parte dos conflitos entre empresa e fornecedor.

## Garantia não é manutenção

A **garantia** cobre defeitos do que foi entregue, por um prazo combinado depois da entrega, sem custo extra. A **manutenção** é contínua e cobre o que acontece depois: mudanças externas, atualizações, prevenção e suporte ao uso. Quando a garantia acaba, o sistema continua precisando de cuidado. Confira no contrato o prazo da garantia e o que acontece quando ela termina.

## Aplicativos: as regras das lojas que exigem atualização

Para quem tem aplicativo, a manutenção adaptativa não é opcional. Dois exemplos das regras em vigor em dezembro de 2026:

- **Google Play:** desde 31 de agosto de 2026, apps novos e atualizações precisam ser feitos para o [Android 16 (nível de API 36) ou superior](https://developer.android.com/google/play/requirements/target-sdk). Apps já publicados que ficam abaixo do Android 15 (API 35) deixam de aparecer para novos usuários em aparelhos com versões mais novas do Android.
- **App Store:** desde 28 de abril de 2026, os apps enviados à Apple precisam ser [compilados com o Xcode 26](https://developer.apple.com/news/upcoming-requirements/) e o SDK do iOS 26 ou superior.

Essas exigências mudam praticamente todo ano. Some a elas as contas de desenvolvedor: a Apple cobra [US$ 99 por ano](https://developer.apple.com/programs/), e a Google Play, uma [taxa única de US$ 25](https://support.google.com/googleplay/android-developer/answer/6112435?hl=pt-BR). As duas contas devem estar no nome da sua empresa. Se você ainda está decidindo se precisa mesmo de um app, veja o guia [sistema web ou aplicativo](/blog/sistema-web-ou-aplicativo).

## O que o contrato de suporte precisa dizer

1. **O escopo de cada tipo de manutenção:** o que está na mensalidade e o que é cobrado à parte.
2. **Gravidade e prazos:** quanto tempo para a primeira resposta e quanto tempo para resolver ou contornar, para cada nível de gravidade.
3. **Horários de atendimento:** só horário comercial ou 24 horas, e quanto custa um atendimento urgente fora do expediente.
4. **Canal oficial de chamados,** com registro de cada pedido e do que foi feito.
5. **Horas não usadas:** se acumulam para o mês seguinte ou expiram, e como você acompanha o consumo.
6. **Fluxo de evolução:** toda nova função é estimada e aprovada antes de começar.
7. **Hospedagem, monitoramento e backup:** quem contrata, quem monitora, quem é avisado quando algo cai e com que frequência a restauração do backup é testada.
8. **Acesso a tudo:** código-fonte, documentação, contas das lojas, servidores e domínio em nome da sua empresa, para que a troca de fornecedor seja possível.

Um exemplo de como escrever os prazos por gravidade (os números variam conforme o contrato e o tipo de sistema):

| Gravidade | Exemplo | Primeira resposta | Solução ou contorno |
| --- | --- | --- | --- |
| Crítica | Sistema fora do ar ou pagamentos parados | Até 1 hora | Até 4 horas |
| Alta | Uma função importante falha, sem alternativa | Até 4 horas | Até 1 dia útil |
| Média | Falha com alternativa possível | Até 1 dia útil | Até 5 dias úteis |
| Baixa | Ajuste visual ou dúvida de uso | Até 2 dias úteis | Na próxima versão |

Atenção à diferença entre **responder** e **resolver**. "Atendimento em 4 horas" pode significar só que alguém vai responder ao chamado nesse prazo.

> **Tem um sistema ou app no ar sem ninguém cuidando dele?** Conte o que você tem hoje e veja como manter tudo atualizado com previsibilidade. [Fale com a Kafé Apps](/contato).

## O que normalmente fica de fora

- Novas funcionalidades e mudanças de regra de negócio (é manutenção evolutiva, contratada à parte).
- Integração com um sistema novo.
- Defeitos causados por alterações feitas por terceiros no código ou no servidor.
- Falhas em sistemas de outras empresas, como o banco ou o emissor de notas, quando o problema está do lado delas.
- Custos de serviços de terceiros, como servidores, envio de mensagens, mapas e meios de pagamento.
- Treinamento de novos usuários e correção de dados digitados errado.

Nada disso é problema, desde que esteja escrito. O conflito nasce quando o cliente acha que algo estava incluído e o fornecedor acha que não.

## Modelos de contratação

| Modelo | Como funciona | Bom para | Cuidado |
| --- | --- | --- | --- |
| Mensalidade com escopo definido | Valor fixo por um conjunto de serviços e prazos | Sistemas críticos, que precisam de previsibilidade | Saber exatamente o que está e o que não está incluído |
| Banco de horas | Um pacote de horas por mês para correções e pequenas evoluções | Quem tem demandas variáveis | Regra das horas não usadas e relatório de consumo |
| Sob demanda | Cada chamado é orçado e pago à parte | Sistemas simples que quase não mudam | Sem prazo garantido, e o orçamento chega na hora da urgência |
| Squad dedicado | Uma equipe fixa cuida do produto e da evolução contínua | Produtos que evoluem todo mês | Definir prioridades e metas junto com o time |

E quanto custa? No mercado, é comum ouvir que a manutenção custa entre 15% e 25% do valor do desenvolvimento por ano, mas não encontramos nenhum estudo público que sustente esse número. A conta mais honesta é feita com o seu caso: quanto o sistema muda por mês, quão crítico ele é, quantas integrações tem e se há aplicativo nas lojas.

## Como trocar de fornecedor sem ficar refém

Manutenção também é sobre poder sair. Peça desde o primeiro dia (e veja [como contratar uma software house com contrato, NDA e código no seu nome](/blog/como-contratar-software-house-contrato-nda-codigo)):

- Repositório do código em nome da sua empresa, com acesso de administrador.
- Contas das lojas, do servidor, do domínio e dos serviços de terceiros no seu CNPJ.
- Documentação de como instalar, publicar e restaurar o sistema.
- Um prazo de transição no contrato, com a entrega de acessos e uma conversa técnica com o novo fornecedor.

## Como a Kafé Apps cuida do sistema depois do lançamento

Na Kafé Apps, o lançamento é a última etapa da nossa [Metodologia 4Ds](/metodo), não o fim do projeto: publicamos, acompanhamos os primeiros usuários e seguimos com suporte e melhorias. Para produtos que evoluem todo mês, o OnGoing™ coloca um squad dedicado cuidando de correções, atualizações e novas funcionalidades, com custo previsível e prioridades definidas junto com você. Isso vale para [aplicativos](/servicos/desenvolvimento-de-aplicativos), [plataformas web e SaaS](/servicos/plataformas-web-e-saas) e [sistemas internos](/servicos/sistemas-internos-e-automacao).

Um exemplo: uma rede de restaurantes chegou até nós com um aplicativo de pedidos que estava havia mais de um ano sem atualização. O fornecedor anterior tinha encerrado o contrato, e a Google Play começou a recusar as atualizações porque o app não atendia ao nível de API exigido. Antes de qualquer função nova, atualizamos o projeto para as versões exigidas pelas lojas, trocamos bibliotecas sem suporte, passamos as contas das lojas para o CNPJ da empresa e configuramos o monitoramento de erros. Com o app de volta em dia, o cliente passou a ter atualizações mensais planejadas, em vez de correr atrás de problemas quando a loja bloqueava.

## Perguntas frequentes

### O que é manutenção de software?

É o trabalho contínuo de manter um sistema funcionando, seguro e atualizado depois do lançamento. Inclui corrigir defeitos, adaptar o sistema a mudanças externas, prevenir problemas com atualizações e backups e, quando contratado, evoluir com novas funcionalidades.

### Quais são os tipos de manutenção de software?

Corretiva (corrigir defeitos), adaptativa (ajustar a mudanças externas, como novas versões do Android e do iOS), preventiva (atualizar dependências, corrigir vulnerabilidades e testar backups) e evolutiva (criar ou mudar funcionalidades).

### Garantia e manutenção são a mesma coisa?

Não. A garantia cobre defeitos do que foi entregue, por um prazo combinado e sem custo extra. A manutenção é contínua e cobre mudanças externas, atualizações e suporte depois da entrega, inclusive depois que a garantia acaba.

### Todo sistema precisa de contrato de manutenção?

Todo sistema usado no dia a dia precisa de alguém cuidando dele. Mesmo sem novas funções, ele depende de servidores, bibliotecas, lojas de aplicativos e integrações que mudam. O modelo pode variar, de uma mensalidade a um atendimento sob demanda, mas alguém precisa ser responsável.

### Atualizar o app para as novas versões do Android e do iOS entra no suporte?

Deveria entrar como manutenção adaptativa, porque as lojas exigem essas atualizações para aceitar novas versões e manter o app disponível. Confirme no contrato se essas atualizações estão incluídas e com que antecedência são planejadas.

### Posso trocar de fornecedor de manutenção depois?

Pode, se o código, a documentação e as contas (lojas, servidores, domínio) estiverem em nome da sua empresa. Garanta isso no contrato desde o início, junto com um prazo de transição para a entrega dos acessos.

## Resumo e próximo passo

Software em uso precisa de cuidado contínuo: correções, adaptações às lojas e às integrações, prevenção e, quando o negócio pede, evolução. Um bom contrato separa esses tipos de trabalho, define prazos por gravidade, diz o que fica de fora e deixa tudo em nome da sua empresa.

Quer alguém cuidando do seu sistema ou app? [Converse com a Kafé Apps](/contato).

## Fontes

- Android Developers: [Requisito de nível desejado da API da Google Play](https://developer.android.com/google/play/requirements/target-sdk)
- Apple Developer: [Upcoming requirements](https://developer.apple.com/news/upcoming-requirements/)
- Apple Developer: [Apple Developer Program](https://developer.apple.com/programs/)
- Google Play Console: [Taxa de registro da conta de desenvolvedor](https://support.google.com/googleplay/android-developer/answer/6112435?hl=pt-BR)
