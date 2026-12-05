import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// Arquivos que começam com "_" são modelos e não são publicados.
const published = '**/[^_]*.md';

// O painel (Pages CMS) pode salvar um campo opcional vazio como '' ou null:
// trata os dois como "não preenchido" em vez de quebrar o build.
const optional = <T extends z.ZodTypeAny>(schema: T) =>
	z.preprocess((value) => (value === '' || value === null ? undefined : value), schema);

const blog = defineCollection({
	loader: glob({ pattern: published, base: './src/content/blog' }),
	schema: z.object({
		title: z.string(),
		description: z.string(),
		date: z.coerce.date(),
		updated: optional(z.coerce.date().optional()),
		author: optional(z.string().default('Equipe Kafé Apps')),
		tags: optional(z.array(z.string()).default([])),
		draft: optional(z.boolean().default(false)),
		/** Rascunho revisado: entra na fila e é publicado sozinho (ver scripts/publicar-proximo.mjs). */
		approved: optional(z.boolean().default(false)),
	}),
});

const cases = defineCollection({
	loader: glob({ pattern: published, base: './src/content/cases' }),
	schema: z.object({
		title: z.string(),
		client: z.string(),
		segment: z.string(),
		summary: z.string(),
		services: optional(z.array(z.string()).default([])),
		year: optional(z.number().optional()),
		/** Caminho de uma imagem em /public (ex.: '/cases/nome-do-case.jpg'). */
		cover: optional(z.string().optional()),
		results: optional(z.array(z.object({ value: z.string(), label: z.string() })).default([])),
		order: optional(z.number().default(0)),
		draft: optional(z.boolean().default(false)),
	}),
});

export const collections = { blog, cases };
