---
title: 'Como criar um SaaS: do MVP à cobrança recorrente'
description: 'Como criar um SaaS passo a passo: validar, montar o MVP, separar os dados de cada cliente, cobrar assinatura no Brasil, regras das lojas e as métricas certas.'
date: 2026-12-29
author: 'Equipe Kafé Apps'
tags: ['saas', 'mvp', 'cobrança recorrente', 'plataformas web']
draft: true
approved: true
---

Um software que várias empresas usam e pagam todo mês: é o sonho de muita gente que já tem um sistema interno que funciona, ou que conhece de perto uma dor do próprio setor. A diferença entre esse sonho e um SaaS de verdade está menos no código e mais no que vem em volta: quem paga, como paga, como os dados de cada cliente ficam separados e como saber se o negócio está crescendo.

**Para criar um SaaS, valide o problema com clientes reais antes de programar, construa um MVP com o mínimo que alguém pagaria para usar (cadastro, a função principal, a separação dos dados de cada cliente e a cobrança automática), cobre por assinatura com cartão, boleto ou Pix Automático e acompanhe receita recorrente, cancelamentos e ativação desde o primeiro mês.** Se o SaaS também tiver aplicativo, decida antes onde a assinatura será vendida, porque Apple e Google têm regras e comissões próprias.

## O que é um SaaS

SaaS (software como serviço) é um sistema que roda na nuvem, acessado pelo navegador ou por um app, e cobrado por assinatura. Em vez de cada cliente instalar uma cópia, todos usam o mesmo sistema, cada um vendo só os próprios dados. É diferente de um sistema sob medida feito para uma única empresa: no SaaS, o produto precisa servir a muitos clientes ao mesmo tempo, com planos, cobrança, suporte e atualizações para todos.

## 1. Valide o problema antes do código

O erro mais caro é construir um produto completo para um problema que ninguém paga para resolver. Antes de programar:

- **Converse com potenciais clientes** do seu público e entenda como eles resolvem o problema hoje e quanto isso custa.
- **Procure sinais concretos de interesse,** do mais fraco ao mais forte: elogio, pedido para testar, lista de espera, pré-venda.
- **Teste o preço cedo.** Perguntar "você pagaria R$ X por mês?" ensina mais do que perguntar "você usaria?".

Explicamos o método em detalhes no guia [MVP: o que é e como validar a sua ideia](/blog/o-que-e-mvp).

## 2. O MVP de um SaaS: o que entra e o que espera

| Entra na primeira versão | Pode esperar |
| --- | --- |
| Cadastro, login e recuperação de senha | Login com redes sociais e integrações com muitas ferramentas |
| A função principal, bem feita | Funções secundárias pedidas por um cliente só |
| Separação dos dados de cada cliente | Personalização visual por cliente |
| Um ou dois planos, com cobrança automática | Muitos planos, cupons e descontos complexos |
| Painel simples para você administrar clientes e planos | Relatórios avançados e BI |
| E-mails automáticos essenciais (boas-vindas, pagamento, senha) | Aplicativo nativo, a menos que o uso seja no celular ou em campo |

## 3. Cada cliente com os seus dados

No SaaS, vários clientes usam o mesmo sistema (a arquitetura chamada de multi-tenant). O pior erro possível é um cliente ver os dados de outro. Há três formas comuns de separar:

- **Mesmo banco, com cada registro marcado pelo cliente dono:** mais simples e barata, exige disciplina em cada consulta.
- **Um esquema separado por cliente dentro do mesmo banco:** um meio-termo.
- **Um banco separado por cliente:** mais isolamento, mais custo e mais trabalho para atualizar.

Para a maioria dos MVPs, a primeira opção resolve, desde que o sistema filtre o cliente em todas as consultas e tenha **testes automáticos que tentam acessar dados de outro cliente** e precisam falhar. Decida isso no começo: trocar de modelo depois é caro.

## 4. Cobrança recorrente no Brasil

- **Meios de pagamento:** cartão de crédito recorrente, boleto e Pix Automático, que entrou em funcionamento em 16 de junho de 2025 e permite que o cliente autorize uma única vez as cobranças mensais. Explicamos como ele funciona no guia de [Pix Automático na cobrança recorrente](/blog/pix-automatico-cobranca-recorrente-whatsapp).
- **Use um gateway de pagamento,** em vez de construir a cobrança do zero. Compare as taxas na proposta comercial de cada um.
- **Quem confirma o pagamento é o aviso do gateway** (o webhook), e não a tela de "obrigado". O sistema libera, renova ou suspende o acesso a partir desses avisos.
- **Régua de cobrança:** lembrete antes do vencimento, aviso de falha, novas tentativas e, só no fim, a suspensão do acesso. Nunca apague dados automaticamente por inadimplência.
- **Nota fiscal automática** a cada pagamento. Para empresas do Simples, veja o que muda com o [Emissor Nacional da NFS-e](/blog/emissor-nacional-nfs-e-simples-nacional).

## 5. Se o SaaS tiver app: onde vender a assinatura

É aqui que muitos projetos tropeçam, e nenhuma decisão de tecnologia resolve depois. As regras abaixo foram conferidas em dezembro de 2026 e mudam com frequência, então confira as páginas oficiais antes de decidir:

| Situação | Apple (App Store) | Google Play |
| --- | --- | --- |
| Vender a assinatura dentro do app | Obrigatório usar a compra da Apple para liberar recursos digitais ([item 3.1.1](https://developer.apple.com/app-store/review/guidelines/)) | O Google Play Billing é exigido para software e serviços na nuvem vendidos no app ([política de pagamentos](https://support.google.com/googleplay/android-developer/answer/9858738)) |
| App só para acessar o que foi contratado no site | Permitido, desde que a assinatura também esteja à venda no app (item 3.1.3(b)) | Permitido: o app pode ser só de uso, sem vender nada |
| SaaS vendido diretamente a empresas, para os seus funcionários | Permitido liberar no app o que foi contratado fora, sem a compra da Apple (item 3.1.3(c)) | Mesmo caso do app só de uso |
| Comissão sobre assinaturas | 30% no primeiro ano e 15% depois, ou 15% desde o início no [Small Business Program](https://developer.apple.com/app-store/small-business-program/) | [15% sobre assinaturas](https://support.google.com/googleplay/android-developer/answer/112622) |

**No Brasil, a Apple mudou as regras em junho de 2026,** depois de um acordo com o CADE. A partir do iOS 26.5, apps da App Store no Brasil podem oferecer outro processador de pagamento ou um link para compra no site, ao lado da compra da Apple, com comissões próprias para cada caso. Os percentuais estão na [página oficial da Apple sobre distribuição no Brasil](https://developer.apple.com/support/app-distribution-in-brazil/). No Google, existe um programa de cobrança alternativa disponível no Brasil, com taxa reduzida.

O efeito no caixa é grande. Numa conta ilustrativa, 100 assinantes a R$ 50 por mês somam R$ 5.000 de receita recorrente. Vendendo pelo site, sai só a taxa do gateway. Vendendo pela loja com 15% de comissão, ficam R$ 4.250; com 30%, R$ 3.500. Por isso muitos SaaS vendidos para empresas são assinados no site, e o app serve para usar.

> **Tem uma ideia de SaaS?** Conte o problema que ele resolve e para quem, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa de investimento e prazo. [Fazer o pré-orçamento](/orcamento).

## 6. LGPD, termos e contrato

Num SaaS para empresas, o seu cliente costuma ser o controlador dos dados que ele cadastra, e o seu SaaS, o operador, que trata os dados conforme as instruções dele. Isso precisa estar nos termos de uso e no contrato. O sistema precisa de controle de acesso, registro das operações e uma forma de exportar e apagar os dados de um cliente que cancela. Em caso de incidente de segurança com risco relevante, a [ANPD exige comunicação em três dias úteis](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis). Detalhamos o tema no guia [LGPD e multas da ANPD](/blog/lgpd-multas-anpd-o-que-o-sistema-precisa-ter).

## 7. As métricas desde o primeiro mês

- **MRR (receita recorrente mensal):** quanto entra por mês com as assinaturas ativas.
- **Churn (cancelamento):** a porcentagem de clientes ou de receita que sai a cada mês.
- **Ativação:** quantos clientes novos chegam a usar a função principal nos primeiros dias.
- **CAC (custo de aquisição):** quanto custa conquistar um cliente.
- **LTV (valor do cliente ao longo do tempo):** quanto um cliente deixa de receita até cancelar.

Essas métricas devem sair do próprio sistema, e não de planilhas montadas à mão. Se o LTV não paga com folga o CAC, o problema é do modelo de negócio, e não da tecnologia.

## 8. Hospedagem, monitoramento e backup

Um SaaS fora do ar afeta todos os clientes de uma vez. Desde a primeira versão: hospedagem em nuvem com cópias de segurança automáticas e testadas, monitoramento de erros e de disponibilidade, ambiente de testes separado e alguém responsável por responder quando algo cai.

## O que deixar para a segunda versão

Integrações com dezenas de ferramentas, marketplace de extensões, personalização visual por cliente, muitos planos, aplicativo nativo (se o uso não for no celular) e relatórios avançados. Tudo isso pode vir depois que clientes pagantes mostrarem o que realmente importa.

## Como a Kafé Apps ajuda a criar um SaaS

Na Kafé Apps, criamos [plataformas web e SaaS](/servicos/plataformas-web-e-saas) e [MVPs para startups](/servicos/mvp-para-startups) seguindo a nossa [Metodologia 4Ds](/metodo): validação no Discovery, um MVP enxuto com separação de dados e cobrança automática desde o início, e evolução guiada pelos dados de uso. Quando o produto pede app, também desenvolvemos os [aplicativos](/servicos/desenvolvimento-de-aplicativos), já com a estratégia de cobrança definida.

Um exemplo: uma empreendedora que dava aulas de pilates queria transformar o sistema de agendamento do próprio estúdio num SaaS para outros estúdios. O plano inicial previa vender a assinatura dentro de um app. No Discovery, separamos os dois públicos: os donos de estúdio contratam pelo site, com cartão ou Pix, e usam um painel web; os alunos usam um app só para agendar aulas presenciais, que, por serem um serviço físico, não pagam comissão às lojas. Começamos com um plano, a agenda e a cobrança automática, e os primeiros estúdios pagantes chegaram antes de qualquer função extra.

## Perguntas frequentes

### O que é um SaaS?

É um software que roda na nuvem e é vendido por assinatura. Todos os clientes usam o mesmo sistema, cada um vendo apenas os próprios dados, e o fornecedor cuida da hospedagem, das atualizações e do suporte.

### Quanto custa criar um SaaS?

Depende do escopo da primeira versão, das integrações e de ter ou não aplicativo. Um MVP enxuto, com a função principal, separação de dados e cobrança automática, custa bem menos do que um produto completo, e permite validar o negócio antes de investir mais.

### Qual a melhor forma de cobrar assinatura no Brasil?

Cartão de crédito recorrente, boleto e Pix Automático, em funcionamento desde junho de 2025, por meio de um gateway de pagamento. O sistema deve confirmar cada pagamento pelo aviso automático do gateway e ter uma régua de cobrança para falhas.

### Se o meu SaaS tiver app, preciso cobrar pela Apple e pelo Google?

Para vender a assinatura dentro do app, em regra, sim, com comissão. Mas o app pode servir só para acessar o que foi contratado no site, com regras específicas de cada loja, e SaaS vendidos diretamente a empresas têm exceção na Apple. No Brasil, desde junho de 2026, a Apple também aceita pagamento alternativo e links para o site.

### O que é multi-tenant?

É a arquitetura em que vários clientes usam o mesmo sistema, com os dados de cada um separados. É a base de qualquer SaaS, e a separação precisa ser testada automaticamente para garantir que nenhum cliente veja os dados de outro.

### Quais métricas acompanhar num SaaS?

Receita recorrente mensal (MRR), cancelamentos (churn), ativação dos clientes novos, custo de aquisição (CAC) e valor do cliente ao longo do tempo (LTV). Elas devem sair do próprio sistema desde o primeiro mês.

## Resumo e próximo passo

Criar um SaaS começa pela validação, passa por um MVP com a função principal, dados separados por cliente e cobrança automática, e se sustenta com métricas acompanhadas desde o início. Se houver app, defina cedo onde a assinatura será vendida: essa escolha muda a margem do negócio.

Quer tirar o seu SaaS do papel? [Fale com a Kafé Apps](/contato).

## Fontes

- Apple: [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [Small Business Program](https://developer.apple.com/app-store/small-business-program/), [Assinaturas](https://developer.apple.com/app-store/subscriptions/) e [Distribuição de apps no Brasil](https://developer.apple.com/support/app-distribution-in-brazil/)
- Google Play: [Taxas de serviço](https://support.google.com/googleplay/android-developer/answer/112622) e [Política de pagamentos](https://support.google.com/googleplay/android-developer/answer/9858738)
- CADE: [Cade homologa TCC em investigação sobre práticas da Apple no iOS](https://www.gov.br/cade/pt-br/assuntos/noticias/cade-forma-maioria-pela-homologacao-de-tcc-em-investigacao-sobre-praticas-da-apple-no-ios)
- ANPD: [Comunicado de incidente de segurança](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis)
