---
title: 'Sistema de agendamento online: como funciona e quanto custa'
description: 'Como funciona um sistema de agendamento online, o que reduz as faltas, sinal por Pix, lembretes no WhatsApp, regras das lojas de apps e como calcular o custo.'
date: 2026-12-11
author: 'Equipe Kafé Apps'
tags: ['agendamento', 'sistema sob medida', 'pix', 'whatsapp']
draft: true
approved: true
---

Clínicas, oficinas, salões, quadras esportivas, escolas de música: muitos negócios vivem da agenda. E quase todos já passaram pela mesma cena: o horário marcado por mensagem que ninguém anotou, o cliente que não apareceu, a quadra reservada duas vezes. Um sistema de agendamento online resolve parte disso. A outra parte depende de entender que agenda não é só um calendário.

**Um sistema de agendamento online deixa o cliente ver os horários livres e reservar sozinho, aplica as regras do negócio (duração de cada serviço, intervalos, quem atende, qual sala ou quadra), confirma e lembra o horário, recebe sinal quando faz sentido e mostra tudo num painel. Sistemas prontos cobram mensalidade, que costuma crescer com o número de profissionais, unidades ou recursos; o sistema sob medida custa conforme o escopo. A comparação justa é o custo total em 12 meses, incluindo o que o sistema pronto não faz e você continua resolvendo à mão.**

## Como funciona, na prática

Um sistema de agendamento tem cinco partes:

1. **A página de reserva,** no site, num link enviado pelo WhatsApp ou num aplicativo, onde o cliente escolhe o serviço e o horário.
2. **As regras de disponibilidade,** que decidem quais horários aparecem como livres.
3. **A confirmação e os lembretes,** por e-mail, SMS ou WhatsApp.
4. **O pagamento,** quando o negócio cobra sinal ou o valor integral na reserva.
5. **O painel,** onde a equipe vê a agenda do dia, remarca, registra quem compareceu e acompanha os números.

A parte que mais diferencia um sistema do outro é a segunda.

## Agenda é regra de negócio, não calendário

Num calendário comum, um horário está livre ou ocupado. Num negócio, a conta é maior:

- **Quem e o quê atende.** Um horário só está livre se o profissional **e** o recurso estiverem livres: a sala, a cadeira, o equipamento, a quadra.
- **Duração por serviço.** Corte de cabelo leva 30 minutos; coloração, duas horas.
- **Intervalos.** Limpeza da sala, troca de turma, deslocamento.
- **Antecedência mínima e máxima.** Não aceitar reserva para daqui a 10 minutos, nem para daqui a seis meses.
- **Remarcação e cancelamento.** Até quando o cliente pode remarcar sozinho, e o que acontece com o sinal.

Pense num complexo de quadras esportivas: a quadra coberta custa mais à noite por causa da iluminação, os mensalistas têm horário fixo toda semana, as aulas usam a quadra e o professor ao mesmo tempo, e um torneio bloqueia três quadras num sábado. Um sistema genérico até mostra os horários, mas a regra de preço, os mensalistas e o torneio acabam numa planilha paralela. É nesse ponto que muitos negócios descobrem que o sistema pronto parou de servir.

## Faltas: o que reduz de verdade

### Lembretes funcionam, com ressalvas

Uma revisão sistemática da [Cochrane](https://www.cochrane.org/evidence/CD007458_mobile-phone-messaging-reminders-attendance-healthcare-appointments), sobre consultas de saúde, concluiu que lembretes por mensagem de texto aumentam o comparecimento em relação a não lembrar, com efeito parecido com o de lembretes por telefone. A própria revisão classifica as evidências como de qualidade baixa a moderada. Ou seja: lembrete ajuda, mas não faz milagre.

### Cadastro e registro de presença contam tanto quanto o lembrete

Um [estudo da USP](https://revistas.usp.br/rmrp/article/download/159626/154332/356524) sobre faltas em primeiras consultas de um hospital mostrou dois problemas que nenhum lembrete resolve. Dos 356 pacientes que faltaram, 299 não puderam ser contatados, por telefone inválido ou desligado, por exemplo. E, entre os que responderam, o motivo mais citado foi "eu não faltei a consulta". A lição para o sistema: validar o telefone na hora da reserva e registrar a presença de forma confiável. Sem isso, nem os lembretes chegam, nem os números de faltas são verdadeiros.

### Sinal pelo Pix

Cobrar um sinal na reserva reduz a reserva por impulso e compensa parte do prejuízo da falta. No sistema, o Pix é gerado na reserva e o horário só é confirmado quando o banco avisa, por webhook, que o pagamento caiu; se não cair em alguns minutos, o horário volta a ficar livre.

Sobre ficar com o sinal se o cliente faltar: o [Código Civil](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm) trata o sinal como "arras" e permite que quem o recebeu fique com ele se a outra parte desistir (art. 418). Mas, numa relação de consumo, o Código de Defesa do Consumidor pode limitar essa retenção. Escreva a política de cancelamento de forma clara, mostre-a antes do pagamento e valide o texto com um advogado.

Para mensalistas e planos recorrentes, o caminho é outro: o [Pix Automático](/blog/pix-automatico-cobranca-recorrente-whatsapp), que cobra todo mês com uma única autorização do cliente.

## Lembretes pelo WhatsApp: cuidado com a categoria

Pela API oficial do WhatsApp, cada mensagem enviada fora de uma conversa aberta usa um modelo aprovado pela Meta, numa categoria. Confirmações e lembretes costumam entrar como mensagens de utilidade, que precisam ser [não promocionais](https://developers.facebook.com/docs/whatsapp/updates-to-pricing/new-template-guidelines): um lembrete que também anuncia "aproveite 20% na próxima visita" vira marketing, com outro preço e outras regras. Quem decide a categoria é a Meta, na revisão do modelo. O que muda nas mensagens de marketing está no guia sobre a [API do WhatsApp em 2027](/blog/whatsapp-api-2027-mensagens-de-marketing).

## Integração com o Google Agenda

Muitos profissionais querem ver os horários no Google Agenda do celular, e alguns marcam compromissos pessoais ali. A integração existe e funciona, mas tem um detalhe que quebra em silêncio: o aviso de mudanças da API do Google Agenda funciona por canais que expiram, e o Google informa que [não há forma automática de renová-los](https://developers.google.com/workspace/calendar/api/guides/push). O sistema precisa renovar esses canais por conta própria. Se não fizer, a agenda para de sincronizar sem aviso.

## Precisa de aplicativo?

Na maioria dos casos, não: uma página de reserva que funciona bem no celular resolve, e o cliente não precisa baixar nada. Um aplicativo faz sentido quando o cliente agenda com frequência, quando há programa de fidelidade ou recursos do celular. Detalhamos essa escolha em [sistema web ou aplicativo](/blog/sistema-web-ou-aplicativo).

Se for aplicativo, atenção às regras de pagamento das lojas:

| O que é vendido no app | Apple (App Store) | Google Play |
| --- | --- | --- |
| Serviço presencial: consulta, aula na quadra, corte de cabelo | Deve usar outro meio de pagamento, e não a compra da Apple ([item 3.1.3(e)](https://developer.apple.com/app-store/review/guidelines/)) | O faturamento do Google Play [não pode ser usado](https://support.google.com/googleplay/android-developer/answer/9858738?hl=pt-BR) para serviços físicos |
| Atendimento online ao vivo entre duas pessoas, como consulta ou aula particular | Pode usar outro meio de pagamento (item 3.1.3(d)) | Avalie com a política de pagamentos do Google |
| Aula online ao vivo em grupo | Deve usar a compra da Apple (item 3.1.3(d)), salvo as opções alternativas disponíveis no Brasil | Avalie com a política de pagamentos do Google |

As opções de pagamento alternativo da Apple no Brasil, liberadas em 2026, estão explicadas no guia [como criar um SaaS](/blog/como-criar-um-saas).

## Dados de saúde pedem mais cuidado

A agenda de uma clínica pode revelar informações de saúde: o nome da especialidade, o procedimento, a frequência das consultas. Pela [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) (art. 5º, II), dado referente à saúde é dado pessoal sensível. Isso afeta o texto dos lembretes, quem na equipe vê o quê e onde os dados ficam guardados. Veja o guia de [LGPD no desenvolvimento de software](/blog/lgpd-no-desenvolvimento-de-software).

## Quanto custa: como fazer a conta

Não existe preço médio oficial para sistemas de agendamento. O que dá para fazer é entender como cada opção cobra e comparar o custo total.

**Sistemas prontos** costumam cobrar mensalidade, que cresce com o número de profissionais, de unidades ou de recursos, e alguns cobram também comissão sobre clientes novos vindos do marketplace deles, além de adicionais como lembretes por WhatsApp e taxas de pagamento.

**Sistemas sob medida** têm o custo de desenvolvimento, que depende das regras, integrações e plataformas, e depois a hospedagem e a [manutenção](/blog/manutencao-de-software-suporte-pos-lancamento).

Uma conta de 12 meses mais honesta soma:

- A mensalidade com todos os profissionais e unidades de hoje e dos próximos meses.
- Os adicionais e as taxas sobre pagamentos.
- As horas da equipe resolvendo à mão o que o sistema não faz: a planilha dos mensalistas, a conferência dos pagamentos, as remarcações por mensagem.
- O custo das faltas que continuam acontecendo.

### Quando cada opção faz sentido

| Situação | Sistema pronto | Sob medida |
| --- | --- | --- |
| Agenda simples, um profissional por horário | Costuma bastar | Raramente compensa |
| Regras próprias: recursos combinados, preços por horário, turmas | Vira remendo | Faz sentido |
| Integração com o seu sistema de gestão, ERP ou prontuário | Depende do que o fornecedor oferece | Feita sob medida |
| Mensalidade crescendo com a equipe | Pesa com o tempo | Custo não cresce por profissional |
| A agenda é parte do produto que você vende | Limita o produto | Faz sentido |

Para uma comparação mais ampla, veja [sistema sob medida ou software pronto](/blog/sistema-sob-medida-ou-software-pronto).

> **A agenda do seu negócio vive em planilha e WhatsApp?** Conte como ela funciona hoje, e a Kafeína, nossa assistente de pré-orçamento, dá uma primeira estimativa. [Fazer o pré-orçamento](/orcamento).

## Como a Kafé Apps desenvolve sistemas de agendamento

Na etapa de Discovery da nossa [Metodologia 4Ds](/metodo), mapeamos as regras da agenda antes de desenhar qualquer tela: recursos, durações, intervalos, sinal, remarcação. Desenvolvemos a página de reserva, o painel e as integrações com Pix, WhatsApp e Google Agenda, como [plataforma web](/servicos/plataformas-web-e-saas), [aplicativo](/servicos/desenvolvimento-de-aplicativos) ou dentro do [sistema interno](/servicos/sistemas-internos-e-automacao) que a empresa já usa.

Um exemplo: um centro automotivo com quatro boxes nos procurou porque a agenda vivia no WhatsApp do gerente. Um alinhamento ocupa um box e um mecânico por 40 minutos; uma revisão completa, um box por duas horas, com dois mecânicos em parte do tempo. Nenhum sistema pronto que eles testaram combinava box e mecânico. Montamos a agenda por recurso, o lembrete pelo WhatsApp na véspera, com opção de remarcar pelo link, e um sinal pelo Pix só para os serviços longos. A maior mudança, no fim, foi o registro de presença: pela primeira vez, a oficina soube quantas faltas realmente tinha, e por qual serviço.

## Perguntas frequentes

### Quanto custa um sistema de agendamento online?

Não existe preço médio oficial. Sistemas prontos cobram mensalidade, que geralmente cresce com profissionais, unidades ou recursos, mais adicionais e taxas. O sob medida custa conforme as regras, integrações e plataformas. Compare o custo total em 12 meses, incluindo o trabalho manual que continua.

### Lembrete de agendamento realmente reduz as faltas?

Ajuda. Uma revisão da Cochrane sobre consultas de saúde mostrou que lembretes por mensagem aumentam o comparecimento, com evidências de qualidade baixa a moderada. Telefone validado na reserva e registro confiável de presença também fazem diferença.

### Posso ficar com o sinal se o cliente faltar?

O Código Civil permite reter o sinal, chamado de arras, quando a outra parte desiste (art. 418). Numa relação de consumo, porém, o Código de Defesa do Consumidor pode limitar a retenção. Deixe a política clara antes do pagamento e valide o texto com um advogado.

### Aplicativo de agendamento paga comissão para a Apple ou o Google?

Para serviços presenciais, não: a Apple exige outro meio de pagamento (item 3.1.3(e)), e o Google não permite o próprio faturamento para serviços físicos. Aulas online ao vivo em grupo vendidas no app do iPhone, por outro lado, devem usar a compra da Apple, salvo as opções alternativas disponíveis no Brasil.

### O lembrete pelo WhatsApp é mensagem de utilidade ou de marketing?

É de utilidade quando não tem nenhum conteúdo promocional. Se o lembrete também oferece desconto ou anuncia novidades, tende a ser classificado como marketing. Quem decide a categoria é a Meta, na revisão do modelo de mensagem.

### O cliente precisa baixar um aplicativo para agendar?

Não necessariamente. Uma página de reserva que funciona bem no celular atende a maioria dos negócios. O aplicativo faz sentido quando o cliente agenda com muita frequência ou quando há fidelidade e recursos do celular envolvidos.

## Resumo e próximo passo

Um bom sistema de agendamento é, antes de tudo, as regras do seu negócio funcionando sozinhas: recursos, durações, intervalos, sinal e remarcação. Lembretes ajudam com as faltas, mas cadastro validado e registro de presença contam tanto quanto eles. Na hora de escolher, compare o custo total em 12 meses, e não só a mensalidade.

Quer tirar a agenda do WhatsApp e da planilha? [Fale com a Kafé Apps](/contato).

## Fontes

- Cochrane: [Lembretes por mensagem de celular para consultas de saúde](https://www.cochrane.org/evidence/CD007458_mobile-phone-messaging-reminders-attendance-healthcare-appointments)
- Revista Medicina (Ribeirão Preto), USP: [estudo sobre faltas em primeiras consultas](https://revistas.usp.br/rmrp/article/download/159626/154332/356524)
- Planalto: [Código Civil](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm) e [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- Apple: [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- Google Play: [Política de pagamentos](https://support.google.com/googleplay/android-developer/answer/9858738?hl=pt-BR)
- Meta: [Diretrizes de modelos de mensagem do WhatsApp](https://developers.facebook.com/docs/whatsapp/updates-to-pricing/new-template-guidelines)
- Google: [Notificações push da API do Google Agenda](https://developers.google.com/workspace/calendar/api/guides/push)
