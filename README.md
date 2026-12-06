# Site da Kafé Apps

Site institucional da [Kafé Apps](https://www.kafeapps.com.br): software house de Jaraguá do Sul (SC) que desenvolve aplicativos, plataformas e soluções de IA em código, com engenharia aumentada por IA.

Feito com [Astro](https://astro.build), gera um site 100% estático (HTML, CSS e um pouco de JavaScript): rápido, bom para SEO e fácil de hospedar em qualquer lugar.

## Identidade visual: cores do Linear e mascote de vidro no estilo do Zirtuno

- **Cores do [Linear](https://linear.app)**, com os mesmos valores que o site deles usa: fundo `#08090a`, texto `#f7f8f8`, cinzas `#d0d6e0`, `#8a8f98` e `#62666d`, bordas brancas a 8% e 12%, botão principal em pílula clara (`#e5e5e6`, texto `#08090a`) e o roxo da marca (`#5e6ad2`) com o destaque `#7170ff`. Os títulos têm dois tons: branco e, no trecho entre `<em>`, cinza.
- O cinza `#62666d`, que o Linear usa em rótulos minúsculos, não passa no contraste mínimo para texto; aqui ele fica só em detalhes, e os textos secundários usam `#8a8f98`.
- **Mascote e ilustrações em vidro escuro** (desligados por enquanto; veja abaixo), no mesmo design do mascote do Zirtuno: corpo quase preto e translúcido que clareia perto da borda, uma linha fina de luz no contorno, reflexo suave em cima, olhos "//" que brilham com halo e, na abertura da home, uma onda de luz roxa em que o mascote fica mergulhado (com o "Diga oi" por cima dela). As formas que ele vira em cada seção usam o mesmo vidro.
- No "(08) Quem somos" da home, no lugar da forma do líquido, fica a tela "Entregas em produção desde 2021" (`src/components/Figure.astro`).
- **Divisões de cor entre as seções** (classes em `src/styles/global.css`): faixas um pouco mais claras (`tone-band`, em "A virada" e no blog), uma faixa no tom da marca (`tone-brand`, em "O que dá para construir") e uma de vidro (`tone-glass`, na IA). Todas são retas, de ponta a ponta da tela, separadas por linhas finas e translúcidas, para as letras do fundo continuarem aparecendo.
- **Convite final**: um painel índigo arredondado com um leque de raios de luz em 3D, na linha do da Stripe: uma meia esfera de raios finos saindo de um ponto de luz forte na borda de baixo, que gira devagar e se inclina para o lado do cursor; os da frente ficam mais longos e claros (`src/components/CtaSection.astro` e `src/scripts/rays.ts`, com a quantidade de raios e a velocidade do giro no topo). Com o mascote ligado, ele descansa nos cantos enquanto o convite está na tela.
- **Mascotinho** (só com o mascote grande desligado): um círculo discreto com os olhos "//" roxos, em fonte mono. Ele pisca, segue o cursor, dá bom dia (uma vez por visita), fica tonto ou bravo se clicarem demais, ri com o mouse em cima, fica triste quando o cursor sai da página, cochila depois de 30 s parado, faz festa quando alguém digita "café" e reage aos elementos com `data-mascot-look`. Em telas largas fica sempre à vista, no alto, no meio do espaço entre o botão "Fale com a gente" e a borda direita da tela; nas outras, no cabeçalho, ao lado do menu. Clicar nele (ou ⌘K / Ctrl+K) abre um painel com busca no site, atalhos, contatos, páginas e perguntas rápidas: as respostas aparecem no próprio painel e, se não achar nada, a pessoa manda a pergunta para a equipe (no WhatsApp, quando houver número em `site.contact.whatsapp`, ou na página de contato, com a mensagem já escrita). Código em `src/components/MiniMascot.astro`, `src/scripts/mini-mascot.ts` e `src/scripts/mini-panel.ts`.
- **"Acelerado por IA."**: no título da seção de IA, a cada 4 segundos (e ao passar o mouse) uma luz atravessa a frase acendendo o contorno de cada letra, no estilo da linha da metodologia: branca na frente e roxa na cauda longa, que vai se apagando; o texto acende junto. Funciona em qualquer trecho marcado com `data-pulse` (código em `src/scripts/pulse.ts`, com a duração, o intervalo e o tamanho da cauda no topo; estilos em `src/styles/global.css`).
- **Ferramentas do dia a dia** (seção de IA da home): as logos das tecnologias correm devagar sobre dois arcos finos (inspirado na Stackr), em círculos escuros e numa cor só; de tempos em tempos um pulso de luz, como o do "Acelerado por IA.", percorre um arco e cada logo acende na cor da marca quando ele passa. Com o mouse em cima (ou tocando, no celular), aparece o nome. A lista vem de `technologies` em `src/data/site.ts`, os desenhos de `src/data/tech-logos.ts` e o movimento de `src/scripts/orbit.ts` (componente `src/components/ToolsOrbit.astro`).
- Cores do vidro no topo de `src/styles/global.css`: `--liquid` (luz do vidro e da onda, `#7c7cff`), `--liquid-ink` (olhos, contorno e crista da onda, `#c9cbff`) e `--liquid-bg` (base do vidro, igual a `--bg`).

### Ligar e desligar o mascote

Por enquanto o mascote e as formas de líquido estão **desligados** (`mascot: false` em `src/data/site.ts`): o site fica só com o texto, e no "(08) Quem somos" continua a tela de entregas. Todo o código continua no projeto; para trazer o mascote de volta (com o vidro, a onda e as transformações), troque para `mascot: true`. Sem o mascote, no pré-orçamento a Kafeína fala dentro do cartão e um painel resume as respostas.

## Destaques

- **Líquido que explica o conteúdo (WebGL)**: um único corpo de líquido, em vidro escuro com borda de luz, acompanha a navegação e vira o desenho do que está escrito: um relógio no problema do tempo, barras de crescimento na virada, um ciclo na metodologia, o K da Kafé no "Sobre" e uma xícara no convite final. Cada forma tem um espaço reservado no layout, rola junto com o conteúdo e nunca fica por cima do texto. Nos cartões de serviço, basta passar o mouse para o líquido virar celular, navegador, IA, foguete, rede ou layout. Veja "Formas do líquido" abaixo.
- **Mascote com personalidade**: no início da home (e tristinho na página 404), com os olhos em "//" inspirados nos recortes do K. Ele acompanha o cursor, pisca, olha para onde a pessoa clica e muda de expressão:
  - clique: uma reação diferente a cada vez (feliz, piscadinha, surpreso, apaixonado); cliques demais o deixam tonto e depois bravo;
  - clique duplo: cambalhota; toque longo (celular): enche de ar;
  - arrastar (mouse): puxa-puxa. O corpo fica no lugar e se inclina, e o pedaço que você segura sai dele preso por um "pescoço" que afina e resiste conforme estica (perto do limite, ele treme de esforço). Ao soltar, a ponta volta num estalo e o corpo achata, balança e assenta;
  - mouse rápido por cima: cócegas; mouse devagar: carinho;
  - mouse em "Tirar minha ideia do papel": acena que sim com a cabeça; num botão de contato ("Fale com a gente", "Começar meu projeto", WhatsApp): aparecem dois pezinhos e ele bate o pé de alegria; em temas de IA: olhos de estrela;
  - cursor sai da página: balança a cabeça que não, tristinho, e comemora quando ele volta; voltar para a aba: comemora;
  - ninguém mexe: boceja e depois cochila;
  - digitar "café" em qualquer lugar: festa; copiar um texto: piscadinha; voltar ao topo depois de ler tudo: carinho;
  - cumprimenta conforme a hora do dia. No celular, a fala aparece dentro do botão "Diga oi".
  Falas em `src/scripts/mascot.ts`; expressões e movimentos em `src/scripts/liquid.ts`.
- **Fundo de letras**: uma grade de letras e números em fonte mono, quase apagada, que acende em manchas que vagam devagar pela tela (e sobem um pouco ao rolar a página). De tempos em tempos uma letra troca por outra, e uma parte das manchas acende na cor da marca. Quando o mascote está ligado, ele e as formas ficam por cima, com o brilho da cor-assinatura em volta. Código em `src/scripts/ascii.ts`; tamanho da letra e da grade no topo do arquivo. As letras ficam 60% mais fortes no topo de cada página (o elemento com `data-ascii-strong`) e 30% mais fracas no resto, com uma passagem suave que acompanha a rolagem (`STRONG`, `WEAK` e `FADE` no topo de `src/scripts/ascii.ts`). Com o mouse por cima, as letras coladas no cursor acendem de leve (a recém-tocada embaralha um instante, como num terminal) e deixam um rastro contínuo que se apaga sozinho em uns 3 segundos (`TOUCH_*` e `TRAIL_LIFE` no mesmo arquivo).
- **Trilho de seções**: à direita (telas largas), uma régua compacta de tracinhos com uma bolinha no começo de cada seção. Parada, ela fica lisa e só o tracinho da posição atual se destaca; durante a rolagem, os tracinhos perto da posição atual crescem como uma lupa, que some pouco depois de parar. Com o mouse por cima, a lupa segue o cursor e mostra o nome da seção; clicar leva até lá (pelo teclado, cada seção é um botão).
- **Acessível e leve**: respeita "reduzir movimento" do sistema, tem fundo estático quando não há WebGL, reduz a qualidade em aparelhos mais modestos e economiza bateria quando a página está parada.
- **Conteúdo para SEO e AEO**: página para cada serviço, blog com artigos originais e dados estruturados (schema.org), sitemap, `robots.txt`, `llms.txt` com perfil e índice de conteúdo para sistemas de IA, `llms-full.txt` com os artigos publicados e imagem de compartilhamento.

## Como rodar

Requer Node.js 22.12 ou mais recente.

```bash
npm install
npm run dev      # ambiente local em http://localhost:4321
npm run build    # gera o site final na pasta dist/
npm run preview  # visualiza o build localmente
npm run check    # verificação de tipos
```

## Onde editar cada coisa

| O que | Onde |
| --- | --- |
| Contatos, redes sociais, CNPJ, números, diferenciais, depoimentos, clientes e tecnologias | `src/data/site.ts` |
| Logos dos clientes (SVG em branco, sem fundo) | `src/assets/clients/` + lista `clients` em `src/data/site.ts` |
| Desenhos do líquido (relógio, celular, foguete…) | `src/scripts/shapes.ts` |
| Falas e reações do mascote | `src/scripts/mascot.ts` |
| Expressões do mascote, fundo e física do líquido | `src/scripts/liquid.ts` |
| Cor do líquido e dos olhos do mascote | `--liquid` e `--liquid-ink` em `src/styles/global.css` |
| Fundo de letras (cor das letras e da parte que acende) | `--ascii-ink` e `--ascii-glow` em `src/styles/global.css`; o desenho em `src/scripts/ascii.ts` |
| Serviços (cards e páginas `/servicos/...`) | `src/data/services.ts` |
| Método, formatos de trabalho, comparativo e perguntas frequentes | `src/data/method.ts` |
| Artigos do blog | painel em [app.pagescms.org](https://app.pagescms.org) ou `src/content/blog/*.md` (use `_modelo-de-post.md` como base); prévia dos rascunhos em `/blog/previa` |
| Cases | painel em [app.pagescms.org](https://app.pagescms.org) ou `src/content/cases/*.md` (use `_modelo-de-case.md` como base) |
| Cores (as do Linear), fontes e espaçamentos | `src/styles/global.css` (variáveis no topo) |
| Divisões de cor entre as seções | classes `tone-band`, `tone-brand` e `tone-glass` em `src/styles/global.css`, aplicadas nas seções de `src/pages/index.astro` |
| Logos das ferramentas (arcos da seção de IA) | lista em `technologies` (`src/data/site.ts`) e desenhos em `src/data/tech-logos.ts` |
| Convite final (painel índigo e raios de luz) | `src/components/CtaSection.astro` e `src/scripts/rays.ts` |
| Mascotinho (círculo com os olhos "//"), suas falas e o painel de busca | `src/components/MiniMascot.astro`, `src/scripts/mini-mascot.ts` e `src/scripts/mini-panel.ts` |
| Logos (KAFÉ APPS e o símbolo K) | `src/assets/brand/` e `public/favicon.svg` |
| Arquivos da marca para download (K e logo, branco e preto, sem fundo) | `public/brand/` |

Seções que dependem de listas vazias (hoje: depoimentos e cases) **não aparecem** até receberem conteúdo. Assim nada de "exemplo" vai para o ar por engano.

### Formas do líquido e trilho de seções

Cada seção diz qual desenho o líquido deve formar enquanto ela está no meio da tela:

```astro
<section data-liquid="rocket" data-rail="MVP">…</section>
```

- `data-liquid="nome [lugar]"`: `nome` é uma das formas de `src/scripts/shapes.ts` (`mascot`, `clock`, `bars`, `code`, `code-ai`, `ai`, `phone`, `browser`, `rocket`, `nodes`, `layout`, `cycle-0` a `cycle-4`, `k`, `cup`, `rest`, `pool`, `page`). O `lugar` só vale quando a seção não tem espaço reservado: `stage` (ao lado do texto, padrão), `bottom`, `center` ou `view` (tela toda).
- `data-rail="Nome"`: inclui a seção no trilho da direita (aparece quando a página tem pelo menos três).
- Espaço da forma: coloque `<LiquidSlot class="slot" />` dentro da seção (ou qualquer elemento com `data-liquid-anchor`). A forma mora ali e rola junto com o conteúdo; sem espaço, ela fica ao lado do texto (ou num canto, no celular). A classe `slot` com `head-split` em volta do título monta o layout "título + forma" usado nas seções.
- `data-liquid-hover="phone"`: num cartão, o líquido vira essa forma ao passar o mouse (no celular, vale o cartão que estiver no meio da tela). O cartão pode ter o próprio `data-liquid-anchor`; se não tiver, usa o espaço da seção.
- `data-horizon`: no estilo `liquid`, desenha a faixa de café no fim da seção (`data-horizon="0.1"` ajusta a altura).
- `data-mascot-look="nod"`, `"tap"`, `"love"` ou `"star"`: o mascote olha para o elemento e reage quando o mouse passa por ele (acena que sim, bate o pezinho, fica apaixonado ou com olhos de estrela).

Para testar no console do navegador: `__liquid.show('rocket')` mostra uma forma, `__liquid.react('love')` faz o mascote reagir (`happy`, `wink`, `surprise`, `love`, `dizzy`, `angry`, `giggle`, `spin`, `star`, `sad`, `pet`, `yawn`, `inflate`, `party`) `__liquid.advance(3)` adianta a animação em 3 segundos, `__liquid.state()` mostra a forma atual e a fase da transformação e `__liquid.tint('#3b6ef0', '#ffffff')` testa outra cor para o líquido e os olhos.

### Fontes

- **Inter** no texto (já incluída).
- **Gilroy** nos títulos. É uma fonte paga, então o site não a distribui: coloque os arquivos licenciados em `public/fonts/gilroy/` com o peso no nome (ex.: `Gilroy-Bold.woff2`, `Gilroy-SemiBold.woff2`). No próximo build, os títulos passam a usar a Gilroy automaticamente. Enquanto a pasta estiver vazia, os títulos usam a Figtree, gratuita e de desenho parecido.

### Formulário de contato

Em `src/data/site.ts`, dentro de `contact`:

- `briefUrl`: o pré-orçamento com a Kafeína (`/orcamento`, veja abaixo), disponível como alternativa para quem prefere estimar o projeto antes de conversar.
- `kafeinaEndpoint`: endereço do serviço da Kafeína (pasta `workers/kafeina`), que escreve o resumo do projeto com IA e repassa o pedido ao CRM.
- `formEndpoint`: endereço de um serviço que recebe formulários (Formspree, Web3Forms, Getform ou um endpoint próprio). Quando preenchido, as mensagens são enviadas direto do site.
- `whatsapp`: número só com dígitos, com DDI e DDD (ex.: `5547999999999`). Ativa os CTAs comerciais, o ícone discreto do WhatsApp no desktop e, se não houver `formEndpoint`, o formulário abre o WhatsApp com a mensagem pronta.
- `email`: usado nos links de e-mail e como último recurso do formulário.

### Pré-orçamento com a Kafeína (`/orcamento`)

Formulário em cinco etapas (projeto, problema, escopo, contato e estimativa), com o mascote como anfitrião: ele cumprimenta, acena que sim ao escolher o projeto, olha enquanto a pessoa escreve, se assusta com prazo urgente, balança a cabeça que não quando falta preencher algo, gira enquanto calcula e faz festa no resultado. No celular, as falas aparecem num balão logo abaixo do cabeçalho.

O resultado mostra a faixa de investimento, o prazo, uma avaliação do investimento que a pessoa indicou, o escopo sugerido para a primeira versão (com itens tirados da descrição, como agenda, pagamentos ou chat) e a divisão nas 4Ds.

- **Perguntas, falas e preços** ficam em `src/data/kafeina.ts`. A tabela `pricing` define investimento (em mil reais) e semanas por tipo de projeto e escopo; `showPrices: false` esconde os valores e mostra só prazo e escopo.
- **Para onde vai o pedido:** com `kafeinaEndpoint`, o serviço da Kafeína escreve o resumo com IA e entrega o contato ao CRM (o site só diz "recebemos" quando a entrega é confirmada). Sem ele, tenta o `formEndpoint`. Sem nenhum dos dois, a pessoa envia o pré-orçamento por WhatsApp ou e-mail, com a mensagem pronta.
- **Serviço de IA:** instruções em `workers/kafeina/README.md`. Para a IA vão só as respostas sobre o projeto (nunca nome, e-mail ou telefone).

### Publicar um case

1. Copie `src/content/cases/_modelo-de-case.md` para um novo arquivo **sem** o `_` no início (ex.: `app-de-agendamento.md`).
2. Preencha com informações que o cliente autorizou divulgar. Imagens vão em `public/cases/`.
3. O item "Cases" aparece automaticamente no menu e no rodapé.

### Blog: painel, rascunhos e prévia

**Painel (Pages CMS).** Os artigos e os cases podem ser editados num painel, sem mexer em código:

1. Entre em [app.pagescms.org](https://app.pagescms.org) com a conta do GitHub.
2. Na primeira vez, instale o app do Pages CMS no GitHub e autorize o repositório `kafeappss/kafeappssite`.
3. Abra o projeto na branch do site. Aparecem as listas **Blog** e **Cases**.
4. Edite e clique em **Save**. Cada salvamento vira um commit, e a Vercel atualiza o site sozinha em 1 ou 2 minutos.

A configuração do painel (campos, rótulos e dicas de cada campo) fica em `.pages.yml`. O painel é gratuito e em inglês. Imagens enviadas por ele vão para `public/uploads/`.

**Rascunhos.** Todo artigo com **Rascunho** marcado (`draft: true`) fica fora do site: não aparece no blog, na home, no sitemap, no `llms.txt` nem na busca do mascotinho. Novos artigos criados no painel já nascem como rascunho.

**Prévia.** Cada rascunho ganha uma página de prévia com o visual final, em `/blog/previa/nome-do-arquivo`, e a lista de todos fica em `/blog/previa`. Em cima da prévia aparece a faixa "Rascunho" com os números de SEO (tamanho do título e do resumo, quantidade de palavras), em laranja quando estão fora do ideal. As prévias ficam fora do Google e do sitemap (`noindex` e `robots.txt`), não aparecem em nenhum menu e **só abrem com senha**: quem não entrou vê a tela "Área restrita", com o visual do site e um link para o blog. Digite a senha uma vez e o navegador guarda o acesso por 30 dias. A senha fica na Vercel, em **Settings > Environment Variables**, na variável `PREVIA_SENHA`; depois de criar ou trocar a senha, faça um **Redeploy** do último deploy para ela valer (trocar a senha encerra os acessos guardados). A trava está em `middleware.ts` e a tela em `src/pages/previa-acesso.astro`; elas só rodam na Vercel, e no `npm run dev` a prévia abre sem senha.

**Trechos a preencher.** Quando um rascunho tem algo que só a equipe pode escrever (casos reais, números, opinião em primeira pessoa), o trecho vem marcado com `[PREENCHER: ...]`, com as perguntas que o trecho precisa responder. Troque a marcação pelo texto (ou apague o bloco, se não houver caso real). A prévia mostra quantas faltam, e o site **não publica** um artigo que ainda tenha uma marcação: o build para com um aviso dizendo qual artigo é.

**Links entre artigos.** Um artigo pode ter link para outro que ainda é rascunho. No site, esse link aparece como texto comum e vira link sozinho quando o outro artigo for publicado (a regra está em `astro.config.mjs`). Assim, os artigos da fila já nascem ligados entre si.

**Autor.** O padrão é **Equipe Kafé Apps**. Nos artigos mais pessoais, escolha **Gileade Bazilio**: o nome aparece com o @ e o link do perfil, e o Google recebe a autoria como pessoa. Os autores (nome, @, link, cargo e bio) ficam em `src/data/authors.ts`; com a bio preenchida, o artigo ganha o quadro "Sobre o autor" no fim.

**Publicação automática (fila).** Depois de revisar a prévia, marque **Aprovado para publicar** e salve. O artigo entra na fila e um robô do GitHub publica **um artigo por dia, a partir das 8h** (horário de Brasília), sozinho. O GitHub costuma atrasar e às vezes pula as execuções agendadas, então o robô tenta a cada 30 minutos: o artigo do dia sai na primeira execução depois das 8h, que pode levar algumas horas, e nunca sai mais de um por dia. Ao publicar, ele desmarca Rascunho, troca a data de publicação para o dia, confere se o site continua compilando e salva. A Vercel coloca no ar em 1 ou 2 minutos.

- A ordem da fila é a **Data de publicação** (a mais antiga sai primeiro). Ela vale como "não antes de": um artigo aprovado com data futura espera até esse dia.
- Artigo com marcação `[PREENCHER]` não entra na fila, mesmo aprovado.
- A fila e a posição de cada artigo aparecem em `/blog/previa` e na faixa da prévia.
- Para publicar o próximo da fila na hora: no GitHub, aba **Actions** > **Publicar artigo da fila** > **Run workflow**.
- O GitHub pode atrasar bastante os horários agendados, e desliga as tarefas agendadas de repositórios sem nenhuma atividade por 60 dias. Se isso acontecer, aparece um aviso na aba **Actions** com o botão para religar.
- O robô fica em `.github/workflows/publicar-blog.yml` e `scripts/publicar-proximo.mjs` (teste local sem alterar nada: `node scripts/publicar-proximo.mjs --dry-run`).

**Publicar na hora.** Desmarque **Rascunho**, troque a **Data de publicação** para o dia e salve. O artigo sai da prévia e passa a morar em `/blog/nome-do-arquivo`.

**Sem o painel.** Também dá para criar o arquivo `.md` direto em `src/content/blog/`. Use `src/content/blog/_modelo-de-post.md` como base: ele traz a estrutura que deixa o artigo pronto para SEO e para as IAs (resposta direta em negrito no começo, subtítulos em forma de pergunta, perguntas frequentes no fim e um convite para o próximo passo).

## Hospedagem

O comando `npm run build` gera a pasta `dist/`, que funciona em qualquer hospedagem de site estático:

- **Vercel, Netlify ou Cloudflare Pages**: conecte este repositório e use `npm run build` como comando de build e `dist` como pasta de saída.
- **Hospedagem atual (cPanel/FTP)**: rode `npm run build` e envie o conteúdo da pasta `dist/` para a pasta pública do domínio.

## Antes de publicar

- [ ] Confirmar e-mail comercial, WhatsApp e, se possível, configurar `formEndpoint`.
- [ ] Preencher o CNPJ da Kafé Apps LTDA em `src/data/site.ts`.
- [ ] Ajustar a tabela de preços e prazos do pré-orçamento (`pricing` em `src/data/kafeina.ts`; os valores atuais são provisórios).
- [ ] Publicar o serviço da Kafeína (`workers/kafeina`) e preencher `kafeinaEndpoint`, ou definir outro destino para os pedidos.
- [ ] Revisar os números "10x mais agilidade" e "até 40% mais econômico" (vieram do site atual).
- [ ] Confirmar que todos os clientes em `src/assets/clients/` autorizam o uso do logo (vieram do site atual).
- [ ] Revisar as respostas das perguntas frequentes (NDA, prazos, propriedade).
- [ ] Adicionar os arquivos da Gilroy em `public/fonts/gilroy/`.
- [ ] Adicionar cases e depoimentos reais.
- [ ] Revisar a política de privacidade com o jurídico.
