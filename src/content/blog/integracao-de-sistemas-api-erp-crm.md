---
title: 'Integração de sistemas via API: ERP, CRM, Pix e WhatsApp'
description: 'Como integrar ERP, CRM, Pix e WhatsApp por API sem criar caos: dono de cada dado, falhas e novas tentativas, duplicidade, segurança e um plano em sete passos.'
date: 2026-12-10
author: 'Equipe Kafé Apps'
tags: ['integração de sistemas', 'api', 'erp', 'automação']
draft: true
approved: true
---

O pedido entra pela loja virtual, alguém digita no ERP. O cliente fecha pelo WhatsApp, alguém copia para o CRM. O Pix cai na conta, alguém confere o extrato e dá baixa na planilha. Cada ferramenta funciona bem sozinha, mas entre elas existe uma pessoa fazendo o papel de integração, com atraso, erro de digitação e retrabalho.

**Integrar sistemas por API é fazer as ferramentas da empresa trocarem dados sozinhas, sem ninguém copiar e colar. Para não virar caos, três regras valem para qualquer integração: cada dado tem um único sistema dono, toda integração sabe o que fazer quando algo falha (fila, nova tentativa e alerta) e nenhum reenvio pode criar registros duplicados.** Com isso definido, ERP, CRM, Pix e WhatsApp passam a funcionar como um sistema só.

## O que é integração de sistemas

Integração é qualquer forma de um sistema enviar ou buscar dados em outro automaticamente. As formas mais comuns:

- **API:** a "porta de entrada" documentada de um sistema, por onde outro sistema pode consultar ou enviar dados, com login e regras próprias. Ex.: o ERP consulta na API da loja virtual os pedidos do dia.
- **Webhook:** o aviso automático que um sistema manda quando algo acontece. Ex.: o banco avisa o seu sistema, na hora, que um Pix foi pago.
- **Consulta periódica:** quando não há aviso, um sistema pergunta ao outro de tempos em tempos se há novidades. É mais simples, mas tem atraso e gasta o limite de uso da API.
- **Arquivos:** troca de planilhas ou arquivos padronizados (como o retorno bancário). Ainda é comum com sistemas antigos.

## Sinais de que a empresa precisa integrar

- Alguém passa horas por semana copiando dados de uma ferramenta para outra.
- O mesmo cliente aparece com dados diferentes em cada sistema.
- A conferência de pagamentos é feita olhando o extrato.
- O estoque do site não bate com o do ERP, e a loja vende o que não tem.
- Ninguém consegue responder "quanto vendemos hoje?" sem juntar três relatórios.

## Primeiro passo: cada dado com um único dono

A pergunta certa não é "esse sistema tem API?", e sim "qual sistema manda em cada dado?". Quando dois sistemas podem alterar o mesmo dado, cedo ou tarde eles discordam, e ninguém sabe qual está certo. Um exemplo de divisão:

| Dado | Sistema dono | Quem só consulta |
| --- | --- | --- |
| Cliente e oportunidades de venda | CRM | ERP, WhatsApp |
| Pedido, nota fiscal e faturamento | ERP | CRM, loja virtual |
| Estoque e preço | ERP | Loja virtual, marketplaces |
| Pagamento e status do Pix | Banco ou instituição de pagamento | ERP, financeiro |
| Conversas e atendimento | Plataforma de atendimento do WhatsApp | CRM |

Com o dono definido, a integração deixa de ser uma via de mão dupla para tudo e passa a ter direção clara: o dono publica, os outros recebem.

## Uma via ou duas vias?

**Integração em uma via** (o pedido sai da loja e entra no ERP) é bem mais simples do que **sincronização em duas vias** (o cadastro pode mudar nos dois lados e precisa ficar igual). A segunda exige regras para conflitos: o que acontece se o vendedor muda o telefone no CRM e o financeiro muda no ERP no mesmo dia? Sempre que possível, prefira uma via, com um dono claro.

## Conector pronto, ferramenta sem código ou integração sob medida

| Opção | Quando faz sentido | Limite |
| --- | --- | --- |
| Conector pronto do próprio sistema | Os dois sistemas já se conectam oficialmente e cobrem o que você precisa | Pouca flexibilidade nas regras |
| Ferramentas sem código (Zapier, Make, n8n) | Fluxos simples, volume baixo e risco controlado | Ficam frágeis com regras complexas, muito volume ou dados críticos |
| Integração sob medida | Regras próprias, volume alto, dados críticos como pagamentos e notas | Exige desenvolvimento e manutenção |

Muitas empresas começam com um conector ou uma ferramenta sem código e migram para a integração sob medida quando o fluxo vira crítico. Também vale perguntar se não é melhor eliminar uma ferramenta em vez de integrá-la: às vezes, a melhor integração é ter um sistema a menos.

## O que acontece quando algo falha

Toda integração vai falhar em algum momento: o outro sistema sai do ar, a senha de acesso vence, um dado chega incompleto, o limite de uso da API estoura. A diferença entre uma integração boa e uma ruim é o que acontece nessa hora:

- **Fila:** cada envio entra numa fila e só sai dela quando for confirmado. Se o destino estiver fora do ar, nada se perde.
- **Nova tentativa com intervalos crescentes:** tenta de novo em alguns segundos, depois em minutos, até um limite. Quando a API responde que recebeu pedidos demais (o [erro 429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429)), ela pode informar quanto tempo esperar, e a integração deve respeitar.
- **Sem duplicidade:** se a resposta não chegou, a integração não sabe se o pedido foi criado. Por isso, cada envio leva uma identificação única, e repetir o envio não cria um segundo pedido. É o que a documentação da Stripe chama de [chave de idempotência](https://docs.stripe.com/api/idempotent_requests). Se a API não oferecer isso, a integração procura o registro antes de criar outro.
- **Lista de pendências:** erros de dados (CPF inválido, produto sem cadastro) não adiantam ser repetidos. Eles vão para uma lista que alguém da equipe resolve.
- **Alertas e registro:** cada envio fica registrado, e alguém é avisado quando os erros passam do normal. Sem registro, descobrir por que um pedido sumiu vira investigação manual.

> **Sua equipe ainda copia dados entre sistemas?** Conte quais ferramentas a empresa usa e receba uma primeira estimativa da integração. [Fazer o pré-orçamento](/orcamento).

## Segurança e LGPD

- **Uma credencial para cada integração,** com o mínimo de permissão necessário, guardada num cofre de senhas e nunca dentro do código ou de planilhas.
- **Troca periódica das credenciais** e revogação imediata quando alguém sai da empresa ou um fornecedor deixa o projeto.
- **Autorização em cada registro.** O primeiro item do [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10), a lista de riscos mais conhecida para APIs, é justamente a falha em conferir se quem pede um dado tem direito àquele registro específico.
- **Só os dados necessários.** Pela LGPD, dados pessoais devem circular apenas para a finalidade definida. Se o CRM não precisa do CPF, a integração não deve enviá-lo.

## Exemplos comuns

- **Loja virtual e ERP:** pedidos entram no ERP sozinhos, a nota sai do ERP e o estoque atualizado volta para a loja. É o ponto que mais sofre nos picos, como mostramos nas [lições da Black Friday 2026](/blog/black-friday-2026-licoes-para-o-seu-e-commerce).
- **CRM e WhatsApp:** cada conversa fica no histórico do cliente no CRM, e o vendedor vê tudo num lugar só. Atenção às [mudanças da API do WhatsApp até 2027](/blog/whatsapp-api-2027-mensagens-de-marketing).
- **Pix e financeiro:** o aviso de pagamento do banco dá baixa automática na conta a receber, sem conferência de extrato. Para mensalidades, veja o guia de [Pix Automático na cobrança recorrente](/blog/pix-automatico-cobranca-recorrente-whatsapp), e, para conciliar com dados de vários bancos, o de [Open Finance para empresas](/blog/open-finance-para-empresas).
- **ERP e marketplaces:** preço e estoque saem de um lugar só para todos os canais de venda.

## Um plano em sete passos

1. **Liste os dados e os eventos:** o que precisa ir de onde para onde, em que momento e em que volume por dia.
2. **Defina o dono de cada dado** e se a integração será de uma ou de duas vias.
3. **Consulte a documentação das APIs:** o que cada uma oferece, como é o acesso, quais são os limites de uso e se há ambiente de testes e webhooks.
4. **Mapeie os campos:** de onde vem cada informação, para onde vai e com que regra (por exemplo, procurar o cliente pelo CNPJ antes de cadastrar um novo).
5. **Planeje as falhas:** fila, novas tentativas, lista de pendências e quem recebe os alertas.
6. **Teste em ambiente de testes,** incluindo os casos ruins: envio repetido, destino fora do ar, dado incompleto.
7. **Monitore em produção:** falhas por dia, tempo desde a última troca de dados, conferência periódica entre os sistemas e vencimento das credenciais.

## Como a Kafé Apps integra sistemas

Na Kafé Apps, integrações fazem parte do dia a dia dos projetos de [sistemas internos e automação](/servicos/sistemas-internos-e-automacao) e de [plataformas web e SaaS](/servicos/plataformas-web-e-saas). Começamos mapeando os dados e os donos de cada um, testamos em ambiente de homologação e entregamos a integração com fila, novas tentativas, registro de cada envio e alertas. Quando uma ferramenta pronta resolve, dizemos isso.

Um exemplo: uma importadora que atendemos vendia pela loja própria e por dois marketplaces, com um ERP no meio ligado por uma ferramenta sem código. Em dias de movimento, a ferramenta repetia envios quando o ERP demorava a responder, e pedidos apareciam em dobro, com nota emitida duas vezes. Trocamos o fluxo por uma integração sob medida com fila, identificação única de cada pedido e uma lista de pendências para erros de cadastro. Os pedidos duplicados acabaram, e o estoque passou a sair de um lugar só para os três canais.

## Perguntas frequentes

### O que é integração de sistemas via API?

É quando um sistema usa a interface documentada de outro (a API) para enviar ou buscar dados automaticamente, com login e regras próprias. Ela substitui o trabalho manual de copiar dados entre ferramentas, como digitar no ERP os pedidos da loja virtual.

### Qual a diferença entre API e webhook?

Na API, o seu sistema pergunta ou envia algo quando precisa. No webhook, o outro sistema avisa o seu na hora em que algo acontece, como um pagamento confirmado. Muitas integrações usam os dois: o webhook avisa e a API busca os detalhes.

### Zapier, Make ou n8n substituem uma integração sob medida?

Em fluxos simples, com pouco volume e risco controlado, sim. Quando há regras complexas, volume alto ou dados críticos, como pagamentos e notas fiscais, uma integração sob medida com fila, novas tentativas e controle de duplicidade costuma ser mais segura.

### Como evitar dados duplicados entre sistemas?

Definindo um único sistema dono para cada dado, usando identificadores consistentes (como o CNPJ ou o número do pedido) e garantindo que repetir um envio não crie um novo registro, com chaves de idempotência ou uma consulta antes de criar.

### Dá para integrar um sistema antigo que não tem API?

Muitas vezes, sim, por meio do banco de dados, de arquivos que o sistema já gera ou de uma camada de API criada em volta dele. Isso exige mais testes e cuidado com segurança, e costuma ser o primeiro passo para [modernizar um sistema legado](/blog/sistema-legado-modernizar-ou-refazer).

### A integração precisa ser em tempo real?

Nem sempre. Pagamentos e estoque em dias de movimento pedem rapidez, mas muitos fluxos funcionam bem com sincronização a cada poucos minutos ou uma vez por dia. Tempo real custa mais e só vale onde o atraso causa prejuízo.

## Resumo e próximo passo

Uma boa integração não aparece na rotina: os dados simplesmente estão onde precisam estar. Para chegar lá, defina o dono de cada dado, prefira fluxos de uma via, planeje as falhas desde o início, evite duplicidade e cuide das credenciais e dos dados pessoais.

Quer conectar os sistemas da sua empresa? [Fale com a Kafé Apps](/contato) e conte quais ferramentas você usa hoje.

## Fontes

- MDN Web Docs: [429 Too Many Requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429)
- Stripe: [Idempotent requests](https://docs.stripe.com/api/idempotent_requests)
- OWASP: [API Security Top 10 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10)
