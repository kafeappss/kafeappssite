# Conteúdo do Relatório Kafé de Tendências 2027. Texto próprio; dados de fontes primárias
# consultadas entre 1º e 5/12/2026 (ver pesquisa-relatorio/relatorio.md).

BLOG = 'https://www.kafeapps.com.br/blog/'

SOBRE = [
    'Este relatório reúne oito tendências que devem afetar, em 2027, pequenas e médias empresas, indústrias e startups que compram ou constroem software. Quatro vêm da tecnologia: agentes de IA no desenvolvimento, segurança do software feito com IA, custo da IA e busca com respostas de IA. Quatro vêm do calendário brasileiro: reforma tributária, Pix, WhatsApp e regras para dados e IA.',
    'Para cada tendência, você encontra o que está acontecendo, os números que sustentam a análise e o que fazer em 2027. Usamos fontes primárias sempre que possível: leis publicadas no Planalto, normas do Banco Central, comunicados da Receita Federal, documentação da Meta e do Google e pesquisas do IBGE e do Cetic.br. Cada número traz a fonte, e a lista completa, com os links, está no fim.',
    'A pesquisa foi concluída em 5 de dezembro de 2026. Regras e datas podem mudar depois disso. Este material não substitui a orientação do seu contador ou advogado.',
]

SELOS = [
    ('Em norma', 'Data ou regra publicada em lei, resolução ou norma oficial.'),
    ('Anunciado', 'Comunicado oficial de empresa ou órgão, ainda sem norma ou com detalhes pendentes.'),
    ('Previsão', 'Estimativa de analistas, de mercado ou de entidades do setor.'),
    ('Em tramitação', 'Proposta de lei ainda em análise no Congresso.'),
]

TENDENCIAS = [
    {
        'frente': 'Tecnologia',
        'titulo': 'Agentes de IA entram no time de software',
        'tese': 'Em 2027, boa parte do código passa a ser escrita por agentes de IA que pesquisam, implementam e testam tarefas inteiras. A escrita fica mais rápida e mais barata. O que continua dependendo de pessoas é decidir o que construir, revisar e aprovar. Para quem contrata, a pergunta muda de "quantas horas?" para "qual é o processo?": especificação clara, testes e revisão humana antes de qualquer coisa ir para produção.',
        'dados': [
            ('90%', 'dos profissionais de software usam IA no trabalho.', 'Google Cloud, relatório DORA 2025', None),
            ('+41%', 'de complexidade no código depois da adoção de uma ferramenta de programação com IA, com 30% mais alertas de análise estática. O ganho de velocidade se dissipou em dois meses.', 'Carnegie Mellon, MSR 2026', None),
            ('Top 10', 'O "Agent Coding Harness", um controle em circuito fechado sobre os agentes que programam, entrou na lista de tendências estratégicas de 2027 do Gartner.', 'Gartner, 20/10/2026, divulgado pela ABES', None),
        ],
        'acoes': [
            'Peça ao fornecedor o fluxo completo: especificação com critérios de aceite, agente trabalhando em ambiente isolado e revisão humana antes da produção.',
            'Contrate por entrega aprovada, e não por hora, e reserve tempo da sua equipe para homologar.',
            'Garanta que o histórico de tarefas, os testes e as configurações dos agentes fiquem com a sua empresa.',
            'Meça retrabalho e incidentes, e não só velocidade.',
        ],
        'blog': [('Agentic SDLC para o dono do negócio', 'agentic-sdlc-para-dono-de-negocio'), ('Agent harness e evals', 'agent-harness-e-evals-o-que-sao'), ('IA que escreve código: o que muda', 'ia-que-escreve-codigo-o-que-muda')],
    },
    {
        'frente': 'Tecnologia',
        'titulo': 'Segurança no software feito com IA',
        'tese': 'Código escrito por IA não é seguro nem inseguro por natureza: depende do processo em volta. Em 2027, o risco cresce em duas frentes. Uma é a falha no próprio código, como vulnerabilidades e bibliotecas que não existem. A outra é o agente com acesso demais a sistemas e dados. A resposta não é proibir a IA, e sim cercá-la de revisão humana, varreduras automáticas e permissões mínimas.',
        'dados': [
            ('38%', 'das amostras de código gerado por IA, sem revisão humana, ainda tinham vulnerabilidades. Antes, eram 44%.', 'Veracode, 29/10/2026', None),
            ('21,7%', 'dos casos testados com modelos abertos sugeriram bibliotecas que não existem. Nos modelos comerciais, ao menos 5,2%.', 'USENIX Security 2025', None),
            ('25%', 'das violações de segurança corporativa terão origem no uso indevido de agentes de IA até 2028.', 'Gartner, 20/10/2026', 'Previsão'),
        ],
        'acoes': [
            'Ponha no contrato a revisão humana de cada alteração e varreduras de código, dependências e chaves expostas.',
            'Exija na entrega o inventário de componentes do software (SBOM).',
            'Dê a cada agente só as permissões necessárias, registre o que ele faz e deixe as ações sensíveis para uma pessoa.',
            'Confira se cada biblioteca sugerida pela IA existe e é a oficial antes de instalar.',
        ],
        'blog': [('Código gerado por IA é seguro?', 'seguranca-em-codigo-gerado-por-ia'), ('Agent harness e evals', 'agent-harness-e-evals-o-que-sao')],
    },
    {
        'frente': 'Tecnologia',
        'titulo': 'IA com orçamento: o modelo certo para cada tarefa',
        'tese': 'A conta da IA não é o projeto: é o uso de cada mês, que cresce a cada cliente atendido e a cada documento lido. Em 2027, quem controla esse custo escolhe o modelo por tarefa, usa cache e processamento em lote, define teto de gasto e mede o custo por resultado. Modelos menores e de pesos abertos ampliam as opções e reduzem a dependência de um só fornecedor.',
        'dados': [
            ('40x', 'de diferença de preço entre o maior e o menor modelo de um mesmo fornecedor: US$ 4 contra US$ 0,10 por milhão de tokens de entrada.', 'Anthropic, tabela de preços, consultada em 05/12/2026', None),
            ('50%', 'de desconto no processamento em lote, para tarefas que não precisam de resposta imediata.', 'Anthropic e OpenAI, documentação', None),
            ('25%', 'das iniciativas de IA entregaram o retorno esperado, segundo 2.000 CEOs ouvidos.', 'IBM, CEO Study 2025', None),
        ],
        'acoes': [
            'Defina um teto rígido de gasto por projeto: um alerta sozinho não bloqueia nada.',
            'Teste cada tarefa num modelo menor antes de usar o maior, use lote para o que não é urgente e cache para instruções repetidas.',
            'Meça a situação de hoje, some todos os custos, e não só a API, e acompanhe o custo por resultado bem-sucedido.',
            'Peça uma arquitetura que permita trocar de modelo sem reescrever o sistema.',
        ],
        'blog': [('Custos de IA: orçamento e retorno', 'custos-de-ia-orcamento-e-roi'), ('IA que escreve código: o que muda', 'ia-que-escreve-codigo-o-que-muda')],
    },
    {
        'frente': 'Tecnologia',
        'titulo': 'O cliente pergunta para a IA antes de achar você',
        'tese': 'Cada vez mais gente recebe uma resposta pronta da IA no topo da busca e clica menos nos links. Aparecer nessa resposta depende do básico bem feito: um site rápido, páginas indexadas e conteúdo original que responda às perguntas do cliente, com experiência própria. Não existe arquivo mágico: o próprio Google diz que não é preciso criar arquivos especiais para IA. Em 2027, sai na frente quem mede o tráfego que vem da IA e publica o que só a própria empresa sabe.',
        'grafico': {
            'titulo': 'Visitas com clique em um resultado tradicional da busca',
            'linhas': [('Sem resumo de IA na tela', 15), ('Com resumo de IA na tela', 8)],
            'leitura': 'Com o resumo de IA na tela, os cliques em links tradicionais caíram quase pela metade.',
            'fonte': 'Pew Research Center, 22/07/2025. Navegação de 900 adultos nos EUA em março de 2025.',
        },
        'dados': [
            ('1 bi', 'de usuários ativos por mês no AI Mode do Google.', 'Alphabet, 22/07/2026', None),
            ('53%', 'das empresas brasileiras tinham site em 2025.', 'Cetic.br, TIC Empresas 2025', None),
        ],
        'acoes': [
            'Confira no Google Search Console se as páginas importantes estão indexadas.',
            'Escreva páginas que respondam perguntas completas do cliente, com casos, números e experiência própria.',
            'Acompanhe todo mês os cliques vindos dos recursos de IA, que o Search Console mostra desde 1º de dezembro de 2026.',
            'Desconfie de quem vende "arquivo para IA" como atalho.',
        ],
        'blog': [('Como aparecer nas respostas de IA do Google', 'como-aparecer-nas-respostas-de-ia-do-google')],
    },
    {
        'frente': 'Brasil',
        'titulo': 'A reforma tributária entra no sistema',
        'tese': '2027 é o ano em que a CBS passa a ser cobrada e o PIS e a Cofins deixam de existir. Até 2032, os sistemas vão conviver com tributos antigos e novos. O split payment, que separa o imposto no momento do pagamento, avança nos testes e vai mudar o caixa: parte de cada venda não passará pela conta da empresa. Para quem tem ERP próprio ou sistemas que calculam preço, isso é um projeto, e não uma atualização.',
        'dados': [
            ('01/01/2027', 'A CBS passa a ser cobrada, e o PIS e a Cofins são extintos.', 'Emenda Constitucional 132/2023', 'Em norma'),
            ('15/10/2026', 'Começaram os testes de integração do split payment, sem efeito em operações reais.', 'Receita Federal', 'Anunciado'),
            ('98%', 'das operações entre empresas com split payment disponível até outubro de 2027.', 'Fin, 11/11/2026', 'Previsão'),
        ],
        'acoes': [
            'Mapeie o que o sistema emite, onde o imposto está escrito no código e quais integrações calculam valores.',
            'Guarde regras e alíquotas como dados com data de vigência, e não fixas no código.',
            'Prepare a conciliação para separar valor bruto, tributo retido e valor líquido, e refaça o fluxo de caixa.',
            'Combine com o contador quem acompanha as notas técnicas e em quanto tempo o sistema é ajustado.',
        ],
        'blog': [('Reforma tributária no ERP', 'reforma-tributaria-erp-split-payment'), ('Emissor Nacional da NFS-e no Simples', 'emissor-nacional-nfs-e-simples-nacional'), ('Teto do MEI em 2027', 'teto-do-mei-2027-sistema-de-gestao')],
    },
    {
        'frente': 'Brasil',
        'titulo': 'O Pix vira plataforma de cobrança',
        'tese': 'O Pix deixou de ser só transferência. Em 2027, ganha a cobrança híbrida com boleto, o crédito na hora do pagamento e o Pix Automático a partir da conta-salário. Somado ao Open Finance, permite cobrar mensalidade sem cartão, receber sem o cliente sair do aplicativo e conciliar sem planilha. A oportunidade é real, mas pede um sistema que acompanhe status, devoluções e bloqueios.',
        'dados': [
            ('Quase 80 bi', 'de transações Pix em 2025, 25,7% a mais que em 2024, somando mais de R$ 35 trilhões.', 'Banco Central, Relatório de Gestão do Pix', None),
            ('01/02/2027', 'Cobrança híbrida: Pix e boleto numa mesma cobrança.', 'Resolução BCB 587/2026', 'Em norma'),
            ('01/07/2027', 'Crédito na hora do pagamento por Pix e Pix Automático a partir da conta-salário.', 'Resoluções BCB 603/2026 e 566/2026', 'Em norma'),
        ],
        'acoes': [
            'Trate Pix e boleto como uma cobrança só na conciliação.',
            'Para receita recorrente, avalie o Pix Automático, com um sistema que envie as cobranças no prazo e acompanhe cada status.',
            'Preveja valores bloqueados pelo mecanismo especial de devolução (MED) e um processo para responder contestações.',
            'Antes de usar o Open Finance, defina o papel da empresa: instituição participante, parceira ou cliente de uma plataforma.',
        ],
        'blog': [('Pix 2027: cobrança e checkout', 'pix-2027-cobranca-e-checkout'), ('Pix Automático', 'pix-automatico-cobranca-recorrente-whatsapp'), ('Open Finance para empresas', 'open-finance-para-empresas')],
    },
    {
        'frente': 'Brasil',
        'titulo': 'O WhatsApp separa atendimento de marketing',
        'tese': 'O WhatsApp é o principal canal de muitas empresas brasileiras, e em 2027 a Meta muda a regra: mensagens de marketing deixam a Cloud API e passam para a Marketing Messages API. Atendimento, avisos e códigos de acesso continuam onde estão. A mudança é simples quando feita com calma e arriscada quando fica para a véspera, porque a mensagem simplesmente deixa de sair.',
        'dados': [
            ('79%', 'das empresas brasileiras usam WhatsApp ou Telegram. Em 2024, eram 74%.', 'Cetic.br, TIC Empresas 2025', None),
            ('13/10/2027', 'Fim do envio de mensagens de marketing pela Cloud API. Contas criadas a partir de 13/04/2027 já não enviam.', 'Meta for Developers', 'Anunciado'),
            ('30/06/2027', 'Prazo para contas elegíveis com faturamento no Brasil passarem a pagar em reais.', 'Meta for Developers, preços', 'Anunciado'),
        ],
        'acoes': [
            'Liste todos os envios e separe marketing, utilidade e atendimento.',
            'Pergunte ao fornecedor da plataforma quando ele migra, se o custo muda e se os modelos de mensagem continuam valendo.',
            'Faça a migração no primeiro semestre, junto com a troca do faturamento para reais.',
            'Não misture promoções com mensagens de atendimento.',
        ],
        'blog': [('WhatsApp API em 2027', 'whatsapp-api-2027-mensagens-de-marketing'), ('Pix Automático e WhatsApp', 'pix-automatico-cobranca-recorrente-whatsapp')],
    },
    {
        'frente': 'Brasil',
        'titulo': 'Regras para dados e IA: a LGPD já cobra, o marco da IA vem aí',
        'tese': 'Não é preciso esperar o marco legal da IA para ter obrigações. A LGPD já garante a revisão de decisões automatizadas, prevê multa de até 2% do faturamento e exige que incidentes de segurança sejam comunicados em três dias úteis. O PL 2338/2023 segue na Câmara e pode mudar. Para 2027, o caminho é saber onde a empresa usa IA e dados pessoais, ter uma política de uso e guardar registros.',
        'dados': [
            ('2%', 'do faturamento, limitada a R$ 50 milhões por infração: a multa simples máxima da LGPD.', 'Lei 13.709/2018, art. 52', 'Em norma'),
            ('3 dias úteis', 'para comunicar incidentes de segurança à ANPD e aos titulares.', 'ANPD', 'Em norma'),
            ('PL 2338', 'O marco legal da IA aguarda o parecer do relator na comissão especial da Câmara (consulta em 05/12/2026).', 'Câmara dos Deputados', 'Em tramitação'),
        ],
        'acoes': [
            'Faça um inventário de onde a empresa usa IA e dados pessoais, e classifique os riscos.',
            'Publique uma política de uso de IA de uma página: ferramentas aprovadas, dados proibidos e quem revisa.',
            'Garanta no sistema controle de acesso, registros, prazos de retenção, atendimento aos titulares e detecção de incidentes.',
            'Nos usos sensíveis, como crédito, contratação e saúde, mantenha revisão humana.',
        ],
        'blog': [('LGPD e multas da ANPD', 'lgpd-multas-anpd-o-que-o-sistema-precisa-ter'), ('Marco legal da IA', 'marco-legal-da-ia-pl-2338'), ('Gestão da mudança na adoção de IA', 'gestao-da-mudanca-adocao-de-ia')],
    },
]

CALENDARIO = [
    ('01/01/2027', 'CBS passa a ser cobrada; PIS e Cofins são extintos', 'Em norma', 'EC 132/2023'),
    ('2027 e 2028', 'IBS cobrado com alíquota de teste', 'Em norma', 'EC 132/2023'),
    ('01/01/2027', 'Teto do MEI de R$ 110 mil e até dois empregados (art. 18-C)', 'Em norma*', 'LC 238/2026'),
    ('01/01 e 01/03/2027', 'IBS e CBS na NFS-e, por etapas', 'Em norma', 'Ato Conjunto RFB/CGIBS 7/2026'),
    ('01/02/2027', 'Cobrança híbrida: Pix e boleto numa mesma cobrança', 'Em norma', 'Resolução BCB 587/2026'),
    ('01/03/2027', 'Autoatendimento do MED nos aplicativos dos bancos', 'Em norma', 'IN BCB 774/2026'),
    ('Mar/2027', 'Split payment: testes com TEF, TED e Pix estático', 'Previsão', 'Fin'),
    ('13/04/2027', 'Contas novas do WhatsApp sem marketing pela Cloud API', 'Anunciado', 'Meta'),
    ('30/06/2027', 'WhatsApp: faturamento em reais para contas do Brasil', 'Anunciado', 'Meta'),
    ('01/07/2027', 'Crédito na hora do pagamento por Pix', 'Em norma', 'Resolução BCB 603/2026'),
    ('01/07/2027', 'Pix Automático a partir da conta-salário', 'Em norma', 'Resolução BCB 566/2026'),
    ('Jun a set/2027', 'Split payment em boleto, Pix dinâmico e Pix Automático', 'Previsão', 'Fin'),
    ('Out/2027', 'Split payment disponível para 98% das operações entre empresas', 'Previsão', 'Fin'),
    ('13/10/2027', 'Fim do marketing pela Cloud API do WhatsApp', 'Anunciado', 'Meta'),
    ('2027', 'Regras para intermediários no Pix, sem data definida', 'Anunciado', 'Banco Central, Fórum Pix'),
    ('Sem data', 'Marco legal da IA (PL 2338/2023)', 'Em tramitação', 'Câmara dos Deputados'),
    ('2028', 'Split payment obrigatório entre empresas, sem data definitiva', 'Previsão', 'Fin, citando a Receita Federal'),
    ('01/01/2028', 'Teto do MEI de R$ 140 mil', 'Em norma*', 'LC 238/2026'),
]
CALENDARIO_NOTA = '* A LC 238/2026 condiciona as ampliações do MEI à previsão da renúncia de receita nas leis orçamentárias de 2027 a 2029. A redação do art. 18-C menciona atividades no âmbito rural; confirme o alcance com o seu contador.'

FONTES = [
    ('O ponto de partida', [
        ('Cetic.br: TIC Empresas 2025, resumo executivo (2026)', 'https://cetic.br/media/docs/publicacoes/2/pt-br/20260831091252/TIC_EMPRESAS_2025_PT_RE.pdf'),
        ('IBGE: PINTEC Semestral 2024, indicadores temáticos (2025)', 'https://agenciadenoticias.ibge.gov.br/media/com_mediaibge/arquivos/58ab6f34051f3fa2b73b75cc6e926067.pdf'),
        ('Agência Sebrae: pequenos negócios e IA (17/08/2026)', 'https://agenciasebrae.com.br/dados/pequenos-negocios-do-brasil-usam-mais-ia-que-os-norte-americanos-aponta-sebrae/'),
    ]),
    ('01. Agentes de IA no time de software', [
        ('Google Cloud: Announcing the 2025 DORA report (23/09/2025)', 'https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report'),
        ('He e outros, Carnegie Mellon: estudo sobre adoção de ferramenta de IA (MSR 2026)', 'https://arxiv.org/html/2511.04427v3'),
        ('ABES: Gartner identifica as principais tendências tecnológicas estratégicas para 2027 (06/11/2026)', 'https://abes.org.br/gartner-identifica-as-principais-tendencias-tecnologicas-estrategicas-para-2027/'),
        ('Gartner: Principais tendências tecnológicas estratégicas para 2027', 'https://www.gartner.com.br/pt-br/artigos/principais-tendencias-tecnologicas-2027'),
    ]),
    ('02. Segurança no software feito com IA', [
        ('Veracode: resultados de segurança de código gerado por IA (29/10/2026)', 'https://veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62'),
        ('USENIX Security 2025: We Have a Package for You!', 'https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen'),
        ('OWASP: Top 10 for LLM Applications 2025', 'https://genai.owasp.org/llm-top-10/'),
    ]),
    ('03. IA com orçamento', [
        ('Anthropic: tabela de preços (consultada em 05/12/2026)', 'https://platform.claude.com/docs/en/about-claude/pricing'),
        ('OpenAI: Batch API', 'https://developers.openai.com/api/docs/guides/batch'),
        ('IBM: CEO Study 2025 (06/05/2025)', 'https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles'),
    ]),
    ('04. Busca com respostas de IA', [
        ('Pew Research Center: cliques com resumos de IA na busca (22/07/2025)', 'https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/'),
        ('Alphabet: resultado do 2º trimestre de 2026 (22/07/2026)', 'https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/'),
        ('Google Search Central: guia de otimização para recursos de IA', 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('Google Search Central Blog: dados de IA no Search Console (01/12/2026)', 'https://developers.google.com/search/blog/2026/12/search-generative-ai-insights'),
    ]),
    ('05. Reforma tributária', [
        ('Planalto: Emenda Constitucional nº 132/2023', 'https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm'),
        ('Receita Federal: comunicado sobre os testes do split payment (30/09/2026)', 'https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/comunicado-5'),
        ('Fin: previsão do split payment entre empresas (11/11/2026)', 'https://fin.org.br/fin-preve-split-payment-em-98-das-operacoes-entre-empresas-ate-outubro-de-2027/'),
        ('Portal da NFS-e: Ato Conjunto RFB/CGIBS nº 7/2026 (13/11/2026)', 'https://www.gov.br/nfse/pt-br/noticias/cgnfs-e-informa-ato-conjunto-rfb-cgibs-no-7-2026-atualiza-o-cronograma-de-obrigatoriedade-de-emissao-da-nfs-e-para-ibs-e-cbs'),
        ('Planalto: Lei Complementar nº 238/2026', 'https://www.planalto.gov.br/ccivil_03/LEIS/LCP/lcp238.htm'),
    ]),
    ('06. Pix', [
        ('Banco Central: Relatório de Gestão do Pix', 'https://www.bcb.gov.br/content/estabilidadefinanceira/pix/relatorio_de_gestao_pix/relatorio_gestao_pix_2026.pdf'),
        ('Banco Central: apresentação do Fórum Pix (26/11/2026)', 'https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Forum_Pix_Plenaria/20261126-Forum_Pix.pdf'),
        ('Banco Central: Resolução BCB nº 587', 'https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=587'),
        ('Banco Central: Resolução BCB nº 603', 'https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=603'),
        ('Banco Central: Resolução BCB nº 566', 'https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=566'),
        ('Ministério da Fazenda: novas regras do Open Finance para pessoas jurídicas (16/11/2026)', 'https://www.gov.br/fazenda/pt-br/composicao/orgaos/orgaos-colegiados/crsfn/acesso-a-informacao/noticias/2026/novas-regras-reforcam-seguranca-e-ampliam-uso-do-open-finance-por-clientes-pessoas-juridicas'),
    ]),
    ('07. WhatsApp', [
        ('Meta for Developers: fim das mensagens de marketing na Cloud API (21/10/2026)', 'https://developers.facebook.com/blog/post/2026/10/21/sunsetting-marketing-messages-on-the-cloud-api/'),
        ('Meta for Developers: Marketing Messages API, visão geral', 'https://developers.facebook.com/documentation/business-messaging/whatsapp/marketing-messages/overview'),
        ('Meta for Developers: preços da plataforma do WhatsApp Business', 'https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing'),
    ]),
    ('08. Dados e IA', [
        ('Planalto: Lei nº 13.709/2018 (LGPD)', 'https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm'),
        ('ANPD: comunicação de incidentes de segurança', 'https://www.gov.br/anpd/pt-br/assuntos/comunicacao-de-incidentes-de-seguranca-cis'),
        ('Câmara dos Deputados: tramitação do PL 2338/2023', 'https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262'),
    ]),
]
