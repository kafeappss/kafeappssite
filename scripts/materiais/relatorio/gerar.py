"""Gera relatorio.html (A4) do Relatório Kafé de Tendências 2027."""
import html
import re
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import dados  # noqa: E402

AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parents[2]  # raiz do repositório
FIGTREE = REPO / 'node_modules/@fontsource-variable/figtree/files/figtree-latin-wght-normal.woff2'
INTER = REPO / 'node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2'
WORDMARK = (REPO / 'src/assets/brand/kafe-wordmark.svg').read_text().strip()
SITE = 'https://www.kafeapps.com.br'

K = '<svg class="k" viewBox="0 0 530 530" aria-hidden="true"><path fill="currentColor" d="M0 0H227V165H255L302 0H530V191L402 265L530 339V530H302L265 403H227V530H0Z"/></svg>'
SETA = '<svg class="seta" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4.5 12 8l-3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

TOTAL_PAGINAS = 16
TITULO = 'Relatório Kafé de Tendências 2027'

RESUMOS = [
    'A escrita do código acelera. Processo, testes e revisão humana passam a separar um fornecedor do outro.',
    'O risco cresce no código gerado e nos agentes com acesso demais. A resposta é processo, e não proibição.',
    'O custo da IA está no uso de cada mês. Escolha o modelo por tarefa e meça o custo por resultado.',
    'Menos cliques e mais respostas prontas. Conteúdo original e medição passam a pesar mais.',
    'CBS cobrada, PIS e Cofins extintos e split payment em teste. É projeto, e não atualização.',
    'Cobrança híbrida, crédito na hora do pagamento e Pix Automático na conta-salário.',
    'O marketing deixa a Cloud API em outubro. Quem migra no primeiro semestre evita surpresa.',
    'A LGPD já cobra, e o marco legal da IA segue na Câmara. Inventário e política de uso já.',
]

PRIMEIROS_PASSOS = [
    'Pedir ao fornecedor o fluxo de especificação, testes e revisão humana.',
    'Pôr revisão humana, varreduras e inventário de componentes no contrato.',
    'Definir um teto de gasto e medir o custo por resultado.',
    'Conferir a indexação e acompanhar os cliques vindos da IA no Search Console.',
    'Mapear onde o sistema calcula e emite tributos.',
    'Avaliar o Pix Automático e a cobrança híbrida na conciliação.',
    'Listar os envios de marketing e agendar a migração no 1º semestre.',
    'Fazer o inventário de IA e dados pessoais e publicar a política de uso.',
]

TITULOS_CURTOS = [
    'Agentes de IA no software', 'Segurança do software com IA', 'IA com orçamento', 'Busca com respostas de IA',
    'Reforma tributária', 'Pix como plataforma de cobrança', 'WhatsApp: atendimento e marketing', 'Regras para dados e IA',
]


def tipografia(texto):
    texto = re.sub(r'"([^"]+)"', '\u201c\\1\u201d', texto)
    for a in ('R$ ', 'US$ ', 'nº ', 'art. '):
        texto = texto.replace(a, a[:-1] + '\u00a0')
    texto = re.sub(r'(\d) (mil|milhões|bilhões|trilhões|dias|bi)\b', '\\1\u00a0\\2', texto)
    return texto


def e(texto):
    return html.escape(tipografia(texto), quote=False)


def cabecalho(n):
    return f'''<header class="topo"><span class="marca">{K}<span>{TITULO}</span></span><span class="num-pag">{n:02d}</span></header>'''


def rodape(secao):
    return f'''<footer class="rodape"><span>{e(secao)}</span><a href="{SITE}">kafeapps.com.br</a></footer>'''


def selo(status):
    if not status:
        return ''
    classe = {'Em norma': 'norma', 'Em norma*': 'norma', 'Anunciado': 'anunciado', 'Previsão': 'previsao', 'Em tramitação': 'tramitacao'}[status]
    return f'<span class="selo selo-{classe}">{e(status)}</span>'


def capa():
    return f'''<section class="pagina capa">
  <div class="capa-k">{K}</div>
  <div class="capa-topo"><span class="capa-wordmark">{WORDMARK}</span></div>
  <div class="capa-meio">
    <p class="capa-kicker">Relatório Kafé de Tendências</p>
    <h1 class="capa-ano">2027</h1>
    <p class="capa-sub">8 mudanças de tecnologia e do calendário brasileiro que vão mexer no software, no caixa e nas vendas da sua empresa, e o que fazer com cada uma.</p>
  </div>
  <div class="capa-pe"><span>Dezembro de 2026</span><span>kafeapps.com.br</span></div>
</section>'''


def pagina_sobre():
    paragrafos = ''.join(f'<p>{e(p)}</p>' for p in dados.SOBRE)
    selos = ''.join(f'<div class="selo-item">{selo(nome)}<p>{e(desc)}</p></div>' for nome, desc in dados.SELOS)
    usos = [
        'Comece pelo ponto de partida, que mostra onde as empresas brasileiras estão no uso de IA.',
        'Vá direto às tendências que afetam o seu negócio. Cada uma ocupa uma página.',
        'Use o calendário de 2027 para planejar prazos e o plano de uma página para dividir responsabilidades.',
    ]
    lista = ''.join(f'<li><span class="li-num">{i}</span><span>{e(u)}</span></li>' for i, u in enumerate(usos, 1))
    return f'''<section class="pagina">
  {cabecalho(2)}
  <div class="conteudo">
    <p class="rotulo">Antes de começar</p>
    <h2 class="titulo-pagina">Sobre este relatório</h2>
    <div class="sobre-texto">{paragrafos}</div>
    <div class="bloco-cinza">
      <h3 class="rotulo">Como ler os selos</h3>
      <p class="bloco-lead">Cada data e cada número relacionado a regras traz um selo que indica o quanto ele já está definido.</p>
      <div class="selos-grade">{selos}</div>
    </div>
    <div class="como-usar">
      <h3 class="rotulo">Como usar este material</h3>
      <ol class="lista-num">{lista}</ol>
    </div>
  </div>
  {rodape('Sobre este relatório')}
</section>'''


def pagina_sumario():
    def linha(i, t):
        return f'''<a class="sum-linha" href="#t{i}"><span class="sum-num">{i:02d}</span><span class="sum-corpo"><span class="sum-titulo">{e(t["titulo"])}</span><span class="sum-resumo">{e(RESUMOS[i-1])}</span></span><span class="sum-pag">{i+4:02d}</span></a>'''
    tec = ''.join(linha(i, t) for i, t in enumerate(dados.TENDENCIAS, 1) if t['frente'] == 'Tecnologia')
    bra = ''.join(linha(i, t) for i, t in enumerate(dados.TENDENCIAS, 1) if t['frente'] == 'Brasil')
    extras = [('O ponto de partida', '#partida', 4), ('Calendário 2027', '#calendario', 13), ('Seu plano para 2027 em uma página', '#plano', 14), ('Fontes', '#fontes', 15)]
    extra = ''.join(f'<a class="sum-extra" href="{h}"><span>{e(n)}</span><span class="sum-pag">{p:02d}</span></a>' for n, h, p in extras)
    return f'''<section class="pagina">
  {cabecalho(3)}
  <div class="conteudo">
    <p class="rotulo">Sumário</p>
    <h2 class="titulo-pagina">As oito tendências</h2>
    <div class="sum-grupo"><h3 class="sum-frente"><span class="chip">Tecnologia</span></h3>{tec}</div>
    <div class="sum-grupo"><h3 class="sum-frente"><span class="chip chip-claro">Brasil</span></h3>{bra}</div>
    <div class="sum-extras"><h3 class="rotulo">Também neste relatório</h3><div class="sum-extras-grade">{extra}</div></div>
  </div>
  {rodape('Sumário')}
</section>'''


def barra(valor, maximo, classe, rotulo):
    largura = valor / maximo * 100
    return f'''<div class="barra-linha"><div class="barra-trilho"><span class="barra {classe}" style="width:{largura:.2f}%"></span><span class="barra-valor" style="left:{largura:.2f}%">{rotulo}</span></div></div>'''


def pagina_partida():
    grupos = [
        ('Empresas com 10 ou mais pessoas ocupadas', 'Cetic.br, TIC Empresas', (13, '13% em 2024'), (17, '17% em 2025')),
        ('Indústrias com 100 ou mais pessoas ocupadas', 'IBGE, PINTEC Semestral', (16.9, '16,9% em 2022'), (41.9, '41,9% em 2024')),
    ]
    corpo = ''
    for nome, fonte, ant, rec in grupos:
        corpo += f'''<div class="graf-grupo"><p class="graf-nome">{e(nome)} <span class="graf-fonte">{e(fonte)}</span></p>
        {barra(ant[0], 50, 'serie-a', ant[1])}{barra(rec[0], 50, 'serie-b', rec[1])}</div>'''
    tiles = [
        ('52%', 'dos donos de pequenos negócios usaram IA nas duas semanas antes da entrevista. Nos EUA, 21%.', 'Sebrae, 17/08/2026, 7.182 entrevistas'),
        ('15% e 50%', 'das pequenas e das grandes empresas usam IA. O porte ainda faz diferença.', 'Cetic.br, TIC Empresas 2025'),
        ('80%', 'das empresas que usam IA usam soluções prontas.', 'Cetic.br, TIC Empresas 2025'),
        ('54%', 'delas contrataram fornecedores para adaptar ou desenvolver sistemas de IA.', 'Cetic.br, TIC Empresas 2025'),
    ]
    t = ''.join(f'<div class="cartao"><p class="stat{" stat-m" if len(s) > 5 else ""}">{e(s)}</p><p class="cartao-texto">{e(x)}</p><p class="fonte">{e(f)}</p></div>' for s, x, f in tiles)
    return f'''<section class="pagina" id="partida">
  {cabecalho(4)}
  <div class="conteudo">
    <p class="rotulo">O ponto de partida</p>
    <h2 class="titulo-pagina">A IA já chegou.<br>O uso organizado, ainda não.</h2>
    <p class="lead">As pesquisas mais recentes mostram a adoção de IA crescendo depressa nas empresas brasileiras, das pequenas às indústrias. Mas a maior parte desse uso ainda é de soluções prontas. O desafio de 2027 é organizar: decidir onde a IA entra, com quais dados, com quais regras e como medir o resultado.</p>
    <figure class="grafico">
      <figcaption><span class="graf-titulo">Empresas que usam IA, em %</span>
        <span class="legenda"><span class="leg"><i class="serie-a"></i>Medição anterior</span><span class="leg"><i class="serie-b"></i>Medição mais recente</span></span></figcaption>
      {corpo}
      <p class="graf-nota">Pesquisas e públicos diferentes: compare cada grupo só com ele mesmo.</p>
    </figure>
    <div class="cartoes cartoes-4">{t}</div>
    <div class="leitura">
      <h3 class="rotulo">Nossa leitura</h3>
      <p>Os números variam com a pergunta. O Sebrae mede donos que usaram alguma IA no dia a dia. O Cetic e o IBGE medem empresas que usam tecnologias de IA na operação. Juntos, mostram que o uso pessoal saiu na frente e que o uso organizado dentro da empresa ainda está começando.</p>
      <p>Para 2027, a pergunta deixa de ser “usar ou não usar” e passa a ser “como organizar”. As oito tendências a seguir mostram onde isso vai pesar.</p>
    </div>
  </div>
  {rodape('O ponto de partida')}
</section>'''


def grafico_pew(g):
    linhas = ''.join(f'''<div class="pew-linha"><p class="pew-rotulo">{e(r)}</p>{barra(v, 20, 'serie-b', f'{v}%')}</div>''' for r, v in g['linhas'])
    return f'''<figure class="cartao cartao-grafico">
      <p class="graf-titulo">{e(g["titulo"])}</p>
      {linhas}
      <p class="graf-leitura">{e(g["leitura"])}</p>
      <p class="fonte">{e(g["fonte"])}</p>
    </figure>'''


def pagina_tendencia(i, t):
    cartoes = ''
    algum_selo = any(d[3] for d in t['dados'])
    for stat, texto, fonte, status in t['dados']:
        classe = 'stat'
        if len(stat) > 9:
            classe += ' stat-p'
        elif len(stat) > 5:
            classe += ' stat-m'
        marca = selo(status) if status else ('<span class="selo selo-vazio">-</span>' if algum_selo else '')
        cartoes += f'''<div class="cartao">{marca}<p class="{classe}">{e(stat)}</p><p class="cartao-texto">{e(texto)}</p><p class="fonte">{e(fonte)}</p></div>'''
    if 'grafico' in t:
        bloco = f'<div class="cartoes cartoes-graf">{grafico_pew(t["grafico"])}{cartoes}</div>'
    else:
        bloco = f'<div class="cartoes cartoes-3">{cartoes}</div>'
    acoes = ''.join(f'<li><span class="li-num">{n}</span><span>{e(a)}</span></li>' for n, a in enumerate(t['acoes'], 1))
    blog = ''.join(f'<li><a href="{dados.BLOG}{s}">{SETA}<span class="blog-titulo">{e(nome)}</span><span class="blog-url">kafeapps.com.br/blog/{s}</span></a></li>' for nome, s in t['blog'])
    chip = 'chip' if t['frente'] == 'Tecnologia' else 'chip chip-claro'
    return f'''<section class="pagina tendencia" id="t{i}">
  {cabecalho(i + 4)}
  <div class="conteudo">
    <div class="tend-topo"><span class="tend-num">{i:02d}</span><span class="tend-meta"><span class="{chip}">{t["frente"]}</span><span class="tend-de">Tendência {i} de 8</span></span></div>
    <h2 class="tend-titulo">{e(t["titulo"])}</h2>
    <p class="tese">{e(t["tese"])}</p>
    <h3 class="rotulo">Os números</h3>
    {bloco}
    <div class="fazer">
      <h3 class="rotulo rotulo-inv">O que fazer em 2027</h3>
      <ol class="lista-num lista-inv">{acoes}</ol>
    </div>
    <div class="aprofundar"><h3 class="rotulo">Para se aprofundar no blog da Kafé</h3><ul>{blog}</ul></div>
  </div>
  {rodape(f"{i:02d}. {TITULOS_CURTOS[i-1]}")}
</section>'''


def pagina_calendario():
    linhas = ''.join(f'<tr><td class="cal-data">{e(d)}</td><td>{e(o)}</td><td>{selo(s)}</td><td class="cal-fonte">{e(f)}</td></tr>' for d, o, s, f in dados.CALENDARIO)
    return f'''<section class="pagina" id="calendario">
  {cabecalho(13)}
  <div class="conteudo">
    <p class="rotulo">Calendário</p>
    <h2 class="titulo-pagina">As datas de 2027</h2>
    <p class="lead">O que já está em norma, o que foi anunciado e o que ainda é previsão. Ponha no planejamento e revise a cada trimestre.</p>
    <table class="cal">
      <thead><tr><th>Quando</th><th>O quê</th><th>Situação</th><th>Fonte</th></tr></thead>
      <tbody>{linhas}</tbody>
    </table>
    <p class="nota">{e(dados.CALENDARIO_NOTA)}</p>
  </div>
  {rodape('Calendário 2027')}
</section>'''


def pagina_plano():
    caixa = '<span class="caixa"></span>'
    linhas = ''.join(f'''<tr><td class="pl-tend"><span class="pl-num">{i:02d}</span>{e(TITULOS_CURTOS[i-1])}</td><td>{e(p)}</td><td class="pl-campo"></td><td class="pl-campo"></td><td class="pl-status"><div class="pl-opcoes"><span>{caixa}Já fiz</span><span>{caixa}Em andamento</span><span>{caixa}Não se aplica</span></div></td></tr>''' for i, p in enumerate(PRIMEIROS_PASSOS, 1))
    fases = [
        ('Discovery', 'Inventário de IA, do sistema fiscal e dos canais de atendimento e cobrança.'),
        ('Design', 'Especificação com critérios de aceite para cada mudança.'),
        ('Develop', 'Agentes de IA trabalhando com testes e revisão humana.'),
        ('Deploy', 'Monitoramento de custo, segurança e prazos regulatórios.'),
    ]
    f = ''.join(f'<div class="fase"><p class="fase-nome">{n}</p><p>{e(d)}</p></div>' for n, d in fases)
    return f'''<section class="pagina" id="plano">
  {cabecalho(14)}
  <div class="conteudo">
    <p class="rotulo">Mãos à obra</p>
    <h2 class="titulo-pagina">Seu plano para 2027 em uma página</h2>
    <p class="lead">Imprima, reúna quem decide e preencha. Uma linha por tendência, com o primeiro passo que recomendamos.</p>
    <table class="plano">
      <thead><tr><th>Tendência</th><th>Primeiro passo</th><th>Responsável</th><th>Prazo</th><th>Situação</th></tr></thead>
      <tbody>{linhas}</tbody>
    </table>
    <div class="fases-bloco">
      <h3 class="rotulo">Organize pela Metodologia 4Ds</h3>
      <div class="fases">{f}</div>
    </div>
  </div>
  {rodape('Seu plano para 2027')}
</section>'''


def pagina_fontes():
    grupos = ''
    for cap, itens in dados.FONTES:
        lis = ''.join(f'<li><a href="{e(u)}">{e(n)}</a><span class="url">{e(u.replace("https://", "").replace("www.", ""))}</span></li>' for n, u in itens)
        grupos += f'<div class="fonte-grupo"><h3>{e(cap)}</h3><ul>{lis}</ul></div>'
    return f'''<section class="pagina" id="fontes">
  {cabecalho(15)}
  <div class="conteudo">
    <p class="rotulo">Referências</p>
    <h2 class="titulo-pagina titulo-menor">Fontes</h2>
    <p class="lead lead-p">Consultadas entre 1º e 5 de dezembro de 2026. Datas entre parênteses indicam a publicação.</p>
    <div class="fontes-colunas">{grupos}</div>
  </div>
  {rodape('Fontes')}
</section>'''


def contracapa():
    return f'''<section class="pagina contracapa">
  <div class="cc-topo"><span class="capa-wordmark">{WORDMARK}</span></div>
  <div class="cc-meio">
    <h2 class="cc-titulo">Quer transformar este relatório em um plano para a sua empresa?</h2>
    <p class="cc-texto">A gente olha a sua operação, separa o que é urgente do que pode esperar e mostra por onde começar. Sem compromisso.</p>
    <ul class="cc-contatos">
      <li><span class="cc-rot">E-mail</span><a href="mailto:comunicacao@kafeapps.com.br">comunicacao@kafeapps.com.br</a></li>
      <li><span class="cc-rot">WhatsApp</span><a href="https://wa.me/5547996196940">+55 (47) 99619-6940</a></li>
      <li><span class="cc-rot">Pré-orçamento</span><a href="{SITE}/orcamento">kafeapps.com.br/orcamento</a></li>
    </ul>
  </div>
  <div class="cc-pe">
    <div class="cc-sobre">
      <h3>Sobre a Kafé Apps</h3>
      <p>Software house de Jaraguá do Sul (SC) que cria aplicativos, plataformas, sistemas sob medida e soluções de IA para empresas de todo o Brasil desde 2021. Trabalhamos com a Metodologia 4Ds (Discovery, Design, Develop e Deploy) e com engenharia acelerada por IA, sempre com profissionais conduzindo as decisões.</p>
    </div>
    <div class="cc-ficha">
      <h3>Ficha técnica</h3>
      <p>{TITULO}. Edição de dezembro de 2026. Pesquisa e texto da Equipe Kafé Apps, com apoio de ferramentas de IA, a partir de fontes primárias consultadas entre 1º e 5 de dezembro de 2026. Material informativo: não substitui a orientação do seu contador ou advogado.</p>
      <p>© 2026 Kafé Apps LTDA. Distribuição gratuita. Ao citar, mencione a fonte.</p>
    </div>
  </div>
</section>'''


CSS = f'''
@font-face {{ font-family: 'Figtree'; src: url('file://{FIGTREE}') format('woff2'); font-weight: 300 900; }}
@font-face {{ font-family: 'Inter'; src: url('file://{INTER}') format('woff2'); font-weight: 100 900; }}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Inter', sans-serif; font-size: 9.2pt; line-height: 1.5; color: #161616; background: #fff; font-feature-settings: 'cv11', 'ss01'; }}
a {{ color: inherit; text-decoration: none; }}
ol, ul {{ list-style: none; }}
.pagina {{ width: 210mm; height: 297mm; position: relative; overflow: hidden; padding: 14mm 18mm 12mm; display: flex; flex-direction: column; break-after: page; background: #fff; }}
.pagina:last-child {{ break-after: auto; }}
.conteudo {{ flex: 1 1 auto; min-height: 0; overflow: hidden; display: flex; flex-direction: column; }}
.topo {{ display: flex; justify-content: space-between; align-items: center; padding-bottom: 3.5mm; margin-bottom: 9mm; border-bottom: 0.25mm solid #e1e1e1; font-size: 6.8pt; font-weight: 500; letter-spacing: 0.14em; text-transform: uppercase; color: #5c5c5c; }}
.marca {{ display: inline-flex; align-items: center; gap: 2.4mm; }}
.marca .k {{ width: 3.6mm; height: 3.6mm; color: #111; }}
.num-pag {{ font-family: 'Figtree'; font-weight: 600; font-size: 8pt; letter-spacing: 0.04em; color: #111; }}
.rodape {{ display: flex; justify-content: space-between; padding-top: 3.5mm; margin-top: 6mm; border-top: 0.25mm solid #e1e1e1; font-size: 6.8pt; color: #5c5c5c; }}
.rotulo {{ font-size: 6.9pt; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; color: #5c5c5c; margin-bottom: 3mm; }}
.rotulo-inv {{ color: #b9b9b9; }}
.titulo-menor {{ font-size: 19pt !important; margin-bottom: 3mm !important; }}
.titulo-pagina, .tend-titulo, .cc-titulo {{ text-wrap: balance; }}
.titulo-pagina {{ font-family: 'Figtree'; font-weight: 650; font-size: 25pt; line-height: 1.06; letter-spacing: -0.03em; color: #0d0d0d; margin-bottom: 6mm; max-width: 160mm; }}
.lead {{ font-size: 10.4pt; line-height: 1.55; color: #333; max-width: 158mm; margin-bottom: 7mm; }}
.lead-p {{ font-size: 9pt; margin-bottom: 5mm; }}
.chip {{ display: inline-block; padding: 0.9mm 2.6mm; border-radius: 10mm; background: #111; color: #fff; font-size: 6.6pt; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; }}
.chip-claro {{ background: #fff; color: #111; box-shadow: inset 0 0 0 0.3mm #111; }}

/* capa */
.capa, .contracapa {{ background: #0b0b0b; color: #fff; padding: 18mm 18mm 16mm; }}
.capa-k {{ position: absolute; right: -16mm; top: 16mm; width: 122mm; height: 122mm; color: #161616; }}
.capa-k .k {{ width: 100%; height: 100%; }}
.capa-topo, .cc-topo {{ position: relative; }}
.capa-wordmark svg {{ width: 34mm; height: auto; color: #fff; display: block; }}
.capa-meio {{ position: relative; margin-top: auto; margin-bottom: 26mm; }}
.capa-kicker {{ font-size: 9pt; font-weight: 600; letter-spacing: 0.2em; text-transform: uppercase; color: #cfcfcf; margin-bottom: 4mm; }}
.capa-ano {{ font-family: 'Figtree'; font-weight: 700; font-size: 168pt; line-height: 0.82; letter-spacing: -0.055em; margin-left: -2mm; margin-bottom: 10mm; }}
.capa-sub {{ font-family: 'Figtree'; font-weight: 500; font-size: 15pt; line-height: 1.32; letter-spacing: -0.01em; color: #e8e8e8; max-width: 140mm; }}
.capa-pe {{ position: relative; display: flex; justify-content: space-between; padding-top: 4mm; border-top: 0.25mm solid #3a3a3a; font-size: 8pt; letter-spacing: 0.08em; text-transform: uppercase; color: #c4c4c4; }}

/* sobre */
.sobre-texto p {{ font-size: 10.2pt; line-height: 1.6; color: #2b2b2b; margin-bottom: 4mm; max-width: 160mm; }}
.bloco-cinza {{ background: #f3f3f3; border-radius: 4mm; padding: 7mm; margin-top: 4mm; }}
.bloco-lead {{ font-size: 9pt; color: #3a3a3a; margin-bottom: 5mm; }}
.selos-grade {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5mm 8mm; }}
.selo-item p {{ font-size: 8.6pt; color: #333; margin-top: 2mm; }}
.selo {{ display: inline-block; padding: 0.6mm 2.2mm; border-radius: 1.2mm; font-size: 6.6pt; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; white-space: nowrap; }}
.selo-norma {{ background: #111; color: #fff; }}
.selo-anunciado {{ background: #fff; color: #111; box-shadow: inset 0 0 0 0.3mm #111; }}
.selo-previsao {{ background: #e3e3e3; color: #111; }}
.selo-vazio {{ visibility: hidden; }}
.selo-tramitacao {{ background: #fff; color: #111; outline: 0.3mm dashed #111; outline-offset: -0.3mm; }}
.como-usar {{ margin-top: 8mm; }}
.lista-num li {{ display: flex; gap: 3.5mm; align-items: baseline; font-size: 9.4pt; color: #222; margin-bottom: 2.6mm; }}
.li-num {{ flex: none; display: inline-grid; place-items: center; width: 5.4mm; height: 5.4mm; border-radius: 50%; background: #111; color: #fff; font-family: 'Figtree'; font-weight: 700; font-size: 7.4pt; transform: translateY(0.4mm); }}

/* sumário */
.sum-grupo {{ margin-bottom: 5mm; }}
.sum-frente {{ margin-bottom: 2mm; }}
.sum-linha {{ display: grid; grid-template-columns: 14mm 1fr 10mm; align-items: start; gap: 3mm; padding: 2.7mm 0; border-bottom: 0.25mm solid #e4e4e4; }}
.sum-num {{ font-family: 'Figtree'; font-weight: 700; font-size: 19pt; line-height: 1; letter-spacing: -0.03em; color: #111; }}
.sum-corpo {{ display: grid; gap: 1mm; }}
.sum-titulo {{ font-family: 'Figtree'; font-weight: 650; font-size: 12pt; line-height: 1.2; letter-spacing: -0.01em; color: #0d0d0d; }}
.sum-resumo {{ font-size: 8.8pt; color: #4a4a4a; }}
.sum-pag {{ font-family: 'Figtree'; font-weight: 600; font-size: 9pt; color: #111; text-align: right; }}
.sum-extras {{ margin-top: auto; background: #f3f3f3; border-radius: 4mm; padding: 5.5mm 7mm 3.5mm; }}
.sum-extras-grade {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0 10mm; }}
.sum-extra {{ display: flex; justify-content: space-between; padding: 2.2mm 0; border-bottom: 0.25mm solid #dcdcdc; font-size: 9.4pt; font-weight: 500; }}
.sum-extra:nth-last-child(-n+2) {{ border-bottom: 0; }}

/* gráficos */
.grafico {{ border: 0.25mm solid #dedede; border-radius: 4mm; padding: 5mm 7mm 4.4mm; margin-bottom: 5mm; }}
.grafico figcaption {{ display: flex; justify-content: space-between; align-items: baseline; gap: 6mm; margin-bottom: 5mm; }}
.graf-titulo {{ font-family: 'Figtree'; font-weight: 650; font-size: 11pt; color: #0d0d0d; }}
.legenda {{ display: flex; gap: 5mm; font-size: 7.8pt; color: #333; }}
.leg {{ display: inline-flex; align-items: center; gap: 1.6mm; }}
.leg i {{ display: inline-block; width: 3mm; height: 3mm; border-radius: 0.6mm; }}
.serie-a {{ background: #858585; }}
.serie-b {{ background: #111; }}
.graf-grupo {{ margin-bottom: 3.6mm; }}
.graf-nome {{ font-size: 8.8pt; font-weight: 600; color: #1a1a1a; margin-bottom: 1.6mm; }}
.graf-fonte {{ font-weight: 400; color: #5c5c5c; margin-left: 1.5mm; }}
.barra-linha {{ margin-bottom: 1.4mm; }}
.barra-trilho {{ position: relative; height: 4.4mm; margin-right: 24mm; }}
.barra {{ position: absolute; left: 0; top: 0; height: 100%; border-radius: 0 1.1mm 1.1mm 0; }}
.barra-valor {{ position: absolute; top: 50%; transform: translateY(-50%); padding-left: 2mm; white-space: nowrap; font-size: 8.4pt; font-weight: 600; color: #1a1a1a; }}
.graf-nota {{ font-size: 7.6pt; color: #5c5c5c; margin-top: 1mm; }}

/* cartões */
.cartoes {{ display: grid; gap: 4mm; margin-bottom: 7mm; }}
.cartoes-3 {{ grid-template-columns: repeat(3, 1fr); }}
.cartoes-4 {{ grid-template-columns: repeat(4, 1fr); margin-bottom: 5mm; }}
.cartoes-4 .stat {{ font-size: 22pt; }}
.cartoes-4 .stat-m {{ font-size: 17pt; }}
.cartoes-graf {{ grid-template-columns: 1.3fr 1fr; }}
.cartoes-graf .cartao-grafico {{ grid-row: span 2; }}
.cartao {{ border: 0.25mm solid #dedede; border-radius: 3.5mm; padding: 5mm 4.6mm 4.4mm; display: flex; flex-direction: column; align-items: flex-start; }}
.cartao .selo {{ margin-bottom: 2.6mm; }}
.stat {{ font-family: 'Figtree'; font-weight: 700; font-size: 25pt; line-height: 1; letter-spacing: -0.035em; color: #0d0d0d; margin-bottom: 2.4mm; }}
.stat-m {{ font-size: 19pt; }}
.stat-p {{ font-size: 15.5pt; }}
.cartao-texto {{ font-size: 8.5pt; line-height: 1.45; color: #2b2b2b; margin-bottom: 2.6mm; }}
.fonte {{ margin-top: auto; font-size: 7pt; line-height: 1.4; color: #5c5c5c; }}
.cartao-grafico .graf-titulo {{ font-size: 9.6pt; margin-bottom: 4mm; line-height: 1.3; }}
.cartao-grafico .barra-trilho {{ margin-right: 10mm; height: 5mm; }}
.pew-linha {{ width: 100%; margin-bottom: 3mm; }}
.pew-rotulo {{ font-size: 8.2pt; color: #2b2b2b; margin-bottom: 1.2mm; }}
.cartao-grafico .fonte {{ margin-top: auto; padding-top: 2mm; }}
.graf-leitura {{ font-size: 8.5pt; line-height: 1.45; color: #2b2b2b; margin-top: 1.5mm; }}
.leitura {{ background: #0d0d0d; color: #f1f1f1; border-radius: 4mm; padding: 6.5mm 7mm; }}
.leitura .rotulo {{ color: #b9b9b9; }}
.leitura p {{ font-size: 9.4pt; line-height: 1.55; margin-bottom: 2.5mm; }}
.leitura p:last-child {{ margin-bottom: 0; }}

/* tendência */
.tend-topo {{ display: flex; align-items: flex-end; gap: 5mm; margin-bottom: 5mm; }}
.tend-num {{ font-family: 'Figtree'; font-weight: 700; font-size: 58pt; line-height: 0.78; letter-spacing: -0.05em; color: #0d0d0d; }}
.tend-meta {{ display: flex; flex-direction: column; gap: 1.6mm; align-items: flex-start; padding-bottom: 0.4mm; }}
.tend-de {{ font-size: 7.4pt; color: #5c5c5c; letter-spacing: 0.04em; }}
.tend-titulo {{ font-family: 'Figtree'; font-weight: 650; font-size: 23pt; line-height: 1.08; letter-spacing: -0.03em; color: #0d0d0d; margin-bottom: 5mm; max-width: 165mm; }}
.tese {{ font-size: 10pt; line-height: 1.58; color: #2b2b2b; margin-bottom: 7mm; max-width: 168mm; }}
.fazer {{ background: #0d0d0d; color: #f1f1f1; border-radius: 4mm; padding: 6.5mm 7mm 4.5mm; margin-bottom: 6mm; }}
.lista-inv {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0 8mm; }}
.lista-inv li {{ color: #f1f1f1; font-size: 9pt; line-height: 1.45; margin-bottom: 3mm; }}
.lista-inv .li-num {{ background: #fff; color: #0d0d0d; }}
.aprofundar {{ margin-top: auto; }}
.aprofundar ul {{ display: grid; grid-template-columns: 1fr; gap: 1.6mm; }}
.aprofundar a {{ display: flex; align-items: baseline; gap: 2mm; font-size: 9pt; }}
.seta {{ width: 3.4mm; height: 3.4mm; flex: none; transform: translateY(0.55mm); color: #111; }}
.blog-titulo {{ font-weight: 600; color: #111; }}
.blog-url {{ color: #5c5c5c; font-size: 7.8pt; }}

/* calendário */
table {{ width: 100%; border-collapse: collapse; }}
th {{ text-align: left; font-size: 6.8pt; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: #5c5c5c; padding: 0 2.5mm 2.4mm 0; border-bottom: 0.4mm solid #111; }}
.cal td {{ padding: 1.7mm 2.5mm 1.7mm 0; border-bottom: 0.25mm solid #e1e1e1; font-size: 8.3pt; line-height: 1.35; vertical-align: top; color: #222; }}
.cal td:nth-child(3) {{ white-space: nowrap; }}
.cal th:nth-child(1) {{ width: 35mm; }}
.cal th:nth-child(3) {{ width: 28mm; }}
.cal th:nth-child(4) {{ width: 36mm; }}
.cal-data {{ font-family: 'Figtree'; font-weight: 650; font-size: 9pt !important; white-space: nowrap; color: #0d0d0d !important; }}
.cal-fonte {{ color: #5c5c5c !important; font-size: 7.6pt !important; }}
.nota {{ font-size: 7.6pt; color: #5c5c5c; margin-top: 3.5mm; line-height: 1.45; }}

/* plano */
.plano td {{ padding: 2.3mm 2.5mm 2.3mm 0; border-bottom: 0.25mm solid #d6d6d6; font-size: 8.4pt; line-height: 1.38; vertical-align: top; color: #222; }}
.plano th:nth-child(1) {{ width: 36mm; }}
.plano th:nth-child(3) {{ width: 23mm; }}
.plano th:nth-child(4) {{ width: 15mm; }}
.plano th:nth-child(5) {{ width: 31mm; }}
.pl-tend {{ font-weight: 600; color: #0d0d0d !important; }}
.pl-num {{ display: block; font-family: 'Figtree'; font-weight: 700; font-size: 10pt; margin-bottom: 0.6mm; }}
.pl-campo {{ border-left: 0.25mm dotted #bdbdbd; }}
.pl-opcoes {{ display: grid; gap: 1mm; }}
.pl-status {{ font-size: 7.4pt !important; padding-left: 2.5mm !important; border-left: 0.25mm dotted #bdbdbd; }}
.pl-opcoes span {{ display: flex; align-items: center; gap: 1.6mm; white-space: nowrap; }}
.caixa {{ display: inline-block !important; width: 2.8mm; height: 2.8mm; border: 0.3mm solid #111; border-radius: 0.5mm; }}
.fases-bloco {{ margin-top: auto; background: #f3f3f3; border-radius: 4mm; padding: 6mm 7mm; }}
.fases {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 5mm; }}
.fase-nome {{ font-family: 'Figtree'; font-weight: 700; font-size: 11pt; margin-bottom: 1.2mm; color: #0d0d0d; }}
.fase p:last-child {{ font-size: 8pt; color: #333; line-height: 1.45; }}

/* fontes */
.fontes-colunas {{ column-count: 2; column-gap: 8mm; }}
.fonte-grupo {{ margin-bottom: 3.2mm; }}
.fonte-grupo h3 {{ break-after: avoid; font-family: 'Figtree'; font-weight: 700; font-size: 8.6pt; color: #0d0d0d; margin-bottom: 1.4mm; padding-bottom: 1mm; border-bottom: 0.25mm solid #e1e1e1; }}
.fonte-grupo li {{ margin-bottom: 1.4mm; break-inside: avoid; }}
.fonte-grupo a {{ display: block; font-size: 7.3pt; line-height: 1.34; color: #1a1a1a; font-weight: 500; }}
.url {{ display: block; font-size: 6.1pt; line-height: 1.3; color: #5c5c5c; word-break: break-all; }}

/* contracapa */
.contracapa {{ display: flex; flex-direction: column; }}
.cc-meio {{ position: relative; margin-top: 52mm; }}
.cc-titulo {{ font-family: 'Figtree'; font-weight: 650; font-size: 30pt; line-height: 1.06; letter-spacing: -0.03em; max-width: 150mm; margin-bottom: 6mm; }}
.cc-texto {{ font-size: 11pt; line-height: 1.55; color: #d6d6d6; max-width: 135mm; margin-bottom: 9mm; }}
.cc-contatos li {{ display: flex; align-items: baseline; gap: 6mm; padding: 3.4mm 0; border-top: 0.25mm solid #333; font-size: 12pt; font-weight: 500; max-width: 150mm; }}
.cc-contatos li:last-child {{ border-bottom: 0.25mm solid #333; }}
.cc-rot {{ width: 32mm; flex: none; font-size: 7pt; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; color: #a8a8a8; }}
.cc-pe {{ position: relative; margin-top: auto; display: grid; grid-template-columns: 1fr 1fr; gap: 10mm; padding-top: 6mm; border-top: 0.25mm solid #333; }}
.cc-pe h3 {{ font-size: 6.9pt; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; color: #a8a8a8; margin-bottom: 2.4mm; }}
.cc-pe p {{ font-size: 7.8pt; line-height: 1.5; color: #cfcfcf; margin-bottom: 2mm; }}
'''


def montar():
    paginas = [capa(), pagina_sobre(), pagina_sumario(), pagina_partida()]
    paginas += [pagina_tendencia(i, t) for i, t in enumerate(dados.TENDENCIAS, 1)]
    paginas += [pagina_calendario(), pagina_plano(), pagina_fontes(), contracapa()]
    assert len(paginas) == TOTAL_PAGINAS, len(paginas)
    doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{TITULO}</title>
<meta name="author" content="Kafé Apps"><meta name="description" content="Oito tendências de tecnologia e do calendário brasileiro para 2027, com dados, datas e o que fazer com cada uma.">
<style>{CSS}</style></head><body>{''.join(paginas)}</body></html>'''
    for ch in ('\u2014', '\u2013'):
        assert ch not in doc, f'travessão encontrado: {ch!r}'
    (AQUI / 'relatorio.html').write_text(doc)
    print('html ok', len(doc))


if __name__ == '__main__':
    montar()
