/**
 * Fila de publicação do blog. Publica UM artigo por dia (o primeiro da fila),
 * a partir das 8h (Brasília).
 *
 * O GitHub Actions (ver .github/workflows/publicar-blog.yml) roda o script a
 * cada 30 minutos com --se-devido: ele só publica quando o horário do dia já
 * passou e o artigo do dia ainda não saiu. Assim, se o GitHub atrasar ou
 * pular uma execução, a seguinte compensa, e nada sai antes da hora.
 * Rodado à mão (sem --se-devido), publica o próximo da fila na hora.
 *
 * Entra na fila o artigo que está, ao mesmo tempo:
 *   - como rascunho (draft: true);
 *   - aprovado (approved: true), marcado no painel em "Aprovado para publicar";
 *   - com a data de publicação de hoje ou anterior (data futura = segura até o dia);
 *   - sem marcações [PREENCHER] no texto.
 * A ordem é a data de publicação e, no empate, o nome do arquivo.
 *
 * Ao publicar, o artigo vira draft: false, ganha a data de hoje e sai da fila.
 *
 * Uso: node scripts/publicar-proximo.mjs [--dry-run] [--se-devido] [--hoje=AAAA-MM-DD] [--agora=HH:MM]
 */
import { appendFileSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const DIR = 'src/content/blog';
// Mesma lista de src/scripts/placeholders.ts; mesma ordem de src/scripts/queue.ts.
const MARKERS = ['[PREENCHER'];
// Horários de publicação em Brasília (um artigo em cada). Hoje: um por dia, às 8h.
// Mantenha igual a PUBLISH_TIMES em src/scripts/queue.ts.
const HORARIOS = [8];

const args = process.argv.slice(2);
const dryRun = args.includes('--dry-run');
const seDevido = args.includes('--se-devido');
const arg = (name) => args.find((item) => item.startsWith(`--${name}=`))?.slice(name.length + 3);
const today = arg('hoje') ?? new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Sao_Paulo' }).format(new Date());
const now =
	arg('agora') ??
	new Intl.DateTimeFormat('en-GB', { timeZone: 'America/Sao_Paulo', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(new Date());

/** Lê o valor de um campo simples do cabeçalho (frontmatter). */
const field = (frontmatter, name) => {
	const match = frontmatter.match(new RegExp(`^${name}:\\s*(.*)$`, 'm'));
	return match ? match[1].trim().replace(/^['"]|['"]$/g, '') : undefined;
};

const posts = readdirSync(DIR)
	.filter((file) => file.endsWith('.md') && !file.startsWith('_'))
	.map((file) => {
		const text = readFileSync(join(DIR, file), 'utf8');
		const [, frontmatter = '', body = ''] = text.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/) ?? [];
		return {
			file,
			slug: file.replace(/\.md$/, ''),
			text,
			frontmatter,
			draft: field(frontmatter, 'draft') === 'true',
			approved: field(frontmatter, 'approved') === 'true',
			date: (field(frontmatter, 'date') ?? '').slice(0, 10),
			pending: MARKERS.some((marker) => body.includes(marker)),
		};
	});

const queue = posts
	.filter((post) => post.draft && post.approved && !post.pending && post.date && post.date <= today)
	.sort((a, b) => a.date.localeCompare(b.date) || a.slug.localeCompare(b.slug));

// Aprovados que não podem sair ainda: ajuda a entender o log do Actions.
for (const post of posts.filter((post) => post.draft && post.approved && !queue.includes(post))) {
	const reason = post.pending ? 'tem [PREENCHER] no texto' : `data de publicação ${post.date}`;
	console.log(`Aguardando: ${post.file} (${reason})`);
}

// Quantos horários de hoje já passaram e quantos artigos já saíram hoje.
if (seDevido) {
	const devidos = HORARIOS.filter((hora) => hora <= Number(now.slice(0, 2))).length;
	const publicadosHoje = posts.filter((post) => !post.draft && post.date === today).length;
	if (publicadosHoje >= devidos) {
		console.log(`Nada a publicar às ${now}: ${publicadosHoje} artigo(s) hoje para ${devidos} horário(s) já passado(s).`);
		process.exit(0);
	}
}

const next = queue[0];
if (!next) {
	console.log(`Fila vazia em ${today}: nada para publicar.`);
	process.exit(0);
}

const frontmatter = next.frontmatter
	.replace(/^draft:.*$/m, 'draft: false')
	.replace(/^date:.*$/m, `date: ${today}`)
	.replace(/\n?^approved:[^\n]*/m, '');
const text = next.text.replace(next.frontmatter, frontmatter);

console.log(`${dryRun ? '[teste] Publicaria' : 'Publicado'}: ${next.slug} (data ${today}). Restam ${queue.length - 1} na fila.`);
if (!dryRun) {
	writeFileSync(join(DIR, next.file), text);
	if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, `slug=${next.slug}\n`);
}
