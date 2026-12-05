/**
 * Medição de audiência (Vercel Web Analytics).
 *
 * As visitas às páginas são contadas pelo componente <Analytics /> do layout.
 * Aqui registramos só os cliques nos canais de contato, na faixa de aviso do
 * topo e nos downloads dos materiais, sem nenhum dado pessoal:
 * o nome do evento e a página em que o clique aconteceu.
 */
import { track } from '@vercel/analytics';

document.addEventListener('click', (event) => {
	const link = (event.target as Element | null)?.closest?.('a[href]') as HTMLAnchorElement | null;
	if (!link) return;
	const pagina = location.pathname;
	const href = link.getAttribute('href') ?? '';
	if (link.hasAttribute('data-faixa-link')) {
		track('Clicou na faixa', { destino: href, pagina });
	} else if (/wa\.me|whatsapp\.com/i.test(href)) {
		track('Clique no WhatsApp', { pagina });
	} else if (href.startsWith('mailto:')) {
		track('Clique no e-mail', { pagina });
	} else if (/\/materiais\/[^/?#]+\.pdf$/i.test(href)) {
		track('Baixou material', { material: href.split('/').pop()!.replace(/\.pdf$/i, ''), pagina });
	} else if (/^(https?:\/\/(www\.)?kafeapps\.com\.br)?\/orcamento\/?(\?.*)?$/.test(href) && pagina.replace(/\/$/, '') !== '/orcamento') {
		track('Abriu o pré-orçamento', { pagina });
	}
});
