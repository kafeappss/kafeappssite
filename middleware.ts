/**
 * Senha na prévia dos rascunhos (/blog/previa). Roda na Vercel antes de
 * entregar a página (Routing Middleware); no `npm run dev` e no
 * `npm run preview` a prévia abre sem senha.
 *
 * Quem não entrou vê a tela "Área restrita" (src/pages/previa-acesso.astro) no
 * mesmo endereço. Com a senha certa, o navegador guarda o acesso por 30 dias.
 * A senha fica na variável PREVIA_SENHA (Vercel > Settings > Environment
 * Variables); trocar a senha encerra os acessos guardados. Sem a variável,
 * nenhuma senha funciona.
 */
import { createHmac, timingSafeEqual } from 'node:crypto';
import { rewrite } from '@vercel/functions';

export const config = {
	matcher: ['/blog/previa', '/blog/previa/:path*'],
};

const COOKIE = 'kafe_previa';
const THIRTY_DAYS = 60 * 60 * 24 * 30;
const LOGIN_PAGE = '/previa-acesso/';

const sameText = (a: string, b: string) => {
	const left = Buffer.from(a);
	const right = Buffer.from(b);
	return left.length === right.length && timingSafeEqual(left, right);
};

/** O cookie guarda uma assinatura derivada da senha, nunca a senha. */
const accessToken = (password: string) => createHmac('sha256', password).update('kafe-previa').digest('hex');

const readCookie = (request: Request) =>
	(request.headers.get('cookie') ?? '')
		.split(/;\s*/)
		.find((part) => part.startsWith(`${COOKIE}=`))
		?.slice(COOKIE.length + 1) ?? '';

const redirect = (location: string, cookie?: string) =>
	new Response(null, {
		status: 303,
		headers: { Location: location, 'Cache-Control': 'no-store', ...(cookie ? { 'Set-Cookie': cookie } : {}) },
	});

export default async function middleware(request: Request) {
	const password = process.env.PREVIA_SENHA ?? '';
	const { pathname } = new URL(request.url);

	// Envio da tela de acesso: confere a senha e volta para o mesmo rascunho.
	if (request.method === 'POST') {
		const form = await request.formData().catch(() => null);
		const typed = String(form?.get('senha') ?? '');
		if (password && sameText(typed, password)) {
			return redirect(
				pathname,
				`${COOKIE}=${accessToken(password)}; Path=/blog/previa; Max-Age=${THIRTY_DAYS}; HttpOnly; Secure; SameSite=Lax`,
			);
		}
		return redirect(`${pathname}?erro=1`);
	}

	// Já entrou: segue para a página normalmente.
	if (password && sameText(readCookie(request), accessToken(password))) return;

	return rewrite(new URL(LOGIN_PAGE, request.url), { headers: { 'Cache-Control': 'no-store' } });
}
