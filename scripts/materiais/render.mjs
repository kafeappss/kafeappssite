// Uso: node scripts/materiais/render.mjs <html> <pdf> [pastaDeCapturas] [paginas=1,2,...]
// Gera o PDF e mostra, por página, se algum conteúdo passou do limite (pageOverflow/contentOverflow).
import { createRequire } from 'module';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const [htmlPath, pdfPath, shotsDir, pagesArg] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1 });
await page.emulateMedia({ media: 'print' });
await page.goto(pathToFileURL(resolve(htmlPath)).href, { waitUntil: 'load' });
await page.evaluate(() => document.fonts.ready);

const report = await page.evaluate(() => {
	const fonts = [...document.fonts].map((f) => `${f.family}:${f.status}`);
	const pages = [...document.querySelectorAll('.pagina')].map((pg, i) => {
		const c = pg.querySelector('.conteudo');
		const out = { n: i + 1, pageOverflow: pg.scrollHeight > pg.clientHeight + 1 };
		if (c) {
			const top = c.getBoundingClientRect().top;
			let bottom = top;
			for (const ch of c.children) bottom = Math.max(bottom, ch.getBoundingClientRect().bottom);
			out.contentOverflow = c.scrollHeight > c.clientHeight + 1;
			out.freePx = Math.round(c.clientHeight - (bottom - top));
		}
		// texto que vaza horizontalmente
		const wide = [...pg.querySelectorAll('*')].filter((el) => el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflow !== 'visible');
		if (wide.length) out.wide = wide.slice(0, 3).map((el) => el.className);
		return out;
	});
	return { fonts, pages };
});
console.log(JSON.stringify(report.fonts));
for (const p of report.pages) console.log(JSON.stringify(p));

await page.pdf({ path: pdfPath, preferCSSPageSize: true, printBackground: true });

if (shotsDir) {
	const want = pagesArg ? pagesArg.split(',').map(Number) : null;
	const els = await page.$$('.pagina');
	for (let i = 0; i < els.length; i++) {
		if (want && !want.includes(i + 1)) continue;
		await els[i].screenshot({ path: `${shotsDir}/p${String(i + 1).padStart(2, '0')}.png` });
	}
}
await browser.close();
