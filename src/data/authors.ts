/**
 * Autores do blog. O campo "author" de cada artigo usa o nome exato daqui.
 * A equipe assina como organização; pessoas ganham o @ com link no artigo e
 * aparecem como Person nos dados estruturados (o que reforça a autoria para o
 * Google e as IAs).
 */
import { site } from './site';

export interface Author {
	name: string;
	type: 'Organization' | 'Person';
	/** Perfil público mostrado ao lado do nome (ex.: @usuario). */
	handle?: string;
	/** Link do perfil. */
	href?: string;
	/** Cargo, quando houver (aparece no artigo e nos dados estruturados). */
	jobTitle?: string;
	/** Bio curta (1 a 2 frases). Com ela, o artigo ganha um quadro "Sobre o autor" no fim. */
	bio?: string;
}

export const authors: Author[] = [
	{ name: 'Equipe Kafé Apps', type: 'Organization' },
	{
		name: 'Gileade Bazilio',
		type: 'Person',
		handle: '@gileadebazilio',
		href: 'https://www.instagram.com/gileadebazilio/',
	},
];

export const getAuthor = (name: string): Author =>
	authors.find((author) => author.name === name) ?? { name, type: 'Person' };

/** Autor no formato do schema.org, para o BlogPosting. */
export const authorSchema = (author: Author) =>
	author.type === 'Organization'
		? { '@type': 'Organization', name: author.name, url: site.url }
		: {
				'@type': 'Person',
				name: author.name,
				...(author.jobTitle ? { jobTitle: author.jobTitle } : {}),
				...(author.href ? { url: author.href, sameAs: [author.href] } : {}),
				worksFor: { '@id': `${site.url}/#organizacao` },
			};
