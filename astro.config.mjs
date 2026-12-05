// @ts-check
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// A página /cases só entra no sitemap quando existe pelo menos um case publicado
// (arquivos que começam com "_" são modelos e não são publicados).
const hasCases = readdirSync(new URL('./src/content/cases', import.meta.url)).some(
	(file) => file.endsWith('.md') && !file.startsWith('_'),
);

// Rascunhos do blog (draft: true). Um artigo pode ter link para um rascunho: no site,
// esse link aparece como texto comum e vira link sozinho quando o rascunho é publicado
// (cada publicação gera um build novo). Assim os artigos da fila já nascem interligados.
const blogDir = new URL('./src/content/blog/', import.meta.url);
const draftSlugs = readdirSync(blogDir)
	.filter((file) => file.endsWith('.md') && !file.startsWith('_'))
	.filter((file) => /^draft:\s*true\s*$/m.test(readFileSync(new URL(file, blogDir), 'utf8').split('\n---')[0]))
	.map((file) => file.replace(/\.md$/, ''));

/** @returns {import('astro').AstroIntegration} */
const unlinkDrafts = () => ({
	name: 'kafe-links-para-rascunhos',
	hooks: {
		'astro:build:done': ({ dir }) => {
			if (draftSlugs.length === 0) return;
			const link = new RegExp(
				`<a href="(?:https?://(?:www\\.)?kafeapps\\.com\\.br)?/blog/(?:${draftSlugs.join('|')})/?(?:#[^"]*)?"[^>]*>([\\s\\S]*?)</a>`,
				'g',
			);
			const root = fileURLToPath(dir);
			for (const file of readdirSync(root, { recursive: true })) {
				if (!String(file).endsWith('.html')) continue;
				const path = join(root, String(file));
				const html = readFileSync(path, 'utf8');
				const clean = html.replace(link, '$1');
				if (clean !== html) writeFileSync(path, clean);
			}
		},
	},
});

export default defineConfig({
	site: 'https://www.kafeapps.com.br',
	trailingSlash: 'ignore',
	prefetch: {
		prefetchAll: true,
		defaultStrategy: 'hover',
	},
	integrations: [
		unlinkDrafts(),
		sitemap({
			// A prévia dos rascunhos (/blog/previa) e a tela de acesso dela nunca entram no sitemap.
			filter: (page) =>
				!page.includes('/404') && !page.includes('/blog/previa') && !page.includes('/previa-acesso') && (hasCases || !page.includes('/cases')),
		}),
	],
});
