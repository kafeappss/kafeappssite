/**
 * Fila de publicação automática do blog (ver scripts/publicar-proximo.mjs e
 * .github/workflows/publicar-blog.yml): rascunhos aprovados e sem marcações
 * [PREENCHER], na ordem em que o robô vai publicar.
 */
import type { CollectionEntry } from 'astro:content';
import { countPlaceholders } from './placeholders';

/** Horários de publicação, em Brasília (mesmo HORARIOS de scripts/publicar-proximo.mjs). */
export const PUBLISH_TIMES = ['8h'];

/** Mesma ordem do script: data de publicação e, no empate, o nome do arquivo. */
export const publishQueue = (posts: CollectionEntry<'blog'>[]) =>
	posts
		.filter((post) => post.data.draft && post.data.approved && countPlaceholders(post.body) === 0)
		.sort((a, b) => a.data.date.getTime() - b.data.date.getTime() || a.id.localeCompare(b.id));
