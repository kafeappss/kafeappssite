# Materiais gratuitos (PDFs)

Os dois PDFs de `/materiais` são gerados a partir dos arquivos desta pasta:

| Material | Texto e dados | Saída |
| --- | --- | --- |
| Relatório Kafé de Tendências 2027 | `relatorio/dados.py` (tendências, calendário, fontes) e `relatorio/gerar.py` (páginas e visual) | `public/materiais/relatorio-kafe-tendencias-2027.pdf` |
| Estratégia de IA para empresas | `whitepaper/gerar.py` (usa o visual do relatório) | `public/materiais/guia-estrategia-de-ia-2027.pdf` |

## Como atualizar

Precisa de Python 3, das dependências do site (`npm install`, por causa das fontes) e do Playwright com o Chromium (`npx playwright install chromium`).

```sh
# 1. HTML de cada material
python3 scripts/materiais/relatorio/gerar.py
python3 scripts/materiais/whitepaper/gerar.py

# 2. PDF (o relatório no terminal avisa se alguma página estourou o espaço)
node scripts/materiais/render.mjs scripts/materiais/relatorio/relatorio.html public/materiais/relatorio-kafe-tendencias-2027.pdf
node scripts/materiais/render.mjs scripts/materiais/whitepaper/whitepaper.html public/materiais/guia-estrategia-de-ia-2027.pdf

# 3. Capas do site e imagens de compartilhamento
node scripts/materiais/capas.mjs
```

Depois, confira em `src/data/materiais.ts` se o número de páginas, o tamanho do arquivo e a data de atualização continuam certos.

Regras do texto: português do Brasil, sem travessão (o gerador recusa o HTML se encontrar um) e toda informação com fonte na página de fontes.
