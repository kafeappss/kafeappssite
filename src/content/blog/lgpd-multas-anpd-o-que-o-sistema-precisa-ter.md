---
title: 'LGPD e multas da ANPD: o que o seu sistema precisa ter'
description: 'A ANPD encerrou a consulta que revisa as regras das multas da LGPD. Veja como as sanções funcionam hoje e o que o sistema da sua empresa precisa ter.'
date: 2026-12-05
tags: ['lgpd', 'segurança da informação', 'anpd', 'desenvolvimento de software']
draft: true
approved: true
---

A Agência Nacional de Proteção de Dados (ANPD) está revendo a forma de calcular as multas da LGPD. A consulta pública sobre o tema terminou em 30 de novembro de 2026, e a nova regra ainda vai ser publicada. Enquanto isso, uma coisa não muda: na hora de definir uma sanção, pesa muito o que a empresa consegue mostrar que fazia para proteger os dados. E boa parte disso mora no sistema.

**Para reduzir o risco de multa pela LGPD, o sistema da empresa precisa controlar quem acessa os dados, registrar o que acontece com eles, guardar só o necessário, atender os pedidos dos titulares e detectar incidentes a tempo de comunicá-los em três dias úteis.** A lei leva em conta essas medidas ao calcular a punição, e a revisão em andamento não muda essa lógica.

> Este artigo trata da parte técnica. Ele não substitui a orientação jurídica do encarregado de dados (DPO) ou do advogado da sua empresa.

## O que a ANPD está mudando nas multas da LGPD

Segundo o [IPNews](https://ipnews.com.br/anpd-encerra-consulta-publica-sobre-dosimetria/), a ANPD encerrou em 30 de novembro a consulta pública sobre a revisão do Regulamento de Dosimetria e Aplicação de Sanções Administrativas, o conjunto de regras que define como cada multa é calculada. A consulta recebeu 432 comentários e 36 propostas, e teve uma audiência pública em 29 de outubro.

O motivo da revisão é o novo tamanho da ANPD. Ela se tornou agência reguladora e ganhou novas atribuições de fiscalização, e as regras de 2023 foram pensadas só para a LGPD. A proposta revisa bases de cálculo, limites e fórmulas das penalidades.

Os próximos passos são: a área técnica da ANPD consolida as contribuições, o Conselho Diretor delibera e só então a nova resolução é publicada. **Até lá, continua valendo o regulamento atual, a Resolução CD/ANPD nº 4/2023.**

## Como funcionam as sanções da LGPD hoje

O [artigo 52 da LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) lista as sanções que a ANPD pode aplicar. As principais são:

- **Advertência**, com prazo para corrigir o problema.
- **Multa simples** de até 2% do faturamento da empresa no Brasil no último exercício, sem os tributos, limitada a **R$ 50 milhões por infração**.
- **Multa diária**, dentro do mesmo limite.
- **Publicização da infração**, ou seja, tornar o caso público.
- **Bloqueio ou eliminação** dos dados pessoais envolvidos.
- **Suspensão ou proibição** do tratamento de dados, nos casos mais graves.

O ponto que mais interessa a quem cuida de sistemas está no parágrafo 1º do mesmo artigo. Ao decidir a sanção, a ANPD considera, entre outros critérios, a **adoção reiterada e demonstrada de mecanismos internos** para tratar os dados com segurança, a **política de boas práticas e governança**, a **cooperação** da empresa e a **pronta adoção de medidas corretivas**. Em outras palavras: a mesma falha pode custar bem menos para quem consegue provar que se preparou.

## O que o sistema da sua empresa precisa ter

A LGPD não traz uma lista de tecnologias obrigatórias. Ela pede medidas de segurança compatíveis com o risco, desde a concepção do produto (artigo 46). Na prática, isso se traduz em sete capacidades:

### 1. Controle de acesso

Cada pessoa vê só os dados de que precisa para o trabalho. Perfis de acesso, autenticação forte para áreas sensíveis e remoção imediata de acessos de quem saiu da empresa.

### 2. Registro das operações

A lei pede que a empresa mantenha registro das operações de tratamento (artigo 37). No sistema, isso vira um histórico de quem acessou, alterou, exportou ou apagou dados pessoais, e quando. Sem esse histórico, não há como investigar um incidente nem provar a boa-fé.

### 3. Só o dado necessário, pelo tempo necessário

O princípio da necessidade (artigo 6º) pede que se colete o mínimo. Cada campo do cadastro deve ter um motivo. E os dados precisam de prazo: quando a finalidade acaba, eles são eliminados ou anonimizados (artigos 15 e 16), de preferência por uma rotina automática.

### 4. Consentimento com prova

Quando a base legal é o consentimento, cabe à empresa provar que ele foi dado (artigo 8º). O sistema precisa registrar o que a pessoa aceitou, quando e em qual versão do texto, e permitir revogar de forma tão fácil quanto aceitar.

### 5. Atendimento aos direitos dos titulares

O titular pode pedir acesso, correção, portabilidade e eliminação dos seus dados (artigo 18). A declaração completa de acesso deve sair em até 15 dias (artigo 19). Com um sistema que localiza os dados de uma pessoa em todas as bases, isso leva minutos. Sem ele, vira um mutirão.

### 6. Detecção e resposta a incidentes

Pela [Resolução CD/ANPD nº 15/2024](https://www.gov.br/anpd/pt-br/assuntos/comunicacao-de-incidentes-de-seguranca-cis), um incidente que possa gerar risco ou dano relevante deve ser comunicado à ANPD e aos titulares em **três dias úteis**, com possibilidade de complementar as informações depois. Só cumpre esse prazo quem descobre o incidente rápido: alertas de acesso anormal, monitoramento e um plano de resposta ensaiado.

### 7. Cuidado redobrado com dados sensíveis e decisões automáticas

Dados de saúde, biométricos e de crianças têm regras mais rígidas (artigos 11 e 14). E decisões tomadas só por algoritmo, como a aprovação de crédito, podem ser revistas a pedido do titular (artigo 20). Se o seu sistema usa IA para decidir, ele precisa explicar os critérios e permitir a revisão.

> **Não sabe o que o seu sistema registra hoje?** Um diagnóstico mostra quais dessas sete capacidades já existem e o que falta. [Fale com a Kafé Apps](/contato).

## Por onde começar se o sistema é antigo

Nem todo sistema precisa ser refeito. Um caminho prático:

1. **Mapeie os dados:** quais dados pessoais existem, onde ficam, quem acessa e por quê.
2. **Feche as portas óbvias:** acessos de ex-funcionários, senhas fracas, bases expostas, cópias de produção em ambientes de teste.
3. **Ligue o registro:** comece a guardar o histórico de acessos e alterações nas áreas mais sensíveis.
4. **Automatize o básico:** expurgo por prazo, exportação dos dados de um titular, alertas de comportamento estranho.
5. **Documente:** o que foi feito, quando e por quê. Na hora de uma fiscalização, isso é a prova de boa-fé.

## Como a Kafé Apps trata a LGPD nos projetos

Na Kafé Apps, privacidade entra desde o Discovery da nossa Metodologia 4Ds: definimos quais dados o produto realmente precisa, quem acessa cada um e como eles saem do sistema quando não forem mais necessários. Em [sistemas internos e automação](/servicos/sistemas-internos-e-automacao) e em [plataformas web](/servicos/plataformas-web-e-saas), entregamos controle de acesso, histórico de operações e rotinas de retenção como parte do produto, não como remendo. Detalhamos o processo, etapa por etapa, no guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

O erro de privacidade mais comum que encontramos nos sistemas que chegam até nós é o acesso igual para todo mundo: um usuário compartilhado pela equipe, que enxerga dados que não precisa ver, e nenhum registro de quem fez o quê. No sistema de recrutamento de uma consultoria de RH que reformulamos, por exemplo, qualquer pessoa da equipe abria o currículo de qualquer candidato, e os dados de processos encerrados ficavam guardados para sempre. Separamos os perfis de acesso, criamos o histórico de operações, um prazo de retenção para candidatos não contratados e uma rotina para exportar ou apagar os dados a pedido do titular. Além de reduzir o risco, a consultoria passou a responder esses pedidos em minutos, sem caçar arquivos em pastas e planilhas.

## Perguntas frequentes

### Qual é a multa máxima da LGPD?

A multa simples pode chegar a 2% do faturamento da empresa no Brasil no último exercício, excluídos os tributos, limitada a R$ 50 milhões por infração, conforme o artigo 52 da LGPD. A ANPD também pode aplicar multa diária, dentro do mesmo limite.

### A consulta da ANPD já mudou o valor das multas?

Não. A consulta pública sobre a revisão do regulamento de dosimetria terminou em 30 de novembro de 2026, mas a nova regra ainda precisa ser consolidada e aprovada pelo Conselho Diretor. Até a publicação, vale a Resolução CD/ANPD nº 4/2023.

### Qual o prazo para comunicar um vazamento de dados à ANPD?

Três dias úteis, pela Resolução CD/ANPD nº 15/2024, quando o incidente puder causar risco ou dano relevante aos titulares. Os titulares afetados também devem ser avisados, e as informações podem ser complementadas depois.

### Criptografia é obrigatória pela LGPD?

A lei não cita uma tecnologia específica: ela exige medidas técnicas e administrativas adequadas ao risco. Na prática, criptografia é uma das medidas mais usadas, e dados ilegíveis para terceiros podem reduzir a gravidade de um incidente.

### O que o sistema precisa ter para cumprir a LGPD?

Controle de acesso, registro das operações com dados pessoais, coleta mínima com prazos de retenção, prova de consentimento, ferramentas para atender os pedidos dos titulares e capacidade de detectar e comunicar incidentes rapidamente.

## Resumo e próximo passo

As regras de cálculo das multas vão mudar, mas a lógica da LGPD continua a mesma: quem demonstra cuidado com os dados é tratado de outro jeito. E grande parte desse cuidado está no sistema, em controles que funcionam todos os dias, não em documentos guardados na gaveta.

Quer avaliar o que o seu sistema já tem e o que falta? [Fale com a Kafé Apps](/contato).

## Fontes

- IPNews: [ANPD encerra consulta pública sobre dosimetria](https://ipnews.com.br/anpd-encerra-consulta-publica-sobre-dosimetria/)
- Planalto: [Lei nº 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
- ANPD (gov.br): [Comunicação de incidentes de segurança](https://www.gov.br/anpd/pt-br/assuntos/comunicacao-de-incidentes-de-seguranca-cis)
