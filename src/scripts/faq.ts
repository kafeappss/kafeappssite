/**
 * Lê a seção "Perguntas frequentes" de um artigo em Markdown (um subtítulo
 * "## Perguntas frequentes..." seguido de perguntas em "### ...") e devolve as
 * perguntas e respostas em texto puro, para o FAQPage (schema.org) que ajuda o
 * Google e as IAs a entenderem e citarem as respostas.
 */
export interface FaqItem {
	question: string;
	answer: string;
}

const plain = (markdown: string) =>
	markdown
		.replace(/!\[[^\]]*\]\([^)]*\)/g, '')
		.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
		.replace(/(\*\*|__)(.+?)\1/g, '$2')
		.replace(/(\*|_)(.+?)\1/g, '$2')
		.replace(/`([^`]+)`/g, '$1')
		.replace(/^\s*(?:[-*+]|\d+\.)\s+/gm, '')
		.replace(/\s+/g, ' ')
		.trim();

export const extractFaq = (body = ''): FaqItem[] => {
	const lines = body.split('\n');
	const start = lines.findIndex((line) => /^##\s+perguntas frequentes/i.test(line.trim()));
	if (start === -1) return [];

	const items: FaqItem[] = [];
	let current: { question: string; answer: string[] } | null = null;
	const flush = () => {
		if (!current) return;
		const answer = plain(current.answer.join('\n'));
		if (current.question && answer) items.push({ question: plain(current.question), answer });
	};

	for (const line of lines.slice(start + 1)) {
		if (/^##\s/.test(line)) break;
		const question = line.match(/^###\s+(.+)$/);
		if (question) {
			flush();
			current = { question: question[1], answer: [] };
		} else if (current) {
			current.answer.push(line);
		}
	}
	flush();
	return items;
};

/** O começo do artigo traz uma resposta direta em negrito (o trecho que as IAs costumam citar)? */
export const hasDirectAnswer = (body = '') => {
	const intro = body.split(/^##\s/m)[0] ?? '';
	return /\*\*[^*]{40,}\*\*/.test(intro);
};
