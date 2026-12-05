/**
 * Materiais gratuitos (iscas digitais) das páginas /materiais.
 *
 * Os PDFs ficam em public/materiais/ e as capas em src/assets/materiais/.
 * Os arquivos que geram os PDFs estão em scripts/materiais/.
 */
import type { ImageMetadata } from 'astro';
import capaRelatorio from '../assets/materiais/capa-relatorio-2027.png';
import capaGuia from '../assets/materiais/capa-guia-ia-2027.png';

export type Material = {
	slug: string;
	tipo: 'Relatório' | 'Guia';
	titulo: string;
	/** Frase curta para cartões e chamadas. */
	resumo: string;
	seo: { title: string; description: string };
	hero: { title: string; lead: string };
	arquivo: string;
	nomeArquivo: string;
	paginas: number;
	tamanho: string;
	publicado: string;
	atualizado: string;
	capa: ImageMetadata;
	og: string;
	destaques: { titulo: string; texto: string }[];
	paraQuem: string[];
	sumario: string[];
	/** Posts do blog relacionados (aparecem quando publicados). */
	posts: string[];
	/** Tags de post que levam a este material na chamada do fim do artigo. */
	tags: string[];
};

export const materiais: Material[] = [
	{
		slug: 'relatorio-de-tendencias-2027',
		tipo: 'Relatório',
		titulo: 'Relatório Kafé de Tendências 2027',
		resumo:
			'Oito mudanças de tecnologia e do calendário brasileiro que vão mexer no software, no caixa e nas vendas da sua empresa em 2027, e o que fazer com cada uma.',
		seo: {
			title: 'Relatório Kafé de Tendências 2027 (PDF)',
			description:
				'Baixe grátis o Relatório Kafé de Tendências 2027: agentes de IA, reforma tributária, Pix, WhatsApp, LGPD e mais, com datas, números e o que fazer.',
		},
		hero: {
			title: 'Relatório Kafé de Tendências <em>2027.</em>',
			lead: 'Oito mudanças de tecnologia e do calendário brasileiro que vão mexer no software, no caixa e nas vendas da sua empresa, com os números, as datas e o que fazer com cada uma.',
		},
		arquivo: '/materiais/relatorio-kafe-tendencias-2027.pdf',
		nomeArquivo: 'relatorio-kafe-tendencias-2027.pdf',
		paginas: 16,
		tamanho: '0,8 MB',
		publicado: '2026-12-05',
		atualizado: 'dezembro de 2026',
		capa: capaRelatorio,
		og: '/materiais/og-relatorio-tendencias-2027.png',
		destaques: [
			{
				titulo: 'Oito tendências, uma página cada',
				texto: 'Quatro da tecnologia (agentes de IA, segurança, custo da IA e busca com IA) e quatro do Brasil (reforma tributária, Pix, WhatsApp e regras para dados e IA).',
			},
			{
				titulo: 'Números com fonte e data',
				texto: 'Leis, normas do Banco Central, comunicados da Receita, documentação da Meta e do Google e pesquisas do IBGE e do Cetic.br.',
			},
			{
				titulo: 'Calendário de 2027',
				texto: 'As datas que já estão em norma, as que foram anunciadas e as que ainda são previsão, num quadro só.',
			},
			{
				titulo: 'Plano de uma página',
				texto: 'Uma linha por tendência, com o primeiro passo, o responsável e o prazo. É só imprimir e preencher com quem decide.',
			},
		],
		paraQuem: [
			'Donos e sócios de pequenas e médias empresas',
			'Gestores de indústrias, comércio e serviços',
			'Fundadores de startups e times de produto',
			'Quem compra ou constrói software para a empresa',
		],
		sumario: [
			'O ponto de partida: a IA nas empresas brasileiras',
			'Agentes de IA entram no time de software',
			'Segurança no software feito com IA',
			'IA com orçamento: o modelo certo para cada tarefa',
			'O cliente pergunta para a IA antes de achar você',
			'A reforma tributária entra no sistema',
			'O Pix vira plataforma de cobrança',
			'O WhatsApp separa atendimento de marketing',
			'Regras para dados e IA: a LGPD já cobra',
			'Calendário 2027 e plano de uma página',
		],
		posts: ['reforma-tributaria-erp-split-payment', 'pix-2027-cobranca-e-checkout', 'whatsapp-api-2027-mensagens-de-marketing', 'agentic-sdlc-para-dono-de-negocio'],
		tags: [],
	},
	{
		slug: 'guia-estrategia-de-ia',
		tipo: 'Guia',
		titulo: 'Estratégia de IA para empresas: guia prático para 2027',
		resumo:
			'Sete decisões que o dono do negócio precisa tomar antes de investir em IA, com quadros para preencher, plano de 90 dias e modelo de política de uso.',
		seo: {
			title: 'Guia de estratégia de IA para empresas (PDF)',
			description:
				'Baixe grátis o guia com as 7 decisões antes de investir em IA: onde ela paga a conta, custo e retorno, testes, LGPD, equipe e fornecedor.',
		},
		hero: {
			title: 'Estratégia de IA para empresas: <em>guia prático para 2027.</em>',
			lead: 'Sete decisões que o dono do negócio precisa tomar antes de investir em IA, com quadros para preencher com a equipe, um plano de 90 dias e dados do Brasil.',
		},
		arquivo: '/materiais/guia-estrategia-de-ia-2027.pdf',
		nomeArquivo: 'guia-estrategia-de-ia-2027.pdf',
		paginas: 22,
		tamanho: '1 MB',
		publicado: '2026-12-05',
		atualizado: 'dezembro de 2026',
		capa: capaGuia,
		og: '/materiais/og-guia-estrategia-de-ia-2027.png',
		destaques: [
			{
				titulo: 'Sete decisões, em qualquer ordem',
				texto: 'Onde a IA paga a conta, assinar ou construir, custo e retorno, testes, riscos e LGPD, equipe e fornecedor.',
			},
			{
				titulo: 'Quadros para preencher',
				texto: 'Placar de tarefas, conta do retorno, ficha de testes, quadro de permissões, inventário de usos e mapa de resistências.',
			},
			{
				titulo: 'Plano de 90 dias',
				texto: 'Doze semanas com quatro portões de decisão, para tirar a primeira tarefa do papel gastando pouco.',
			},
			{
				titulo: 'Modelo de política de uso',
				texto: 'Dez campos numa página só, para combinar com a equipe o que pode e o que não pode na hora de usar IA.',
			},
		],
		paraQuem: [
			'Donos, sócios e diretores que decidem o investimento',
			'Gestores de áreas que querem usar IA no dia a dia',
			'Indústrias e empresas de serviços com processos repetitivos',
			'Quem não é técnico e precisa decidir bem',
		],
		sumario: [
			'O ponto de partida: o que os números dizem',
			'Decisão 1: onde a IA paga a conta?',
			'Decisão 2: assinar, conectar ou construir?',
			'Decisão 3: quanto vai custar e como provar o retorno?',
			'Decisão 4: como testar antes de confiar?',
			'Decisão 5: que riscos aceitar?',
			'Decisão 6: como levar a equipe junto?',
			'Decisão 7: com quem fazer?',
			'Plano de 90 dias e modelo de política de uso',
			'Glossário e fontes',
		],
		posts: ['custos-de-ia-orcamento-e-roi', 'agent-harness-e-evals-o-que-sao', 'gestao-da-mudanca-adocao-de-ia', 'marco-legal-da-ia-pl-2338'],
		tags: ['inteligência artificial', 'agentes de ia', 'automação de processos', 'chatbots'],
	},
];

export const getMaterial = (slug: string) => materiais.find((material) => material.slug === slug);

/** Material sugerido no fim de um post, a partir das tags dele. */
export const materialParaTags = (tags: string[]) =>
	materiais.find((material) => material.tags.some((tag) => tags.includes(tag))) ?? materiais[0];
