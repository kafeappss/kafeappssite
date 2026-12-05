---
title: 'Emissor Nacional da NFS-e no Simples: o que muda no seu ERP'
description: 'Desde 1º de novembro de 2026, ME e EPP do Simples emitem NFS-e pelo Emissor Nacional. Veja o que muda no seu sistema, na integração com o ERP e em 2027.'
date: 2026-12-06
tags: ['nfs-e', 'simples nacional', 'reforma tributária', 'erp', 'integração de sistemas']
draft: true
approved: true
---

Se a sua empresa é do Simples Nacional e presta serviços, a forma de emitir nota fiscal mudou. A NFS-e deixou de sair do sistema de cada prefeitura e passou a ser emitida no padrão nacional. Para quem emite poucas notas, a mudança pode ser só um novo site. Para quem emite pelo ERP ou por um sistema próprio, é preciso olhar a integração com cuidado.

**Desde 1º de novembro de 2026, microempresas (ME) e empresas de pequeno porte (EPP) do Simples Nacional são obrigadas a emitir a NFS-e pelo Emissor Nacional: pelo portal, pelo aplicativo ou por um sistema integrado à API nacional.** Não é obrigatório trocar de ERP, mas ele precisa emitir pelo canal nacional e estar preparado para os campos de IBS e CBS, que chegam em 2027.

> Este artigo explica o impacto nos sistemas. Ele não substitui a orientação do seu contador, que conhece as particularidades da sua empresa e do seu município.

## O que mudou na NFS-e do Simples Nacional

A obrigação foi criada pelo Comitê Gestor do Simples Nacional (CGSN). A primeira data prevista era 1º de setembro de 2026, mas a [Resolução CGSN nº 191, de 4 de agosto de 2026](https://fenacon.org.br/noticias/simples-nacional-nfs-e-nacional-sera-obrigatoria-para-me-e-epp-a-partir-de-1o-de-novembro-de-2026/), adiou o início para **1º de novembro de 2026** e revogou a resolução anterior.

Na prática, isso significa:

- **Quem está obrigado:** ME e EPP optantes pelo Simples Nacional que emitem nota de serviço.
- **Por onde emitir:** pelo [Emissor Nacional](https://www.nfse.gov.br/EmissorNacional) na web, pelo aplicativo ou por um sistema (ERP, plataforma de cobrança, sistema próprio) integrado à API da Sefin Nacional.
- **Validade:** a NFS-e no padrão nacional vale em todo o território brasileiro.
- **E o MEI?** O microempreendedor individual já emite pelo padrão nacional desde setembro de 2023. Para ele, nada muda agora.

O ganho prometido é a padronização. Antes, cada município tinha o seu sistema, o seu layout e as suas regras de envio. Com o padrão nacional, um mesmo formato de nota e uma mesma API valem para o país inteiro, o que simplifica a vida de quem atende clientes em várias cidades.

## Preciso trocar o meu sistema de emissão?

Não necessariamente. O que importa é **por onde** o seu sistema emite. Há três situações comuns:

1. **Você emite direto no site da prefeitura.** Passa a emitir no portal ou no aplicativo do Emissor Nacional. Não há sistema para adaptar, só um novo cadastro e um novo hábito.
2. **O seu ERP já emite pelo padrão nacional.** Ótimo: confirme com o fornecedor se a integração com a API nacional está ativa para a sua empresa e se o cadastro de serviços está correto.
3. **O seu ERP ou sistema próprio emitia pela API da prefeitura.** Este é o caso que exige trabalho. A integração precisa ser refeita para a API nacional, com o novo layout da nota.

Se a empresa usa um sistema feito sob medida, vale pedir ao time técnico um diagnóstico rápido: de onde as notas saem hoje, quantas são por mês e o que acontece quando o envio falha.

## Como funciona a integração do ERP com a API nacional

Em vez de preencher a nota em uma tela, o sistema monta a declaração do serviço prestado e envia para a API nacional, que valida os dados e devolve a NFS-e autorizada. Alguns cuidados fazem a diferença entre uma integração tranquila e uma fila de notas rejeitadas:

- **Cadastro correto antes de tudo.** Código de tributação nacional do serviço, CNAE, município de incidência e regime tributário precisam estar certos no cadastro. Boa parte das rejeições nasce aí, não no código.
- **Ambiente de testes.** O Portal Nacional oferece um ambiente de produção restrita (homologação). Teste todos os tipos de nota que a empresa emite, inclusive cancelamento e substituição, antes de virar a chave.
- **Certificado digital.** A integração por API costuma exigir o certificado digital da empresa. Confira o tipo, a validade e quem cuida da renovação, para a emissão não parar no dia em que ele vencer.
- **Fila e reprocessamento.** A API pode ficar lenta ou indisponível. O sistema precisa guardar o pedido, tentar de novo com intervalo crescente e consultar o status depois, sem emitir a mesma nota duas vezes.
- **Registro de tudo.** Guarde o XML de cada nota, o retorno da API e o histórico de erros. Isso ajuda o contador, a auditoria e o suporte.
- **Atualizações do layout.** O padrão nacional recebe notas técnicas com mudanças de campos e regras. Alguém precisa acompanhar e aplicar essas mudanças no prazo.

## E a reforma tributária? IBS e CBS na nota em 2027

A NFS-e nacional também é a base para os novos tributos da reforma, o IBS e a CBS, que passam a aparecer na nota. Para o Simples Nacional, o [Ato Conjunto RFB/CGIBS nº 7, de 11 de novembro de 2026](https://www.gov.br/nfse/pt-br/noticias/cgnfs-e-informa-ato-conjunto-rfb-cgibs-no-7-2026-atualiza-o-cronograma-de-obrigatoriedade-de-emissao-da-nfs-e-para-ibs-e-cbs), escalonou as datas:

| A partir de | O que entra para o Simples Nacional |
| --- | --- |
| 1º de janeiro de 2027 | Campos de IBS e CBS para a maior parte dos serviços, como os serviços gerais da lista da LC 116, bens imateriais, condomínios e locações |
| 1º de março de 2027 | As demais hipóteses, como plataformas digitais e alguns subitens específicos da LC 116 |

Ou seja: quem adaptou o sistema só para emitir pelo padrão nacional ainda tem uma segunda etapa pela frente. O ideal é fazer as duas adaptações no mesmo projeto, em vez de mexer na integração duas vezes em poucos meses.

> **Sua empresa emite notas pelo ERP ou por um sistema próprio?** Integrações com APIs de governo e de pagamento fazem parte do nosso dia a dia. [Veja como trabalhamos com sistemas e automação](/servicos/sistemas-internos-e-automacao).

## Checklist para o seu sistema de notas

- Sei por qual canal a empresa emite hoje: portal, aplicativo, ERP ou sistema próprio.
- O cadastro de serviços tem o código de tributação nacional e o CNAE corretos.
- A integração foi testada no ambiente de homologação, inclusive cancelamentos.
- O certificado digital está válido e tem um responsável pela renovação.
- O sistema tem fila, reprocessamento e registro dos envios.
- O fornecedor ou o time técnico tem um plano para os campos de IBS e CBS em 2027.
- O contador validou as regras do seu município e do seu tipo de serviço.

## Como a Kafé Apps ajuda nessa adaptação

Na Kafé Apps, integrar sistemas a APIs de governo e de pagamento faz parte do nosso dia a dia em [sistemas internos e automação](/servicos/sistemas-internos-e-automacao). Começamos pelo diagnóstico (de onde saem as notas, quanto se emite, onde estão os erros), testamos tudo em homologação e entregamos a integração com fila, reprocessamento e registro dos envios. Se fizer sentido, já deixamos o sistema preparado para o IBS e a CBS de 2027.

Um exemplo: uma prestadora de serviços de manutenção que atendemos emitia as notas no portal da prefeitura, uma a uma, no fim do mês. Integramos o sistema de ordens de serviço à API de emissão, com fila e reprocessamento, e o que mais deu trabalho não foi o código: foi acertar com o contador o cadastro dos serviços e os códigos de tributação, e entender cada rejeição na homologação. Depois de algumas semanas de testes, as notas passaram a sair junto com o fechamento de cada ordem de serviço, e o fim do mês deixou de ser um mutirão.

## Perguntas frequentes

### Empresa do Simples Nacional é obrigada a emitir NFS-e pelo Emissor Nacional?

Sim. Desde 1º de novembro de 2026, microempresas e empresas de pequeno porte do Simples Nacional devem emitir a NFS-e pelo Emissor Nacional, conforme a Resolução CGSN nº 191/2026. A emissão pode ser feita pelo portal, pelo aplicativo ou por um sistema integrado à API nacional.

### Preciso trocar de ERP por causa da NFS-e nacional?

Não necessariamente. Se o seu ERP já emite pelo padrão nacional, basta conferir a integração e o cadastro. Se ele emitia pela API da prefeitura, a integração precisa ser adaptada para a API nacional, o que pode ser feito pelo fornecedor ou por um time técnico.

### O MEI também precisa usar o Emissor Nacional?

Sim, e já usa há mais tempo: o MEI emite a NFS-e pelo padrão nacional desde setembro de 2023. A regra de novembro de 2026 estendeu a obrigação para as ME e EPP do Simples Nacional.

### Quando o IBS e a CBS passam a aparecer na NFS-e do Simples?

Pelo Ato Conjunto RFB/CGIBS nº 7/2026, a partir de 1º de janeiro de 2027 para a maior parte dos serviços e a partir de 1º de março de 2027 para as demais hipóteses, como plataformas digitais.

### Dá para emitir a NFS-e nacional direto do meu sistema?

Sim. O sistema pode ser integrado à API da Sefin Nacional e emitir as notas automaticamente. Para isso, ele precisa seguir o layout nacional, usar o certificado digital da empresa e ser testado no ambiente de homologação antes de ir para produção.

## Resumo e próximo passo

A NFS-e do Simples Nacional agora sai do Emissor Nacional, e em 2027 ganha os campos de IBS e CBS. Para quem emite pelo ERP, a pergunta não é se o sistema vai mudar, mas quando e com quanto cuidado. Quanto antes a integração estiver testada, menor o risco de nota parada no fim do mês.

Quer um diagnóstico do seu sistema de notas? [Fale com a Kafé Apps](/contato) e conte como a sua empresa emite hoje.

## Fontes

- Fenacon: [NFS-e Nacional será obrigatória para ME e EPP a partir de 1º de novembro de 2026](https://fenacon.org.br/noticias/simples-nacional-nfs-e-nacional-sera-obrigatoria-para-me-e-epp-a-partir-de-1o-de-novembro-de-2026/)
- CRC SP: [NFS-e nacional para empresas do Simples é adiada para novembro](https://online.crcsp.org.br/portal/noticias/noticia.asp?c=11261)
- Portal da NFS-e (gov.br): [Ato Conjunto RFB/CGIBS nº 7/2026 atualiza o cronograma de IBS e CBS](https://www.gov.br/nfse/pt-br/noticias/cgnfs-e-informa-ato-conjunto-rfb-cgibs-no-7-2026-atualiza-o-cronograma-de-obrigatoriedade-de-emissao-da-nfs-e-para-ibs-e-cbs)
- Portal da NFS-e (gov.br): [Perguntas frequentes](https://www.gov.br/nfse/pt-br/perguntas-frequentes)
