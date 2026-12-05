/**
 * Marcação dos rascunhos para o que a equipe precisa escrever antes de publicar:
 *
 *   [PREENCHER: ...]  trecho que só a equipe pode escrever (casos, números).
 *
 * A prévia conta quantas faltam, a fila de publicação pula o artigo e o build
 * recusa publicar (draft: false) um artigo que ainda tenha alguma. A mesma
 * lista está em scripts/publicar-proximo.mjs.
 */
export const MARKERS = ['[PREENCHER'];

export const countPlaceholders = (body = '') =>
	MARKERS.reduce((total, marker) => total + body.split(marker).length - 1, 0);
