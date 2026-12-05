/**
 * Setores atendidos pela Kafé Apps. Cada item gera uma página em /setores/[slug]
 * e um card em /setores.
 *
 * Nos títulos, o trecho entre <em></em> aparece no segundo tom (cinza).
 * `context` reúne mudanças de lei e de mercado com data e fonte: revise quando
 * as datas passarem ou as regras mudarem (campo `updated`).
 * `posts` lista slugs do blog; só os artigos já publicados aparecem na página.
 */

export type SectorIcon = 'gear' | 'browser' | 'clock' | 'blocks' | 'plus' | 'pen';

type ServiceSlug =
	| 'desenvolvimento-de-aplicativos'
	| 'plataformas-web-e-saas'
	| 'inteligencia-artificial'
	| 'mvp-para-startups'
	| 'sistemas-internos-e-automacao'
	| 'ux-ui-design';

export type Sector = {
	slug: string;
	title: string;
	/** Complemento de "para ..." nos títulos (ex.: "a indústria"). */
	audience: string;
	short: string;
	icon: SectorIcon;
	seo: { title: string; description: string };
	hero: { title: string; lead: string };
	intro: { title: string; paragraphs: string[] };
	forWho: string[];
	challenges: { title: string; description: string }[];
	solutions: { title: string; description: string; service: ServiceSlug }[];
	context: {
		updated: string;
		items: { when: string; title: string; description: string; source: { label: string; href: string } }[];
	};
	posts: string[];
	faq: { q: string; a: string }[];
};

const fontes = {
	lc214: { label: 'Planalto: Lei Complementar nº 214/2025', href: 'https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm' },
	splitPayment: {
		label: 'Receita Federal: comunicado sobre os testes do split payment',
		href: 'https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/comunicado-5',
	},
	pintec: {
		label: 'IBGE: PINTEC Semestral 2024',
		href: 'https://agenciadenoticias.ibge.gov.br/media/com_mediaibge/arquivos/58ab6f34051f3fa2b73b75cc6e926067.pdf',
	},
	whatsapp: {
		label: 'Meta for Developers: fim das mensagens de marketing na Cloud API',
		href: 'https://developers.facebook.com/blog/post/2026/10/21/sunsetting-marketing-messages-on-the-cloud-api/',
	},
	pix2027: { label: 'Banco Central: Fórum Pix projeta avanços para 2027', href: 'https://www.bcb.gov.br/detalhenoticia/21337/noticia' },
	pixAutomatico: {
		label: 'Banco Central: guia de implementação do Pix Automático',
		href: 'https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/guia_pix_automatico.pdf',
	},
	nfse: {
		label: 'Fenacon: NFS-e Nacional obrigatória para ME e EPP',
		href: 'https://fenacon.org.br/noticias/simples-nacional-nfs-e-nacional-sera-obrigatoria-para-me-e-epp-a-partir-de-1o-de-novembro-de-2026/',
	},
	lc238: { label: 'Planalto: Lei Complementar nº 238/2026', href: 'https://www.planalto.gov.br/ccivil_03/LEIS/LCP/lcp238.htm' },
	openFinance: {
		label: 'Ministério da Fazenda: novas regras do Open Finance para pessoas jurídicas',
		href: 'https://www.gov.br/fazenda/pt-br/composicao/orgaos/orgaos-colegiados/crsfn/acesso-a-informacao/noticias/2026/novas-regras-reforcam-seguranca-e-ampliam-uso-do-open-finance-por-clientes-pessoas-juridicas',
	},
	lgpd: { label: 'Planalto: Lei nº 13.709/2018 (LGPD)', href: 'https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm' },
	anpd: {
		label: 'ANPD: comunicação de incidentes de segurança',
		href: 'https://www.gov.br/anpd/pt-br/assuntos/comunicacao-de-incidentes-de-seguranca-cis',
	},
	pl2338: {
		label: 'Câmara dos Deputados: tramitação do PL 2338/2023',
		href: 'https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262',
	},
};

export const sectors: Sector[] = [
	{
		slug: 'industria',
		title: 'Indústria',
		audience: 'a indústria',
		short:
			'Apontamento de produção, qualidade, manutenção, portal de pedidos e IA, construídos em volta do ERP que a fábrica já usa.',
		icon: 'gear',
		seo: {
			title: 'Software sob medida para indústria',
			description:
				'Sistemas, apps e IA para indústrias: apontamento de produção, qualidade, manutenção e painéis integrados ao ERP, com preparo para a reforma tributária.',
		},
		hero: {
			title: 'Software que conversa <em>com o chão de fábrica.</em>',
			lead: 'Criamos sistemas, aplicativos e soluções de IA para indústrias que já têm um ERP, mas ainda dependem de planilhas, papel e retrabalho entre a produção, a qualidade e o escritório.',
		},
		intro: {
			title: 'O ERP não cobre <em>tudo o que a fábrica faz.</em>',
			paragraphs: [
				'Na maioria das indústrias, o ERP cuida bem de compras, estoque, faturamento e financeiro. O que fica de fora costuma morar em planilhas e papel: o apontamento de produção, as paradas de máquina, as inspeções de qualidade, a manutenção e as regras de preço e prazo que só os vendedores mais antigos conhecem.',
				'Não começamos propondo trocar o ERP. Construímos o que falta em volta dele: aplicativos para quem está na linha, painéis para quem decide e integrações que levam os dados para o lugar certo, sem digitação em dobro. O Discovery começa pelo processo, pelos turnos e pelos sistemas que você já usa.',
			],
		},
		forWho: [
			'Indústrias que já usam um ERP, mas controlam produção, qualidade ou manutenção em planilhas e papel.',
			'Fábricas que precisam de apontamento pelo celular ou tablet, inclusive em áreas com sinal fraco.',
			'Empresas com representantes que precisam de catálogo, tabela de preço e pedido no aplicativo.',
			'Gestores que querem indicadores de produção e qualidade atualizados sem montar relatórios à mão.',
		],
		challenges: [
			{
				title: 'Dados que não saem da fábrica',
				description:
					'O apontamento é feito em papel e digitado depois, com atraso e erro. Quando o relatório fica pronto, o turno já acabou.',
			},
			{
				title: 'Sistemas que não se falam',
				description:
					'ERP, planilha de qualidade, controle de manutenção e portal do cliente vivem separados, e alguém copia dados de um para o outro todos os dias.',
			},
			{
				title: 'Conhecimento na cabeça das pessoas',
				description:
					'Regras de setup, tolerâncias, preços especiais e exceções só existem na memória de quem está há anos na empresa.',
			},
			{
				title: 'Mudança fiscal no meio do caminho',
				description:
					'A reforma tributária exige que o ERP e os sistemas em volta dele tratem IBS e CBS, e a indústria costuma ter muitos itens e regras para classificar.',
			},
		],
		solutions: [
			{
				title: 'Apontamento de produção e paradas',
				description:
					'Aplicativo para o operador registrar produção, refugo e paradas por máquina e por turno, com funcionamento offline quando necessário.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Qualidade e inspeção',
				description:
					'Checklists de inspeção com fotos, não conformidades e planos de ação, ligados ao lote e à ordem de produção.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Manutenção',
				description:
					'Ordens de serviço, preventivas por calendário ou por uso e histórico por equipamento, no celular do técnico.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Portal de pedidos e força de vendas',
				description:
					'Catálogo, tabela de preço, pedido e acompanhamento para representantes e clientes, integrados ao ERP.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Painéis de indicadores',
				description:
					'Produção, eficiência, refugo e prazos num painel único, com dados que chegam sozinhos dos sistemas.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'IA aplicada à operação',
				description:
					'Assistentes que consultam manuais e procedimentos, leem documentos de clientes e fornecedores e ajudam a preparar orçamentos, com revisão humana.',
				service: 'inteligencia-artificial',
			},
		],
		context: {
			updated: 'dezembro de 2026',
			items: [
				{
					when: '2027',
					title: 'A CBS passa a ser cobrada',
					description:
						'Com a reforma tributária, a CBS passa a ser cobrada em 2027, e os tributos antigos convivem com os novos até 2032. O ERP e os sistemas ligados a ele precisam tratar os dois regimes.',
					source: fontes.lc214,
				},
				{
					when: 'Em testes',
					title: 'Split payment',
					description:
						'O split payment, que separa o imposto no momento do pagamento, está em testes e ainda não tem data oficial de obrigatoriedade.',
					source: fontes.splitPayment,
				},
				{
					when: '2024',
					title: 'IA já chegou à indústria',
					description:
						'Segundo a PINTEC Semestral do IBGE, 41,9% das indústrias com 100 ou mais pessoas ocupadas usavam IA em 2024. Em 2022, eram 16,9%.',
					source: fontes.pintec,
				},
			],
		},
		posts: [
			'reforma-tributaria-erp-split-payment',
			'quanto-custa-um-erp-sob-medida',
			'integracao-de-sistemas-api-erp-crm',
			'sistema-legado-modernizar-ou-refazer',
			'dashboard-de-indicadores-o-que-medir',
			'gestao-da-mudanca-adocao-de-ia',
		],
		faq: [
			{
				q: 'Preciso trocar o meu ERP para ter esses sistemas?',
				a: 'Não. Na maioria dos projetos, o ERP continua sendo o sistema central de compras, estoque, faturamento e financeiro. Construímos o que falta em volta dele e integramos pelos meios que o ERP oferece, como APIs, arquivos ou um banco de dados intermediário.',
			},
			{
				q: 'O aplicativo funciona onde o sinal é fraco?',
				a: 'Pode funcionar. Quando o ambiente exige, o aplicativo guarda os registros no aparelho e envia quando a conexão volta. Essa necessidade é levantada no Discovery, porque muda a arquitetura do projeto.',
			},
			{
				q: 'Vocês integram com as máquinas da fábrica?',
				a: 'Depende do equipamento e dos dados que ele disponibiliza, e avaliamos caso a caso no Discovery. Quando a integração direta não compensa, um apontamento bem desenhado, com poucos toques do operador, costuma resolver a maior parte do problema.',
			},
			{
				q: 'O que a reforma tributária muda nos sistemas da indústria?',
				a: 'O ERP precisa destacar IBS e CBS nas notas, classificar os itens pelas novas tabelas, controlar créditos e conviver com os tributos antigos até 2032. Sistemas que geram pedidos, orçamentos ou preços também precisam considerar as novas regras. O seu contador e o fornecedor do ERP devem participar dessa avaliação.',
			},
			{
				q: 'Por onde começar?',
				a: 'Pelo processo que mais custa hoje, em tempo, erro ou dinheiro. Colocamos uma primeira versão em uso o quanto antes e evoluímos em sprints curtos. O Discovery termina com escopo, prazo e investimento definidos.',
			},
			{
				q: 'Como garantir que a equipe da fábrica vai usar?',
				a: 'Envolvendo quem vai usar desde o início. No Discovery, acompanhamos o processo, presencialmente ou por vídeo, testamos protótipos com operadores e líderes e desenhamos telas com poucos campos e botões grandes. A implantação inclui treinamento e um período de acompanhamento.',
			},
		],
	},
	{
		slug: 'comercio-e-varejo',
		title: 'Comércio e varejo',
		audience: 'o comércio e o varejo',
		short:
			'Loja física, site, WhatsApp e marketplaces com estoque, pedidos e pagamentos integrados ao ERP, e recursos que a plataforma pronta não tem.',
		icon: 'browser',
		seo: {
			title: 'Software sob medida para comércio e varejo',
			description:
				'Apps, e-commerce, integrações e IA para lojas físicas e online: estoque e pedidos integrados ao ERP, Pix, WhatsApp, fidelidade e preparo para os picos de venda.',
		},
		hero: {
			title: 'Venda em todo canal, <em>com um estoque só.</em>',
			lead: 'Criamos aplicativos, lojas online, integrações e soluções de IA para comércios que vendem no balcão, no site, no WhatsApp e nos marketplaces, e precisam que tudo bata no fim do dia.',
		},
		intro: {
			title: 'O cliente não pensa <em>em canais.</em>',
			paragraphs: [
				'Quem compra pesquisa no Instagram, pergunta no WhatsApp, compra no site e retira na loja. Para o cliente, é uma loja só. Por trás, muitas vezes são quatro sistemas que não se falam, com estoque diferente em cada um e alguém conferindo pedidos à mão.',
				'O nosso trabalho é ligar essas pontas: integrar a loja online, os marketplaces e o PDV ao ERP, automatizar o atendimento e a cobrança e criar os recursos que a plataforma pronta não oferece, como um clube de fidelidade próprio ou um aplicativo para os clientes mais frequentes.',
			],
		},
		forWho: [
			'Lojas que vendem em mais de um canal e sofrem com estoque e pedidos desencontrados.',
			'Redes e franquias que precisam de indicadores por unidade e das mesmas regras comerciais em todas as lojas.',
			'Comércios que vendem muito pelo WhatsApp e querem organizar pedidos, cobranças e pós-venda.',
			'Marcas que querem um aplicativo ou clube de fidelidade próprio, sem depender só dos marketplaces.',
		],
		challenges: [
			{
				title: 'Estoque que não bate',
				description:
					'O site vende um produto que já saiu no balcão, ou o contrário. Sem integração em tempo real, o problema aparece justamente nos dias de maior movimento.',
			},
			{
				title: 'Atendimento que não escala',
				description:
					'O WhatsApp vira o principal canal de venda, mas tudo depende de uma pessoa respondendo, copiando pedidos e conferindo pagamentos.',
			},
			{
				title: 'Picos que derrubam a operação',
				description:
					'Na Black Friday de 2026, as vendas se espalharam por novembro, mas os momentos de maior volume continuaram intensos. Quem se preparou só para a sexta-feira ficou exposto.',
			},
			{
				title: 'Cliente que compra uma vez e some',
				description:
					'Sem dados de compra unificados, fica difícil saber quem são os melhores clientes e dar a eles um motivo para voltar.',
			},
		],
		solutions: [
			{
				title: 'Integração de canais e ERP',
				description:
					'Loja online, marketplaces, PDV e ERP sincronizados: estoque, preço, pedidos e notas num fluxo único.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Loja online sob medida',
				description:
					'E-commerce próprio ou recursos sob medida em volta da plataforma, quando ela já não acompanha as regras do negócio.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Vendas e atendimento pelo WhatsApp',
				description:
					'Pedidos, status, cobranças e pós-venda pela API oficial, com agentes de IA para as perguntas frequentes e passagem para uma pessoa quando necessário.',
				service: 'inteligencia-artificial',
			},
			{
				title: 'Pagamentos com Pix',
				description:
					'Checkout com Pix, conciliação automática e cobrança recorrente com Pix Automático para assinaturas e clubes.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Aplicativo e fidelidade',
				description:
					'Aplicativo da loja, clube de pontos ou cashback e campanhas segmentadas pelo histórico de compras.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Painéis por loja e por canal',
				description: 'Vendas, margem, ruptura e giro de estoque por unidade, canal e período, num painel único.',
				service: 'sistemas-internos-e-automacao',
			},
		],
		context: {
			updated: 'dezembro de 2026',
			items: [
				{
					when: '13/10/2027',
					title: 'Marketing no WhatsApp muda de API',
					description:
						'A Cloud API do WhatsApp deixa de enviar mensagens de marketing, que passam a sair só pela Marketing Messages API. Contas criadas a partir de 13 de abril de 2027 já não enviam marketing pela Cloud API.',
					source: fontes.whatsapp,
				},
				{
					when: '01/02/2027',
					title: 'Cobrança híbrida no Pix',
					description:
						'A cobrança que junta Pix e boleto numa mesma cobrança começa em 1º de fevereiro de 2027. Em 1º de julho, chega o crédito na hora do pagamento por Pix.',
					source: fontes.pix2027,
				},
				{
					when: '2027',
					title: 'CBS nas notas',
					description:
						'A CBS passa a ser cobrada em 2027. O sistema de vendas e o ERP precisam tratar os novos tributos nas notas, convivendo com os antigos até 2032.',
					source: fontes.lc214,
				},
			],
		},
		posts: [
			'black-friday-2026-licoes-para-o-seu-e-commerce',
			'whatsapp-api-2027-mensagens-de-marketing',
			'pix-2027-cobranca-e-checkout',
			'pix-automatico-cobranca-recorrente-whatsapp',
			'integracao-de-sistemas-api-erp-crm',
			'como-aparecer-nas-respostas-de-ia-do-google',
		],
		faq: [
			{
				q: 'Plataforma pronta de e-commerce ou loja sob medida?',
				a: 'Para começar a vender online, a plataforma pronta costuma ser o caminho mais rápido e barato. O sob medida passa a valer quando as regras do negócio não cabem nela, quando as integrações viram remendo ou quando mensalidades e taxas crescem demais. Muitas vezes, a solução é manter a plataforma e construir só o que falta.',
			},
			{
				q: 'Vocês integram com os marketplaces?',
				a: 'Sim, pelas APIs que cada marketplace oferece aos vendedores, ou por meio de um integrador quando isso faz mais sentido. O objetivo é manter estoque, preço e pedidos sincronizados com o ERP.',
			},
			{
				q: 'Posso vender pelo WhatsApp com um agente de IA?',
				a: 'Pode, pela API oficial do WhatsApp Business e dentro das regras da Meta para cada tipo de mensagem. O agente responde as perguntas frequentes, consulta pedidos e estoque e passa a conversa para uma pessoa quando o assunto exige. Mensagens de marketing seguem regras próprias e mudam de API em 13 de outubro de 2027.',
			},
			{
				q: 'Como preparar a loja para a próxima Black Friday?',
				a: 'Começando cedo e olhando além dos servidores: estoque sincronizado, alternativa de pagamento, integração com o ERP que aguente o volume, testes de carga e um plano para o atendimento. A Black Friday de 2026 mostrou que o pico virou uma temporada.',
			},
			{
				q: 'O Pix Automático serve para o varejo?',
				a: 'Serve para cobranças recorrentes, como assinaturas, clubes de produtos e mensalidades. O cliente autoriza uma vez no aplicativo do banco, e a empresa envia cada cobrança com 2 a 10 dias de antecedência.',
			},
			{
				q: 'Um aplicativo próprio vale a pena para uma loja?',
				a: 'Vale quando há clientes que compram com frequência e um motivo para abrir o app: fidelidade, pedidos recorrentes, ofertas exclusivas ou retirada na loja. Para compras esporádicas, um site rápido e bem integrado costuma trazer mais resultado.',
			},
		],
	},
	{
		slug: 'empresas-de-servicos',
		title: 'Empresas de serviços',
		audience: 'empresas de serviços',
		short:
			'Agenda, ordens de serviço, contratos, cobrança recorrente e NFS-e num fluxo só, para escritórios, oficinas, academias e prestadores.',
		icon: 'clock',
		seo: {
			title: 'Software sob medida para empresas de serviços',
			description:
				'Agenda, ordens de serviço, contratos, cobrança recorrente e NFS-e integrados: sistemas e apps sob medida para escritórios, oficinas, academias e prestadores.',
		},
		hero: {
			title: 'Menos tempo na agenda, <em>mais tempo no cliente.</em>',
			lead: 'Criamos sistemas e aplicativos para empresas que vendem tempo e conhecimento: agenda, ordens de serviço, contratos, cobrança e nota fiscal num fluxo só, sem planilha no meio.',
		},
		intro: {
			title: 'Em serviços, <em>o tempo é o estoque.</em>',
			paragraphs: [
				'Uma hora vaga na agenda não volta. Um contrato que renova sem reajuste, uma cobrança esquecida ou uma nota emitida errada saem direto da margem. Em empresas de serviços, quase todo problema de gestão vira tempo perdido ou dinheiro que não entrou.',
				'Construímos sistemas que organizam a jornada inteira: o cliente agenda ou abre o chamado, a equipe executa e registra pelo celular, a cobrança sai no prazo e a NFS-e é emitida pelo canal nacional. Quando um sistema pronto já resolve, dizemos isso. Quando ele obriga a sua operação a se adaptar, desenhamos o que faz sentido para o seu negócio.',
			],
		},
		forWho: [
			'Escritórios de contabilidade, advocacia, engenharia e consultoria que controlam prazos e contratos em planilhas.',
			'Oficinas, assistências técnicas e empresas de manutenção com ordens de serviço e equipes em campo.',
			'Academias, escolas de idiomas, estúdios e outros negócios com agenda e mensalidade.',
			'Prestadores do Simples Nacional que emitem muitas notas e querem a NFS-e integrada ao sistema.',
		],
		challenges: [
			{
				title: 'Agenda que depende do telefone',
				description:
					'Clientes ligam ou mandam mensagem para marcar, remarcar e confirmar, e alguém da equipe passa o dia nisso. As faltas ficam sem controle.',
			},
			{
				title: 'Cobrança que escapa',
				description:
					'Mensalidades, contratos e reajustes controlados à mão geram atrasos, esquecimentos e conversas desconfortáveis com o cliente.',
			},
			{
				title: 'Nota fiscal fora do fluxo',
				description:
					'Desde 1º de novembro de 2026, ME e EPP do Simples emitem a NFS-e pelo Emissor Nacional. Quem emite pelo próprio sistema precisa da integração certa.',
			},
			{
				title: 'Trabalho de campo sem registro',
				description:
					'O técnico resolve, mas o registro do que foi feito, das peças usadas e da assinatura do cliente chega dias depois, quando chega.',
			},
		],
		solutions: [
			{
				title: 'Agendamento online',
				description:
					'O cliente vê os horários livres e reserva sozinho, com regras de duração, intervalos, profissionais e salas, confirmação e lembretes.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Ordens de serviço e equipe de campo',
				description:
					'Abertura, execução e fechamento de ordens pelo aplicativo, com fotos, checklist, peças e assinatura do cliente.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Contratos e cobrança recorrente',
				description:
					'Contratos com vigência e reajuste, cobrança por Pix Automático, boleto ou cartão e avisos antes do vencimento.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'NFS-e integrada',
				description:
					'Emissão pela API do Emissor Nacional a partir do próprio sistema, com serviço, cliente e valores certos em cada nota.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Portal do cliente',
				description:
					'Um lugar para o cliente acompanhar chamados, documentos, entregas e pagamentos sem precisar mandar mensagem.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Atendimento com IA',
				description:
					'Agentes que respondem as dúvidas frequentes, marcam horários e abrem chamados, e passam para uma pessoa quando o assunto pede.',
				service: 'inteligencia-artificial',
			},
		],
		context: {
			updated: 'dezembro de 2026',
			items: [
				{
					when: '01/11/2026',
					title: 'NFS-e pelo Emissor Nacional',
					description:
						'Microempresas e empresas de pequeno porte do Simples Nacional passaram a emitir a NFS-e pelo Emissor Nacional: pelo portal, pelo aplicativo ou por sistema integrado à API nacional.',
					source: fontes.nfse,
				},
				{
					when: '2027',
					title: 'Teto do MEI sobe para R$ 110 mil',
					description:
						'A Lei Complementar 238/2026 eleva o teto de faturamento do MEI de R$ 81 mil para R$ 110 mil em 2027 e amplia de um para dois o limite de empregados. As ampliações dependem de previsão no orçamento federal.',
					source: fontes.lc238,
				},
				{
					when: '13/10/2027',
					title: 'Marketing no WhatsApp muda de API',
					description:
						'Mensagens de marketing deixam a Cloud API e passam para a Marketing Messages API. Mensagens de atendimento e de utilidade continuam na Cloud API.',
					source: fontes.whatsapp,
				},
			],
		},
		posts: [
			'sistema-de-agendamento-online',
			'emissor-nacional-nfs-e-simples-nacional',
			'teto-do-mei-2027-sistema-de-gestao',
			'pix-automatico-cobranca-recorrente-whatsapp',
			'sistema-de-gestao-para-pequena-empresa',
			'sistema-sob-medida-ou-software-pronto',
		],
		faq: [
			{
				q: 'Sistema de agendamento pronto ou sob medida?',
				a: 'Se as suas regras cabem num sistema pronto, ele costuma ser o caminho mais barato para começar. O sob medida compensa quando as regras são específicas, quando há integração com outros sistemas ou quando a mensalidade cresce muito com o número de profissionais e unidades. Compare o custo total em 12 meses, incluindo o que continua sendo feito à mão.',
			},
			{
				q: 'O sistema pode emitir a NFS-e sozinho?',
				a: 'Pode, integrado à API do Emissor Nacional. Para ME e EPP do Simples, a emissão pelo canal nacional é obrigatória desde 1º de novembro de 2026. A configuração fiscal de cada serviço deve ser validada com o seu contador.',
			},
			{
				q: 'Como reduzir as faltas nos agendamentos?',
				a: 'Com confirmação e lembretes automáticos, regras claras de remarcação e, quando faz sentido para o negócio, um sinal pago na reserva. O sistema também mostra quem falta com frequência, para a equipe agir.',
			},
			{
				q: 'Dá para cobrar mensalidades automaticamente?',
				a: 'Dá. Com o Pix Automático, o cliente autoriza uma vez no aplicativo do banco e as cobranças seguintes são debitadas na data, sem boleto a cada mês. Também é possível usar cartão recorrente ou boleto, conforme o perfil dos clientes.',
			},
			{
				q: 'O técnico consegue usar o aplicativo sem internet?',
				a: 'Quando o trabalho exige, o aplicativo guarda os registros no aparelho e envia quando a conexão volta. Isso é definido no Discovery, junto com o que precisa ser registrado em cada atendimento.',
			},
			{
				q: 'Sou MEI. Preciso de um sistema sob medida?',
				a: 'Na maioria dos casos, ainda não: um bom sistema pronto e uma rotina de controle de faturamento resolvem. O sob medida passa a fazer sentido quando a operação cresce e tem regras próprias. Com o teto do MEI previsto para subir a R$ 110 mil em 2027, vale acompanhar o faturamento mês a mês.',
			},
		],
	},
	{
		slug: 'distribuicao-e-logistica',
		title: 'Distribuição e logística',
		audience: 'a distribuição e a logística',
		short:
			'Força de vendas, portal B2B, app do motorista com comprovante digital e conciliação de recebimentos, conectados ao ERP.',
		icon: 'blocks',
		seo: {
			title: 'Software para distribuidoras e logística',
			description:
				'Força de vendas, portal B2B, entregas com comprovante digital e conciliação integrados ao ERP: sistemas e apps sob medida para distribuidoras e transportadoras.',
		},
		hero: {
			title: 'Do pedido à entrega, <em>sem perder o rastro.</em>',
			lead: 'Criamos aplicativos e sistemas para distribuidoras, atacados e operações de entrega: pedido do representante, separação, rota, comprovante e cobrança conectados ao seu ERP.',
		},
		intro: {
			title: 'Margem apertada <em>não aceita retrabalho.</em>',
			paragraphs: [
				'Na distribuição, o lucro está nos detalhes: o pedido digitado certo na primeira vez, a carga montada sem sobra nem falta, a rota que não cruza a cidade duas vezes, o canhoto que volta assinado e a cobrança que sai no dia. Cada etapa feita à mão é um ponto onde a margem escapa.',
				'Construímos as peças que conectam essa cadeia: o aplicativo do representante, o portal de pedidos para o cliente, o aplicativo do motorista com comprovante de entrega e a conciliação dos recebimentos. Tudo integrado ao ERP que você já usa.',
			],
		},
		forWho: [
			'Distribuidoras e atacados com representantes ou vendedores externos.',
			'Empresas com frota própria ou terceirizada que precisam de rota, comprovante de entrega e acompanhamento.',
			'Operações B2B que recebem pedidos por telefone, e-mail e WhatsApp e querem um portal para o cliente.',
			'Financeiros que conciliam Pix, boletos e transferências à mão, cliente por cliente.',
		],
		challenges: [
			{
				title: 'Pedido que chega de todo jeito',
				description:
					'Telefone, e-mail, WhatsApp e foto de papel. Cada pedido é redigitado no ERP, e erros de item e preço só aparecem na entrega.',
			},
			{
				title: 'Entrega sem comprovante',
				description:
					'O canhoto volta dias depois, amassado, ou não volta. Quando o cliente contesta, falta prova do que foi entregue.',
			},
			{
				title: 'Rotas montadas de memória',
				description:
					'A sequência de entregas depende da experiência de quem monta a carga, sem considerar janelas de recebimento e restrições de cada cliente.',
			},
			{
				title: 'Conciliação manual',
				description:
					'Pagamentos chegam de muitos clientes, por vários meios, e precisam ser ligados aos títulos certos, um a um.',
			},
		],
		solutions: [
			{
				title: 'Força de vendas',
				description:
					'Aplicativo do representante com catálogo, tabela de preço, limite de crédito, histórico do cliente e pedido que entra direto no ERP.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Portal de pedidos B2B',
				description: 'O cliente consulta preços, faz pedidos, acompanha entregas e baixa notas e boletos sozinho.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'App do motorista e comprovante digital',
				description:
					'Roteiro do dia, foto, assinatura e localização na entrega, ocorrências registradas na hora e status para o cliente.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Roteirização e acompanhamento',
				description:
					'Rotas que consideram janelas de recebimento, capacidade e prioridade, com acompanhamento das entregas ao longo do dia.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Conciliação e cobrança',
				description:
					'Recebimentos ligados aos títulos automaticamente, com dados bancários obtidos com consentimento, e a equipe cuidando só das exceções.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'IA para pedidos não estruturados',
				description:
					'Agentes que leem pedidos enviados por e-mail ou WhatsApp, montam o rascunho no sistema e deixam a conferência final para a equipe.',
				service: 'inteligencia-artificial',
			},
		],
		context: {
			updated: 'dezembro de 2026',
			items: [
				{
					when: 'Out/2026',
					title: 'Open Finance para empresas',
					description:
						'Desde a Resolução Conjunta 21, de outubro de 2026, empresas que usam o Open Finance como parceiras de uma instituição autorizada seguem regras mais rígidas. A conciliação com dados bancários continua possível, com consentimento e prazo definidos.',
					source: fontes.openFinance,
				},
				{
					when: 'Em testes',
					title: 'Split payment',
					description:
						'Com o split payment, o imposto é separado no momento do pagamento, e a conciliação vai precisar considerar isso. O mecanismo está em testes e ainda não tem data oficial de obrigatoriedade.',
					source: fontes.splitPayment,
				},
				{
					when: '01/02/2027',
					title: 'Cobrança híbrida no Pix',
					description:
						'A cobrança que junta Pix e boleto numa mesma cobrança começa em 1º de fevereiro de 2027, segundo o Banco Central.',
					source: fontes.pix2027,
				},
			],
		},
		posts: [
			'open-finance-para-empresas',
			'integracao-de-sistemas-api-erp-crm',
			'reforma-tributaria-erp-split-payment',
			'pix-2027-cobranca-e-checkout',
			'quanto-custa-um-erp-sob-medida',
			'sistema-web-ou-aplicativo',
		],
		faq: [
			{
				q: 'O aplicativo do representante funciona offline?',
				a: 'Pode funcionar. Catálogo, preços e clientes ficam no aparelho, e os pedidos são enviados quando a conexão volta. Regras como limite de crédito e estoque disponível são conferidas na sincronização.',
			},
			{
				q: 'Vocês substituem o meu ERP?',
				a: 'Não é o ponto de partida. O ERP continua cuidando de estoque, faturamento e financeiro, e os aplicativos e portais conversam com ele. Só discutimos substituir quando o ERP impede a operação, e isso vira um projeto à parte.',
			},
			{
				q: 'Como funciona o comprovante de entrega digital?',
				a: 'Na entrega, o motorista registra no aplicativo a foto, a assinatura de quem recebeu, a data, a hora e a localização. O registro fica ligado à nota e ao pedido, e o cliente pode ser avisado na hora.',
			},
			{
				q: 'Dá para conciliar os recebimentos automaticamente?',
				a: 'Dá. Com os dados do extrato, obtidos pelo banco ou por uma instituição que participa do Open Finance, com o consentimento da empresa, o sistema liga cada recebimento ao título certo e deixa para a equipe só as exceções.',
			},
			{
				q: 'O portal B2B substitui os representantes?',
				a: 'Não precisa. Em muitas distribuidoras, o portal fica com os pedidos de reposição, mais simples, e o representante ganha tempo para visitar, negociar e abrir clientes. As comissões podem considerar os pedidos do portal, conforme a sua política.',
			},
			{
				q: 'Vocês fazem roteirização?',
				a: 'Fazemos a parte do sistema que organiza as entregas: sequência, janelas de recebimento, capacidade dos veículos e acompanhamento. Quando o volume justifica, integramos serviços especializados de rotas e mapas em vez de reinventá-los.',
			},
		],
	},
	{
		slug: 'saude',
		title: 'Saúde',
		audience: 'a saúde',
		short:
			'Agendamento, aplicativo do paciente, integrações, cobrança e IA de apoio, com o cuidado que dados de saúde exigem.',
		icon: 'plus',
		seo: {
			title: 'Software sob medida para clínicas e saúde',
			description:
				'Agenda, app do paciente, integrações, cobrança e IA de apoio, com proteção de dados sensíveis: software sob medida para clínicas, consultórios e laboratórios.',
		},
		hero: {
			title: 'Tecnologia para cuidar, <em>com dados bem cuidados.</em>',
			lead: 'Criamos sistemas, aplicativos e soluções de IA para clínicas, consultórios, laboratórios e healthtechs, com a proteção que dados de saúde exigem desde a primeira linha de código.',
		},
		intro: {
			title: 'Dados de saúde <em>pedem mais cuidado.</em>',
			paragraphs: [
				'Para a LGPD, o dado referente à saúde é dado pessoal sensível, com regras mais restritas de uso. Isso muda a forma de construir qualquer sistema da área: quem pode ver o quê, o que fica registrado, onde os dados ficam armazenados e como atender a um pedido do paciente.',
				'Com essa base, ajudamos clínicas e empresas de saúde a tirar a operação do papel e do telefone: agendamento online, confirmação automática, documentos organizados, cobrança e indicadores. Quando a IA entra, ela apoia a equipe, sem tomar decisões clínicas sozinha.',
			],
		},
		forWho: [
			'Clínicas e consultórios que agendam por telefone e WhatsApp e sofrem com faltas e remarcações.',
			'Redes com várias unidades que precisam de agenda, indicadores e padrões comuns.',
			'Laboratórios e centros de diagnóstico que querem se comunicar com os pacientes de forma segura.',
			'Healthtechs que precisam construir o produto com segurança e LGPD desde o início.',
		],
		challenges: [
			{
				title: 'Agenda que consome a recepção',
				description:
					'Marcação, confirmação e remarcação por telefone e mensagem tomam o dia da equipe, e as faltas deixam horários vazios.',
			},
			{
				title: 'Dados sensíveis espalhados',
				description:
					'Fichas, exames e conversas em papel, planilhas e celulares pessoais aumentam o risco de vazamento e dificultam atender os pedidos dos pacientes.',
			},
			{
				title: 'Sistemas que não conversam',
				description:
					'Agenda, prontuário, financeiro e convênios em sistemas separados exigem digitação em dobro e geram divergências.',
			},
			{
				title: 'IA em terreno sensível',
				description:
					'O texto do marco legal da IA aprovado pelo Senado classifica o diagnóstico em saúde como uso de alto risco. Usar IA na área pede revisão humana e registros.',
			},
		],
		solutions: [
			{
				title: 'Agendamento e confirmação',
				description:
					'Agenda online por profissional, sala e procedimento, com confirmação e lembretes automáticos pelo WhatsApp.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Aplicativo do paciente',
				description:
					'Agendamentos, orientações de preparo, documentos e pagamentos num só lugar, com acesso protegido.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Integrações',
				description:
					'Ligação entre agenda, prontuário, financeiro e outros sistemas que a clínica já usa, sem digitação em dobro.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Cobrança e financeiro',
				description: 'Pix e cartão, pacotes e mensalidades, conciliação e repasse aos profissionais.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'IA de apoio à equipe',
				description:
					'Assistentes para dúvidas frequentes, triagem administrativa, resumos e documentos, com revisão de um profissional e sem decisão clínica automática.',
				service: 'inteligencia-artificial',
			},
			{
				title: 'Produto digital para healthtechs',
				description:
					'MVP e plataforma com controle de acesso por perfil, registros de acesso, criptografia e retenção definida desde o início.',
				service: 'mvp-para-startups',
			},
		],
		context: {
			updated: 'dezembro de 2026',
			items: [
				{
					when: 'Em vigor',
					title: 'Dado de saúde é sensível',
					description:
						'A LGPD (art. 5º, II) classifica o dado referente à saúde como dado pessoal sensível, com hipóteses de uso mais restritas.',
					source: fontes.lgpd,
				},
				{
					when: '3 dias úteis',
					title: 'Prazo para comunicar incidentes',
					description:
						'Incidentes de segurança que possam causar risco ou dano relevante devem ser comunicados à ANPD e aos titulares em três dias úteis.',
					source: fontes.anpd,
				},
				{
					when: 'Em tramitação',
					title: 'Marco legal da IA',
					description:
						'O PL 2338/2023 ainda não é lei: em dezembro de 2026, aguarda parecer na comissão especial da Câmara. O texto aprovado pelo Senado inclui o diagnóstico em saúde entre os usos de alto risco.',
					source: fontes.pl2338,
				},
			],
		},
		posts: [
			'sistema-de-agendamento-online',
			'lgpd-multas-anpd-o-que-o-sistema-precisa-ter',
			'lgpd-no-desenvolvimento-de-software',
			'marco-legal-da-ia-pl-2338',
			'whatsapp-api-2027-mensagens-de-marketing',
			'seguranca-em-codigo-gerado-por-ia',
		],
		faq: [
			{
				q: 'Vocês desenvolvem prontuário eletrônico?',
				a: 'Para o prontuário, normalmente recomendamos começar pelos sistemas especializados do mercado, que já atendem às exigências da área. O sob medida costuma entrar em volta deles: agendamento, aplicativo do paciente, financeiro, indicadores e integrações.',
			},
			{
				q: 'Como o sistema protege os dados dos pacientes?',
				a: 'Com controle de acesso por perfil, registro de quem acessou cada informação, criptografia, cópias de segurança, retenção definida e um processo para detectar incidentes a tempo de comunicá-los em três dias úteis. Esses requisitos entram no escopo desde o Discovery.',
			},
			{
				q: 'Posso usar IA no atendimento da clínica?',
				a: 'Pode, em tarefas administrativas e de apoio, como responder dúvidas frequentes, organizar agendamentos e resumir documentos. Decisões clínicas devem ficar com profissionais. O texto do marco legal da IA aprovado pelo Senado trata o diagnóstico em saúde como alto risco, e a LGPD já garante a revisão de decisões automatizadas.',
			},
			{
				q: 'Posso enviar lembretes de consulta pelo WhatsApp?',
				a: 'Pode, pela API oficial do WhatsApp Business. Lembretes e confirmações costumam entrar como mensagens de utilidade. Evite informações de saúde desnecessárias no texto, já que a mensagem pode ser vista por outras pessoas no aparelho.',
			},
			{
				q: 'Onde os dados ficam armazenados?',
				a: 'Em provedores de nuvem que atendem aos requisitos do projeto, com servidores no Brasil quando isso for uma exigência. A escolha do provedor, as transferências internacionais e os contratos com fornecedores entram na análise de LGPD do projeto.',
			},
			{
				q: 'Vocês atendem healthtechs em fase inicial?',
				a: 'Sim. Para quem está começando, o caminho costuma ser um MVP com o essencial, já construído com segurança e LGPD, para validar com profissionais e pacientes antes de crescer.',
			},
		],
	},
	{
		slug: 'educacao',
		title: 'Educação',
		audience: 'a educação',
		short:
			'Plataforma de cursos, app para alunos e famílias, matrícula online, mensalidades com Pix Automático e IA com regras claras.',
		icon: 'pen',
		seo: {
			title: 'Software sob medida para escolas e educação',
			description:
				'Plataforma de cursos, app para alunos e famílias, matrícula online, mensalidades com Pix Automático e IA com regras: software sob medida para escolas e edtechs.',
		},
		hero: {
			title: 'Tecnologia para ensinar <em>e para gerir a escola.</em>',
			lead: 'Criamos plataformas, aplicativos e soluções de IA para escolas, cursos, instituições de ensino e edtechs: da sala de aula digital à matrícula, à mensalidade e à comunicação com as famílias.',
		},
		intro: {
			title: 'Duas frentes, <em>o mesmo aluno.</em>',
			paragraphs: [
				'Toda instituição de ensino tem duas operações ao mesmo tempo: a pedagógica, que cuida de conteúdo, turmas, avaliações e acompanhamento dos alunos, e a administrativa, que cuida de captação, matrícula, contratos, mensalidades e comunicação. Quando as duas usam sistemas que não conversam, o aluno e a família sentem.',
				'Construímos plataformas de cursos, aplicativos e sistemas internos que ligam essas frentes, e integramos as ferramentas que já funcionam bem. Quando a IA entra na sala de aula ou na secretaria, cuidamos para que ela apoie professores e equipes, sem decidir sozinha sobre os alunos.',
			],
		},
		forWho: [
			'Escolas e cursos que querem uma plataforma própria, com a sua marca e as suas regras.',
			'Instituições que controlam matrícula, contratos e mensalidades em planilhas ou sistemas desconectados.',
			'Escolas que precisam melhorar a comunicação com alunos e famílias.',
			'Edtechs que vão construir ou reconstruir o produto.',
		],
		challenges: [
			{
				title: 'Inadimplência e cobrança manual',
				description:
					'Mensalidades acompanhadas uma a uma, boletos reenviados e conversas difíceis tomam o tempo da secretaria e do financeiro.',
			},
			{
				title: 'Comunicação espalhada',
				description:
					'Avisos em grupos de WhatsApp, e-mail, agenda de papel e aplicativo, e ainda assim a família diz que não ficou sabendo.',
			},
			{
				title: 'Plataforma que limita o curso',
				description:
					'Plataformas prontas resolvem o começo, mas limitam a experiência, as regras de acesso e os relatórios, e costumam cobrar por aluno.',
			},
			{
				title: 'IA sem regra',
				description:
					'Alunos e professores já usam IA. A instituição precisa definir como usar com responsabilidade, inclusive em avaliações e na seleção de estudantes.',
			},
		],
		solutions: [
			{
				title: 'Plataforma de cursos',
				description:
					'Área do aluno, trilhas, aulas, materiais, avaliações e certificados, com a sua marca e as suas regras de acesso.',
				service: 'plataformas-web-e-saas',
			},
			{
				title: 'Aplicativo para alunos e famílias',
				description: 'Avisos, agenda, notas, frequência, documentos e pagamentos num só lugar.',
				service: 'desenvolvimento-de-aplicativos',
			},
			{
				title: 'Matrícula e contratos online',
				description:
					'Captação, pré-matrícula, contrato com assinatura eletrônica e envio de documentos, sem filas nem papel.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'Mensalidades com Pix Automático',
				description:
					'O responsável autoriza uma vez e as mensalidades são debitadas na data, com avisos antes do vencimento e acompanhamento de cada status.',
				service: 'sistemas-internos-e-automacao',
			},
			{
				title: 'IA para professores e alunos',
				description:
					'Assistentes que ajudam a preparar materiais, tiram dúvidas sobre o conteúdo do curso e comentam exercícios, com regras claras e supervisão.',
				service: 'inteligencia-artificial',
			},
			{
				title: 'Indicadores acadêmicos e financeiros',
				description:
					'Matrículas, evasão, frequência, desempenho e inadimplência num painel, para a gestão agir cedo.',
				service: 'sistemas-internos-e-automacao',
			},
		],
		context: {
			updated: 'dezembro de 2026',
			items: [
				{
					when: 'Em vigor',
					title: 'Mensalidade pelo Pix Automático',
					description:
						'O responsável autoriza uma única vez no aplicativo do banco, e a instituição envia cada cobrança com 2 a 10 dias de antecedência para débito na data.',
					source: fontes.pixAutomatico,
				},
				{
					when: 'Em vigor',
					title: 'Dados de crianças e adolescentes',
					description:
						'A LGPD (art. 14) exige que esses dados sejam tratados no melhor interesse do titular e, para crianças, pede consentimento específico de pelo menos um dos pais ou do responsável, salvo exceções da lei.',
					source: fontes.lgpd,
				},
				{
					when: 'Em tramitação',
					title: 'Marco legal da IA',
					description:
						'O texto aprovado pelo Senado inclui a seleção de estudantes entre os usos de alto risco. Em dezembro de 2026, o PL 2338/2023 aguarda parecer na comissão especial da Câmara e ainda pode mudar.',
					source: fontes.pl2338,
				},
			],
		},
		posts: [
			'pix-automatico-cobranca-recorrente-whatsapp',
			'marco-legal-da-ia-pl-2338',
			'como-criar-um-saas',
			'lgpd-no-desenvolvimento-de-software',
			'app-nativo-multiplataforma-ou-pwa',
			'gestao-da-mudanca-adocao-de-ia',
		],
		faq: [
			{
				q: 'Plataforma pronta de cursos ou plataforma própria?',
				a: 'Para começar e validar, a plataforma pronta costuma bastar. A própria passa a valer quando a experiência do aluno é um diferencial, quando as regras de acesso e cobrança são específicas, quando há integração com outros sistemas ou quando o custo por aluno pesa. Também dá para começar na pronta e migrar depois, levando os dados.',
			},
			{
				q: 'Dá para cobrar mensalidades pelo Pix Automático?',
				a: 'Dá. O responsável autoriza uma vez no aplicativo do banco e as mensalidades são debitadas na data, sem boleto a cada mês. A instituição envia cada cobrança com 2 a 10 dias de antecedência e acompanha os status no sistema.',
			},
			{
				q: 'Como usar IA na escola com responsabilidade?',
				a: 'Defina para que a IA serve e para que não serve, informe alunos e famílias, mantenha os professores no controle das avaliações e registre os usos sensíveis. O texto do marco legal da IA aprovado pelo Senado trata a seleção de estudantes como alto risco.',
			},
			{
				q: 'O aplicativo pode ser usado por alunos menores de idade?',
				a: 'Pode, com cuidados específicos. A LGPD exige que os dados de crianças e adolescentes sejam tratados no seu melhor interesse e, para crianças, pede consentimento específico de pelo menos um dos pais ou do responsável, salvo exceções da lei. Isso entra no desenho do cadastro e das permissões.',
			},
			{
				q: 'Vocês integram com o sistema acadêmico que já usamos?',
				a: 'Quando o sistema oferece API, exportação de dados ou outro meio de integração, sim. Avaliamos isso no Discovery e, se a integração direta não for possível, propomos a alternativa mais segura.',
			},
			{
				q: 'Vocês atendem edtechs?',
				a: 'Sim. Construímos MVPs e plataformas SaaS para quem está começando e evoluímos produtos que já estão no mercado, com a Metodologia 4Ds.',
			},
		],
	},
];
