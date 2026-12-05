// Uso: node scripts/materiais/capas.mjs
// Depois de gerar o HTML dos dois materiais, cria as capas usadas no site
// (src/assets/materiais) e as imagens de compartilhamento 1200x630 (public/materiais).
import { createRequire } from 'node:module';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const AQUI = fileURLToPath(new URL('.', import.meta.url));
const REPO = resolve(AQUI, '../..');
const CAPAS = join(REPO, 'src/assets/materiais');
const PUBLICO = join(REPO, 'public/materiais');
const url = (caminho) => pathToFileURL(caminho).href;
const fonte = (nome, arquivo) => url(join(REPO, 'node_modules/@fontsource-variable', nome, 'files', arquivo));

const materiais = [
	{
		html: join(AQUI, 'relatorio/relatorio.html'),
		capa: 'capa-relatorio-2027.png',
		og: 'og-relatorio-tendencias-2027.png',
		titulo: 'Relatório Kafé de Tendências 2027',
		info: '8 tendências, calendário de 2027 e um plano de uma página · PDF, 16 páginas',
	},
	{
		html: join(AQUI, 'whitepaper/whitepaper.html'),
		capa: 'capa-guia-ia-2027.png',
		og: 'og-guia-estrategia-de-ia-2027.png',
		titulo: 'Estratégia de IA para empresas: guia prático para 2027',
		info: '7 decisões, quadros para preencher e plano de 90 dias · PDF, 22 páginas',
	},
];

const browser = await chromium.launch();

// Capa: primeira página do PDF, em alta resolução.
const pagina = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
for (const m of materiais) {
	await pagina.goto(url(m.html));
	await pagina.evaluate(() => document.fonts.ready);
	await (await pagina.$('.pagina')).screenshot({ path: join(CAPAS, m.capa) });
}

// Imagem de compartilhamento (Open Graph). O HTML vai para um arquivo
// porque setContent não carrega imagens e fontes locais.
const og = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
const tmp = join(mkdtempSync(join(tmpdir(), 'kafe-og-')), 'og.html');
for (const m of materiais) {
	writeFileSync(
		tmp,
		`<!doctype html><html><head><meta charset="utf-8"><style>
	@font-face{font-family:F;src:url('${fonte('figtree', 'figtree-latin-wght-normal.woff2')}')format('woff2');font-weight:300 900}
	@font-face{font-family:I;src:url('${fonte('inter', 'inter-latin-wght-normal.woff2')}')format('woff2');font-weight:100 900}
	*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#f2f2f0;display:flex;overflow:hidden;font-family:I}
	.t{flex:1;padding:72px 0 64px 72px;display:flex;flex-direction:column}
	.k{font-size:18px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:#555;margin-bottom:22px}
	h1{font-family:F;font-weight:700;font-size:58px;line-height:1.02;letter-spacing:-.035em;color:#0b0b0b;max-width:620px}
	p{margin-top:auto;font-size:22px;line-height:1.4;color:#333;max-width:560px}
	.c{width:440px;position:relative}.c img{position:absolute;width:380px;left:20px;top:64px;border-radius:6px;box-shadow:0 30px 60px rgba(0,0,0,.28);transform:rotate(3deg)}
	</style></head><body><div class="t"><div class="k">Material gratuito</div><h1>${m.titulo}</h1><p>${m.info}</p></div><div class="c"><img src="${url(join(CAPAS, m.capa))}"></div></body></html>`,
	);
	await og.goto(url(tmp));
	await og.evaluate(() => document.fonts.ready);
	await og.waitForTimeout(200);
	await og.screenshot({ path: join(PUBLICO, m.og) });
}

await browser.close();
console.log('capas e imagens de compartilhamento atualizadas');
