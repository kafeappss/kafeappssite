/**
 * Marcação dos rascunhos para o que só a equipe pode escrever: casos reais,
 * números, opiniões e a experiência da Kafé. Ex.:
 *
 *   > **[PREENCHER: experiência da Kafé]** Conte um caso real...
 *
 * A prévia conta quantas faltam, e o build recusa publicar (draft: false) um
 * artigo que ainda tenha alguma.
 */
export const PLACEHOLDER = '[PREENCHER';

export const countPlaceholders = (body = '') => body.split(PLACEHOLDER).length - 1;
