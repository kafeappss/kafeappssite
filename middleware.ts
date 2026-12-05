/**
 * Senha na prévia dos rascunhos (/blog/previa). Roda na Vercel antes de
 * entregar a página (Routing Middleware); no `npm run dev` e no
 * `npm run preview` a prévia abre sem senha.
 *
 * A senha fica na variável PREVIA_SENHA (Vercel > Settings > Environment
 * Variables). Sem ela, a prévia fica bloqueada para todo mundo. O navegador
 * pede usuário e senha: o usuário pode ser qualquer um.
 */
import { timingSafeEqual } from 'node:crypto';

export const config = {
	matcher: ['/blog/previa', '/blog/previa/:path*'],
};

const sameText = (a: string, b: string) => {
	const left = Buffer.from(a);
	const right = Buffer.from(b);
	return left.length === right.length && timingSafeEqual(left, right);
};

export default function middleware(request: Request) {
	const password = process.env.PREVIA_SENHA;
	if (!password) {
		return new Response('Prévia bloqueada: defina a senha em PREVIA_SENHA na Vercel.', {
			status: 403,
			headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' },
		});
	}

	const header = request.headers.get('authorization') ?? '';
	if (header.startsWith('Basic ')) {
		const credentials = Buffer.from(header.slice('Basic '.length), 'base64').toString('utf8');
		const typed = credentials.slice(credentials.indexOf(':') + 1);
		// Senha certa: segue para a página normalmente.
		if (sameText(typed, password)) return;
	}

	return new Response('Prévia do blog: acesso só com senha.', {
		status: 401,
		headers: {
			'WWW-Authenticate': 'Basic realm="Previa do blog", charset="UTF-8"',
			'Content-Type': 'text/plain; charset=utf-8',
			'Cache-Control': 'no-store',
		},
	});
}
