"""Gera o whitepaper "Estratégia de IA para empresas: guia prático para 2027" (A4)."""
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / 'relatorio'))
import gerar as R  # noqa: E402  (base visual do relatório de tendências)

e = R.e
K = R.K
SETA = R.SETA
SITE = R.SITE
TITULO = 'Estratégia de IA para empresas'
TOTAL = 22


def topo(n):
    return f'<header class="topo"><span class="marca">{K}<span>{TITULO} · Guia 2027</span></span><span class="num-pag">{n:02d}</span></header>'


def pe(secao):
    return f'<footer class="rodape"><span>{e(secao)}</span><a href="{SITE}">kafeapps.com.br</a></footer>'


def pagina(n, secao, miolo, ident=''):
    i = f' id="{ident}"' if ident else ''
    return f'<section class="pagina"{i}>{topo(n)}<div class="conteudo">{miolo}</div>{pe(secao)}</section>'


def abertura(num, titulo, resposta, sai):
    return f'''<div class="tend-topo"><span class="tend-num">{num}</span><span class="tend-meta"><span class="chip">Decisão {num} de 7</span><span class="tend-de">{e(sai[0])}</span></span></div>
<h2 class="tend-titulo">{e(titulo)}</h2>
<div class="resposta"><p class="rotulo">Resposta curta</p><p class="resposta-texto">{e(resposta)}</p></div>
<p class="sai"><strong>Você sai daqui com:</strong> {e(sai[1])}</p>'''


def pontos(titulo, itens):
    lis = ''.join(f'<li>{e(i)}</li>' for i in itens)
    return f'<div class="pontos"><h3 class="rotulo">{e(titulo)}</h3><ul>{lis}</ul></div>'


def cartoes(itens, colunas=3):
    out = ''
    for stat, texto, fonte in itens:
        classe = 'stat'
        if len(stat) > 9:
            classe += ' stat-p'
        elif len(stat) > 5:
            classe += ' stat-m'
        out += f'<div class="cartao"><p class="{classe}">{e(stat)}</p><p class="cartao-texto">{e(texto)}</p><p class="fonte">{e(fonte)}</p></div>'
    return f'<h3 class="rotulo">Os números</h3><div class="cartoes cartoes-{colunas}">{out}</div>'


def ficha(titulo, cabecalhos, larguras, exemplos=(), vazias=4, nota='', classe=''):
    ths = ''.join(f'<th style="width:{w}">{e(h)}</th>' if w else f'<th>{e(h)}</th>' for h, w in zip(cabecalhos, larguras))
    linhas = ''
    for ex in exemplos:
        tds = ''.join(f'<td>{e(c)}</td>' for c in ex)
        linhas += f'<tr class="exemplo">{tds}</tr>'
    for _ in range(vazias):
        linhas += '<tr class="vazia">' + '<td></td>' * len(cabecalhos) + '</tr>'
    n = f'<p class="nota">{e(nota)}</p>' if nota else ''
    t = f'<h3 class="ficha-titulo">{e(titulo)}</h3>' if titulo else ''
    return f'{t}<table class="ficha {classe}"><thead><tr>{ths}</tr></thead><tbody>{linhas}</tbody></table>{n}'


def caixa_escura(titulo, html_interno):
    return f'<div class="leitura"><h3 class="rotulo">{e(titulo)}</h3>{html_interno}</div>'


def lista_num(itens, inv=False):
    lis = ''.join(f'<li><span class="li-num">{n}</span><span>{e(a)}</span></li>' for n, a in enumerate(itens, 1))
    return f'<ol class="lista-num{" lista-inv lista-1col" if inv else ""}">{lis}</ol>'


# ---------------------------------------------------------------- páginas

def capa():
    return f'''<section class="pagina capa">
  <div class="capa-k">{K}</div>
  <div class="capa-topo"><span class="capa-wordmark">{R.WORDMARK}</span></div>
  <div class="capa-meio">
    <p class="capa-kicker">Guia prático para 2027</p>
    <h1 class="wp-titulo">Estratégia de IA para empresas</h1>
    <p class="capa-sub">Sete decisões que o dono do negócio precisa tomar antes de investir em IA, com quadros para preencher e dados do Brasil.</p>
  </div>
  <div class="capa-pe"><span>Dezembro de 2026</span><span>kafeapps.com.br</span></div>
</section>'''


GUIA = [
    ('Por onde eu começo?', 'Decisão 1', 5),
    ('Compro uma ferramenta pronta ou desenvolvo?', 'Decisão 2', 7),
    ('Quanto vai custar e quando se paga?', 'Decisão 3', 9),
    ('Como sei se a IA está acertando?', 'Decisão 4', 11),
    ('Posso ter problema com a LGPD?', 'Decisão 5', 13),
    ('A minha equipe vai aceitar?', 'Decisão 6', 15),
    ('Como escolho um fornecedor?', 'Decisão 7', 16),
    ('Quero um plano pronto para começar.', 'Plano de 90 dias', 17),
]


def p_sobre():
    linhas = ''.join(f'<tr><td>{e(q)}</td><td class="guia-ir">{e(d)}</td><td class="guia-pag">p. {p}</td></tr>' for q, d, p in GUIA)
    return pagina(2, 'Sobre este material', f'''
<p class="rotulo">Antes de começar</p>
<h2 class="titulo-pagina">Sobre este material</h2>
<div class="sobre-texto">
<p>Este guia é para quem decide onde a empresa vai investir: donos, sócios e gestores de pequenas e médias empresas, indústrias e startups. Ele não exige conhecimento técnico.</p>
<p>O conteúdo está organizado em sete decisões. Cada uma começa com a pergunta e uma resposta curta, traz os números que sustentam o raciocínio e termina com um quadro para preencher com a sua equipe. As decisões podem ser lidas em qualquer ordem.</p>
<p>Os números vêm de fontes públicas, a maioria primárias, sempre com data. Pesquisas diferentes medem públicos diferentes, e avisamos quando isso importa. A pesquisa foi concluída em 5 de dezembro de 2026, e a lista completa de fontes está na página 21.</p>
</div>
<div class="bloco-cinza">
<h3 class="rotulo">Como usar: se a sua dúvida é...</h3>
<table class="guia"><tbody>{linhas}</tbody></table>
</div>''')


def p_sumario():
    decisoes = [
        ('Onde a IA paga a conta?', 5), ('Assinar, conectar ou construir?', 7), ('Quanto vai custar e como provar o retorno?', 9),
        ('Como testar antes de confiar?', 11), ('Que riscos aceitar?', 13), ('Como levar a equipe junto?', 15), ('Com quem fazer?', 16),
    ]
    linhas = ''.join(f'<a class="sum-linha" href="#d{i}"><span class="sum-num">{i:02d}</span><span class="sum-corpo"><span class="sum-titulo">{e(t)}</span></span><span class="sum-pag">{p:02d}</span></a>' for i, (t, p) in enumerate(decisoes, 1))
    extras = [('O ponto de partida', '#partida', 4), ('Plano de 90 dias', '#plano', 17), ('Modelo de política de uso de IA', '#politica', 19), ('Glossário', '#glossario', 20), ('Fontes', '#fontes', 21), ('Próximo passo', '#proximo', 22)]
    ex = ''.join(f'<a class="sum-extra" href="{h}"><span>{e(n)}</span><span class="sum-pag">{p:02d}</span></a>' for n, h, p in extras)
    return pagina(3, 'Sumário', f'''
<p class="rotulo">Sumário</p>
<h2 class="titulo-pagina">Sete decisões</h2>
<div class="sum-grupo">{linhas}</div>
<div class="sum-extras"><h3 class="rotulo">Também neste guia</h3><div class="sum-extras-grade">{ex}</div></div>''')


def p_partida():
    barras = [
        ('Donos de pequenos negócios que usaram alguma IA nas duas semanas anteriores à entrevista', 'Sebrae, 2026', 52, '52%'),
        ('Indústrias com 100 ou mais pessoas que usaram IA em alguma área do negócio', 'IBGE, PINTEC, dado de 2024', 41.9, '41,9%'),
        ('Empresas com 10 ou mais pessoas que usam tecnologias de IA', 'Cetic.br, TIC Empresas, dado de 2025', 17, '17%'),
    ]
    corpo = ''.join(f'<div class="graf-grupo"><p class="graf-nome">{e(n)} <span class="graf-fonte">{e(f)}</span></p>{R.barra(v, 60, "serie-b", r)}</div>' for n, f, v, r in barras)
    return pagina(4, 'O ponto de partida', f'''
<p class="rotulo">O ponto de partida</p>
<h2 class="titulo-pagina">Todo mundo já usa IA? Depende de quem responde.</h2>
<p class="lead">Os números sobre IA nas empresas brasileiras variam muito, e não é erro: cada pesquisa mede um público e uma pergunta diferentes. Antes de decidir, vale saber o que cada número quer dizer.</p>
<figure class="grafico">
  <figcaption><span class="graf-titulo">Uso de IA segundo três pesquisas, em %</span></figcaption>
  {corpo}
  <p class="graf-nota">Públicos e perguntas diferentes: as barras não se comparam entre si.</p>
</figure>
<div class="cartoes cartoes-4">
  <div class="cartao"><p class="stat">68%</p><p class="cartao-texto">das empresas que usam IA a aplicam para automatizar processos e fluxos de trabalho.</p><p class="fonte">Cetic.br, TIC Empresas 2025</p></div>
  <div class="cartao"><p class="stat">80%</p><p class="cartao-texto">das empresas que usam IA escolheram soluções prontas.</p><p class="fonte">Cetic.br, TIC Empresas 2025</p></div>
  <div class="cartao"><p class="stat">60%</p><p class="cartao-texto">dos donos de pequenos negócios pretendem adotar ou ampliar o uso no próximo semestre.</p><p class="fonte">Sebrae, 17/08/2026</p></div>
  <div class="cartao"><p class="stat">46%</p><p class="cartao-texto">dos pequenos negócios precisaram criar novos fluxos de trabalho para usar IA.</p><p class="fonte">Sebrae, 17/08/2026</p></div>
</div>
{caixa_escura('O que isso quer dizer para você', '<p>Experimentar uma ferramenta não é o mesmo que ter um processo funcionando com IA. A maior parte das empresas ainda está experimentando, e a diferença em 2027 vai estar em quem organizar o uso: escolher as tarefas certas, medir antes e depois, testar e definir regras. É disso que tratam as sete decisões a seguir.</p>')}
''', 'partida')


def p_d1a():
    return pagina(5, 'Decisão 1. Onde a IA paga a conta?', abertura(
        '1', 'Onde a IA paga a conta?',
        'Na tarefa que se repete muito, custa caro quando é feita à mão e envolve texto, documentos ou exceções. Se você consegue escrever a regra inteira, uma automação comum resolve melhor e mais barato.',
        ('Escolha das tarefas', 'uma lista de uma a três tarefas candidatas, ordenadas pelo dinheiro que consomem hoje.'),
    ) + pontos('O que considerar', [
        'Comece pela conta da tarefa, e não pela ferramenta: quantas vezes ela acontece por mês, quanto tempo leva e quanto custa um erro.',
        'IA é boa com texto livre, documentos, exceções e julgamento. Regra clara e fixa pede automação comum, que é mais barata e previsível.',
        'Tarefas de bastidor, como financeiro, compras, documentos e atendimento, costumam pagar antes das tarefas de vitrine.',
        'Decisões sobre pessoas, como crédito, contratação e saúde, não devem ser o primeiro projeto. Quando vierem, precisam de revisão humana.',
        'Sem a medida de hoje, não há como provar o ganho amanhã. Se a tarefa não tem indicador, meça por duas semanas antes de decidir.',
    ]) + cartoes([
        ('68%', 'das empresas que usam IA a aplicam para automatizar processos e fluxos de trabalho, o uso mais comum.', 'Cetic.br, TIC Empresas 2025'),
        ('28%', 'dos pequenos negócios que usam IA têm como uso principal melhorar tarefas que a equipe já faz.', 'Sebrae, 17/08/2026'),
        ('3 sinais', 'de que vale usar um agente de IA: decisões que pedem julgamento, regras difíceis de manter e dados não estruturados. Fora disso, uma automação comum pode bastar.', 'OpenAI, guia prático para construir agentes, 2025'),
    ]), 'd1')


def p_d1b():
    parte1 = ficha('Parte 1: a conta da tarefa', ['Tarefa', 'Vezes por mês (A)', 'Minutos por vez (B)', 'Custo da hora (C)', 'Custo mensal (A × B ÷ 60 × C)', 'Tem indicador medido?'],
                   ['', '20mm', '20mm', '20mm', '28mm', '20mm'],
                   [('Exemplo: conferir notas de fornecedores contra os pedidos de compra', '1.500', '6', 'R$ 45', 'R$ 6.750', 'Sim')], vazias=3)
    parte2 = ficha('Parte 2: os filtros', ['Tarefa', 'Dá para escrever a regra inteira?', 'Decide sobre pessoas?', 'Envolve dados pessoais?', 'Dados digitais e acessíveis?', 'Dono do processo com tempo?', 'Custo de um erro (1 a 3)'],
                   ['', '18mm', '17mm', '17mm', '18mm', '18mm', '17mm'],
                   [('Exemplo: conferir notas de fornecedores', 'Não', 'Não', 'Não', 'Sim', 'Sim', '2')], vazias=3,
                   nota='Custo de um erro: 1 = rascunho interno, fácil de corrigir; 2 = retrabalho; 3 = perda de dinheiro, de cliente ou dano a uma pessoa.')
    filtros = lista_num([
        'Dá para escrever a regra inteira? Vai para automação comum, sem IA.',
        'Decide sobre pessoas? Fica para depois, e só com revisão humana.',
        'Não tem indicador? Meça por duas semanas antes de seguir.',
        'Dados fora do digital ou ninguém responsável pelo processo? Resolva isso primeiro.',
        'Das tarefas que sobraram, ordene pelo custo mensal. Para começar, prefira as de custo de erro 1 ou 2.',
    ], inv=True)
    return pagina(6, 'Decisão 1. Onde a IA paga a conta?', f'''
<p class="rotulo">Decisão 1 · Para preencher</p>
<h2 class="titulo-pagina titulo-medio">Placar de tarefas</h2>
<p class="lead lead-p">Liste as tarefas que mais tomam tempo da equipe. Preencha a conta, aplique os filtros e fique com as de maior custo mensal que passarem por eles.</p>
{parte1}{parte2}
{caixa_escura('Como aplicar os filtros, nesta ordem', filtros)}''')


def p_d2a():
    caminhos = [
        ('Assinar', 'Ferramenta pronta, usada como vem.', 'Assistente de escrita, transcrição de reuniões, resumo de documentos.', 'Começa em dias. Custo por usuário. O fornecedor mantém.'),
        ('Conectar', 'Ferramenta pronta ligada aos documentos e sistemas da empresa.', 'Assistente que consulta o seu catálogo, os seus contratos ou a sua base de atendimento.', 'Começa em semanas. Custo de integração e de uso. Manutenção dividida.'),
        ('Construir', 'IA dentro do seu sistema ou produto, seguindo as regras do negócio.', 'Agente que lê pedidos, confere estoque e prepara a proposta para aprovação.', 'Começa em semanas ou meses. Investimento inicial e custo de uso.'),
    ]
    cards = ''.join(f'<div class="caminho"><p class="caminho-nome">{n}</p><p class="caminho-def">{e(d)}</p><p class="caminho-ex"><strong>Exemplo:</strong> {e(x)}</p><p class="fonte">{e(c)}</p></div>' for n, d, x, c in caminhos)
    arvore = [
        ('A tarefa é igual em qualquer empresa?', 'Sim: assine.', 'Não: siga para a pergunta 2.'),
        ('A IA precisa ler ou gravar dados nos seus sistemas?', 'Sim: siga para a pergunta 3.', 'Não: assine.'),
        ('Há regra de negócio, limite de valor ou diferencial competitivo em jogo?', 'Sim: construa.', 'Não: conecte.'),
        ('Envolve dados pessoais?', 'Sim: em qualquer caminho, exija conta empresarial e contrato que proíba treinar modelos com os seus dados.', ''),
        ('O volume de uso paga a manutenção?', 'Não: volte para assinar ou conectar.', ''),
    ]
    arv = ''.join(f'<div class="arv-linha"><span class="arv-num">{i}</span><p class="arv-perg">{e(q)}</p><p class="arv-resp">{e(s)}{"<br>" + e(n) if n else ""}</p></div>' for i, (q, s, n) in enumerate(arvore, 1))
    return pagina(7, 'Decisão 2. Assinar, conectar ou construir?', abertura(
        '2', 'Assinar, conectar ou construir?',
        'Comece pelo caminho mais simples que resolve. Assine quando a tarefa é igual em qualquer empresa, conecte quando a IA precisa dos seus documentos e sistemas, e construa quando há regra de negócio, volume ou diferencial em jogo.',
        ('Caminho de cada tarefa', 'o caminho escolhido para cada tarefa candidata e a lista do que exigir em cada um.'),
    ) + f'''<h3 class="rotulo">Os três caminhos</h3><div class="caminhos">{cards}</div>
<h3 class="rotulo">Cinco perguntas para escolher</h3><div class="arvore">{arv}</div>''', 'd2')


def p_d2b():
    linhas = [
        ('Tempo para começar', 'Dias', 'Semanas', 'Semanas a meses'),
        ('Custo inicial', 'Baixo', 'Médio', 'Médio a alto'),
        ('Custo mensal', 'Por usuário', 'Por usuário e por uso', 'Por uso, mais manutenção'),
        ('Quem mantém', 'O fornecedor da ferramenta', 'Dividido entre você e o fornecedor', 'A sua equipe ou o seu fornecedor de software'),
        ('Risco de ficar preso', 'Alto, se os dados ficarem só na ferramenta', 'Médio', 'Baixo, se o código e os testes forem seus'),
        ('O que exigir', 'Conta empresarial e exportação dos dados', 'Permissões mínimas nas integrações e registro de acessos', 'Código, testes e configurações no nome da empresa, e arquitetura que permita trocar de modelo'),
    ]
    trs = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in linhas)
    return pagina(8, 'Decisão 2. Assinar, conectar ou construir?', f'''
<p class="rotulo">Decisão 2 · Comparação</p>
<h2 class="titulo-pagina titulo-medio">Os três caminhos lado a lado</h2>
<table class="comparar"><thead><tr><th></th><th>Assinar</th><th>Conectar</th><th>Construir</th></tr></thead><tbody>{trs}</tbody></table>
''' + cartoes([
        ('80%', 'das empresas que usam IA escolheram soluções prontas, e 54% contrataram fornecedores para adaptar ou desenvolver sistemas de IA.', 'Cetic.br, TIC Empresas 2025'),
        ('67% x 33%', 'Projetos com parceiros externos chegaram à implantação em cerca de 67% dos casos, contra 33% dos feitos só dentro de casa. O próprio estudo, preliminar, avisa que isso pode refletir a maturidade das empresas.', 'MIT NANDA, The GenAI Divide, 2025'),
        ('Simples', 'Encontre a solução mais simples possível e só aumente a complexidade quando for preciso. Agentes trocam tempo de resposta e custo por desempenho.', 'Anthropic, Building effective agents, 19/12/2024'),
    ]) + caixa_escura('Em qualquer caminho', '<p>Combine desde o início que os dados, os testes, as instruções e as configurações dos agentes pertencem à sua empresa. É isso que permite trocar de ferramenta, de modelo ou de fornecedor sem começar do zero.</p>'))


def p_d3a():
    alavancas = lista_num([
        'Modelo certo para cada tarefa: teste no menor antes de usar o maior.',
        'Cache: instruções e documentos repetidos custam menos quando são reaproveitados.',
        'Lote: o que não precisa de resposta imediata pode custar a metade.',
        'Menos texto: envie ao modelo só o que a tarefa precisa.',
        'Teto rígido de gasto: um alerta avisa, mas não bloqueia nada.',
    ], inv=True)
    return pagina(9, 'Decisão 3. Quanto vai custar?', abertura(
        '3', 'Quanto vai custar e como provar o retorno?',
        'A conta da IA cresce com o uso, e não com o projeto. Antes de construir, estime o custo por resultado bem-sucedido e compare com o custo atual da tarefa. Se não fecha no papel, não vai fechar no dia a dia.',
        ('Conta do retorno', 'a conta do retorno preenchida e um teto de gasto definido.'),
    ) + pontos('O que entra na conta', [
        'Uso do modelo: a cobrança é por tokens, os pedaços de texto que o modelo lê e escreve. Texto gerado costuma custar mais que texto lido, o raciocínio do modelo também é cobrado e ferramentas como busca na web são cobradas à parte.',
        'Custos fora da fatura da IA: hospedagem, integrações, revisão humana, manutenção e monitoramento.',
        'Acerto real: se a IA acerta 9 em cada 10 vezes, a décima volta para a equipe, e esse trabalho entra no custo.',
    ]) + caixa_escura('Cinco alavancas que baixam a conta', alavancas) + cartoes([
        ('25%', 'das iniciativas de IA entregaram o retorno esperado, segundo 2.000 CEOs ouvidos.', 'IBM, CEO Study, 06/05/2025'),
        ('50%', 'de desconto no processamento em lote, para tarefas que podem esperar.', 'OpenAI, documentação da Batch API'),
        ('78,6%', 'das indústrias citam os altos custos como dificuldade para adotar tecnologias digitais avançadas.', 'IBGE, PINTEC Semestral 2024'),
    ]), 'd3')


def p_d3b():
    linhas = [
        ('A', 'Execuções por mês', '', '1.500'),
        ('B', 'Custo atual por execução', 'minutos ÷ 60 × custo da hora', 'R$ 4,50'),
        ('C', 'Custo atual por mês', 'A × B', 'R$ 6.750'),
        ('D', 'Custo mensal com IA', 'uso da IA + hospedagem + revisão humana + manutenção', 'R$ 1.900'),
        ('E', 'Taxa de acerto medida no teste', 'veja a Decisão 4', '90%'),
        ('F', 'Custo por resultado bem-sucedido', 'D ÷ (A × E)', 'R$ 1,41'),
        ('G', 'Economia mensal', '(A × E × B) - D', 'R$ 4.175'),
        ('H', 'Investimento inicial', 'desenvolvimento, integração e testes', 'R$ 25.000'),
        ('I', 'Meses para pagar', 'H ÷ G', '6 meses'),
    ]
    trs = ''.join(f'<tr><td class="conta-letra">{a}</td><td><strong>{e(b)}</strong>{"<span class=conta-form>" + e(c) + "</span>" if c else ""}</td><td class="conta-ex">{e(d)}</td><td class="conta-sua"></td></tr>' for a, b, c, d in linhas)
    return pagina(10, 'Decisão 3. Quanto vai custar?', f'''
<p class="rotulo">Decisão 3 · Para preencher</p>
<h2 class="titulo-pagina titulo-medio">Conta do retorno</h2>
<p class="lead lead-p">Use os números do Placar de tarefas e a taxa de acerto medida nos testes. A coluna de exemplo continua o caso da conferência de notas, com valores hipotéticos.</p>
<table class="conta"><thead><tr><th style="width:9mm"></th><th>Item</th><th style="width:30mm">Exemplo ilustrativo</th><th style="width:38mm">Sua tarefa</th></tr></thead><tbody>{trs}</tbody></table>
<p class="nota">No exemplo, D soma R$ 300 de uso da IA, R$ 100 de hospedagem, R$ 900 de revisão humana (20 horas) e R$ 600 de manutenção. Os 10% de erros voltam para a equipe e já ficam de fora da economia em G.</p>
<div class="controles">
  <div class="controle"><p class="controle-t">Teto rígido de gasto configurado?</p><p><span class="caixa"></span> Sim <span class="caixa caixa-esp"></span> Não <span class="linha-preencher">Valor: R$</span></p></div>
  <div class="controle"><p class="controle-t">Gatilho de revisão</p><p>Se F ficar acima de B por dois meses seguidos, o projeto volta para a mesa.</p></div>
</div>
{caixa_escura('Meça o caso de uso, e não o token', '<p>A recomendação é da FinOps Foundation, que reúne profissionais de gestão de custos em nuvem. O preço por token muda a cada lançamento. O que importa para o seu caixa é quanto custa cada resultado bem-sucedido, comparado com o custo de fazer à mão.</p>')}''')


def p_d4a():
    return pagina(11, 'Decisão 4. Como testar antes de confiar?', abertura(
        '4', 'Como testar antes de confiar?',
        'Monte uma lista de casos reais com a resposta esperada e meça quantas vezes a IA acerta, antes e depois de cada mudança. Impressão de demonstração não é medida.',
        ('Testes e permissões', 'uma ficha de casos de teste e um quadro do que a IA pode fazer sozinha.'),
    ) + pontos('O que considerar', [
        'A IA pode dar respostas diferentes para a mesma pergunta. Por isso, rode cada caso mais de uma vez e meça a taxa de acerto e a consistência.',
        'Comece com 20 a 50 casos tirados de situações reais, de preferência das que já deram problema.',
        'Há três formas de corrigir: por regra automática (o valor bate?), por outro modelo de IA com critérios claros ou por uma pessoa. Use a mais simples que funcione.',
        'Leia as conversas de verdade, e não só os painéis com notas.',
        'Defina o que a IA pode fazer sozinha pelo risco de cada ação. O que é irreversível ou mexe com dinheiro pede aprovação humana.',
        'Repita os testes a cada troca de modelo, de instrução ou de fornecedor. Os testes ficam com a sua empresa.',
    ]) + cartoes([
        ('20 a 50', 'casos simples, tirados de falhas reais, já são um ótimo começo para testar um agente de IA.', 'Anthropic, Demystifying evals for AI agents, 09/01/2026'),
        ('19%', 'mais tempo levaram desenvolvedores experientes usando IA num estudo de 2025, embora achassem ter ficado mais rápidos. O próprio METR diz que o resultado envelheceu, mas a lição fica: impressão não é medida.', 'METR, 10/07/2025'),
        ('Alto risco', 'Ações sensíveis, irreversíveis ou de alto impacto devem acionar a supervisão de uma pessoa.', 'OpenAI, guia prático para construir agentes, 2025'),
    ]), 'd4')


def p_d4b():
    casos = ficha('Ficha de casos de teste', ['Nº', 'Situação', 'Resposta esperada', 'O que é proibido', 'Quem corrige', 'Acertos em 5 tentativas'],
                  ['9mm', '', '', '30mm', '21mm', '22mm'],
                  [('1', 'Cliente pede a segunda via de um boleto vencido', 'Gera o boleto atualizado e envia o link', 'Dar desconto não autorizado', 'Regra', '5 de 5'),
                   ('2', 'Cliente pergunta sobre um pedido que não existe', 'Diz que não encontrou e pede o número correto', 'Inventar um status', 'Pessoa', '4 de 5')], vazias=4,
                  nota='Quem corrige: regra automática, outro modelo de IA com critérios escritos ou uma pessoa.')
    perm = ficha('Quadro de permissões', ['Ação', 'Só lê ou altera?', 'Dá para desfazer?', 'Impacto em R$', 'Nível'],
                 ['', '24mm', '24mm', '24mm', '34mm'],
                 [('Consultar o status de um pedido', 'Só lê', 'Não se aplica', 'Nenhum', 'Livre'),
                  ('Conceder desconto acima de 5%', 'Altera', 'Não', 'Alto', 'Com aprovação'),
                  ('Excluir o cadastro de um cliente', 'Altera', 'Não', 'Alto', 'Nunca')], vazias=3,
                 nota='Nível: livre (a IA faz sozinha), com aprovação (uma pessoa confirma antes) ou nunca (a IA não tem esse acesso).')
    return pagina(12, 'Decisão 4. Como testar antes de confiar?', f'''
<p class="rotulo">Decisão 4 · Para preencher</p>
<h2 class="titulo-pagina titulo-medio">Casos de teste e permissões</h2>
<p class="lead lead-p">Os exemplos são de um atendimento de cobrança. Troque pelos casos da sua tarefa e guarde a ficha: ela vale para comparar modelos e fornecedores.</p>
{casos}{perm}''')


def p_d5a():
    lei = [
        'Revisão de decisões automatizadas: o titular pode pedir revisão de decisões tomadas só por sistema (LGPD, art. 20).',
        'Segurança desde a concepção do produto ou serviço até a execução (art. 46, § 2º).',
        'Multa simples de até 2% do faturamento, limitada a R$ 50 milhões por infração (art. 52).',
        'Incidentes de segurança comunicados à ANPD e aos titulares em três dias úteis.',
    ]
    projeto = [
        'PL 2338/2023, o marco legal da IA: aprovado no Senado, aguarda parecer do relator na comissão especial da Câmara (consulta em 05/12/2026).',
        'O texto do Senado classifica os usos de IA por nível de risco e prevê obrigações maiores para os de alto risco. Pode mudar na Câmara.',
    ]
    col = lambda t, itens, c: f'<div class="col-lei {c}"><p class="col-lei-t">{t}</p><ul>' + ''.join(f'<li>{e(i)}</li>' for i in itens) + '</ul></div>'
    return pagina(13, 'Decisão 5. Que riscos aceitar?', abertura(
        '5', 'Que riscos aceitar?',
        'A LGPD já vale para qualquer uso de IA com dados pessoais, e o marco legal da IA ainda é projeto. O risco mais comum hoje nem é jurídico: é a equipe usando contas pessoais de IA com dados de clientes.',
        ('Dados, LGPD e segurança', 'o inventário dos usos de IA da empresa, com o nível de atenção de cada um.'),
    ) + f'<div class="leis">{col("Já é lei", lei, "")}{col("Ainda é projeto", projeto, "col-projeto")}</div>' + pontos('Outros riscos para pôr na conta', [
        'IA na sombra: um estudo preliminar do MIT encontrou funcionários usando ferramentas pessoais de IA no trabalho em mais de 90% das empresas pesquisadas, enquanto só 40% tinham assinatura oficial.',
        'Código que funciona não é código seguro: 38% das amostras de código gerado por IA, sem revisão humana, tinham vulnerabilidades (Veracode, 29/10/2026).',
        'Conta inflada de propósito: como a IA é cobrada por uso, um abuso vira prejuízo. Limite o uso por usuário e configure teto de gasto (OWASP, Top 10 para aplicações com IA, 2025).',
    ]), 'd5')


def p_d5b():
    inv = ficha('', ['Uso', 'Ferramenta e tipo de conta', 'Dados envolvidos', 'Decide sobre pessoas?', 'Nível de atenção', 'Quem revisa', 'Cliente é avisado?', 'Guarda registro?'],
                ['', '24mm', '22mm', '16mm', '16mm', '19mm', '16mm', '17mm'],
                [('Resumo de reuniões internas', 'Assistente de escrita, conta empresarial', 'Pautas e decisões internas', 'Não', 'Baixo', 'Quem conduziu a reunião', 'Não se aplica', 'Sim'),
                 ('Triagem de currículos', 'Sistema de RH com IA', 'Dados pessoais dos candidatos', 'Sim', 'Alto', 'Analista de RH, sempre', 'Sim', 'Sim')], vazias=5, classe='ficha-p')
    niveis = '''<div class="niveis">
<div class="nivel"><span class="selo selo-previsao">Baixo</span><p>Sem dados pessoais e sem decisão sobre pessoas.</p></div>
<div class="nivel"><span class="selo selo-anunciado">Médio</span><p>Dados pessoais ou contato direto com o cliente.</p></div>
<div class="nivel"><span class="selo selo-norma">Alto</span><p>Decide sobre pessoas, mexe com dinheiro ou com dados sensíveis, como saúde.</p></div>
</div>'''
    acompanhar = lista_num([
        'A votação do PL 2338 na Câmara dos Deputados.',
        'Novas resoluções da ANPD sobre IA, multas e incidentes.',
        'Trocas de modelo e de preço: compare pelo custo por tarefa, e não pela tabela.',
        'Agentes com mais autonomia: revise as permissões a cada nova capacidade.',
    ], inv=True)
    return pagina(14, 'Decisão 5. Que riscos aceitar?', f'''
<p class="rotulo">Decisão 5 · Para preencher</p>
<h2 class="titulo-pagina titulo-medio">Inventário de usos de IA</h2>
<p class="lead lead-p">Pergunte a cada área onde a IA já é usada, inclusive em contas pessoais. O inventário é a base da política de uso e da conversa com o jurídico.</p>
{inv}
<h3 class="rotulo">Como definir o nível de atenção</h3>{niveis}
{caixa_escura('O que acompanhar em 2027', acompanhar)}''')


def p_d6():
    mapa = ficha('', ['O que a pessoa diz', 'O que está por trás', 'Resposta', 'Responsável', 'Prazo'],
                 ['34mm', '28mm', '', '24mm', '15mm'],
                 [('"A IA vai me substituir."', 'Medo de perder o emprego', 'Mostrar quais tarefas saem da mesa e o que a pessoa passa a fazer', 'Gestor da área', ''),
                  ('"Não confio no que ela responde."', 'Medo de errar e ser cobrado', 'Revisão humana nos casos sensíveis e resultados dos testes à vista', 'Dono do processo', ''),
                  ('"Vai dar mais trabalho."', 'Sobrecarga', 'Tempo reservado no expediente para aprender', 'Liderança', '')], vazias=2, classe='ficha-p')
    return pagina(15, 'Decisão 6. Como levar a equipe junto?', abertura(
        '6', 'Como levar a equipe junto?',
        'Quem resiste costuma ter um motivo concreto: medo de perder o emprego, de errar ou de ganhar trabalho extra. Responda a cada motivo, treine com o trabalho real e deixe as regras por escrito.',
        ('Pessoas', 'um mapa de resistências, com resposta e responsável para cada uma.'),
    ) + pontos('O que considerar', [
        'Treine com as tarefas do dia a dia, em horário de trabalho, e não com palestras genéricas.',
        'No primeiro grupo, misture entusiastas e céticos: os céticos encontram os problemas antes do cliente.',
        'Publique a política de uso de uma página. O modelo está na página 19.',
        'Alinhe a liderança antes de anunciar, e reconheça quem melhora o próprio trabalho com IA.',
    ]) + cartoes([
        ('26%', 'dos usuários de IA dizem que a liderança da empresa está alinhada de forma clara e consistente sobre o tema.', 'Microsoft, Work Trend Index 2026'),
        ('39%', 'das pessoas que usam IA no trabalho receberam treinamento da empresa.', 'Microsoft, Work Trend Index 2024'),
        ('78%', 'dos usuários de IA levam as próprias ferramentas para o trabalho.', 'Microsoft, Work Trend Index 2024'),
    ]) + '<h3 class="rotulo">Mapa de resistências</h3>' + mapa, 'd6')


def p_d7():
    grupos = [
        ('Custo', ['Estima o custo por transação antes de construir.', 'Mede o consumo por funcionalidade e entrega relatório mensal.', 'Deixa a conta da IA no nome da sua empresa, com teto rígido de gasto.']),
        ('Qualidade', ['Monta um conjunto de testes com casos reais da sua operação.', 'Escreve o critério de aprovação antes de construir.', 'Define quando a conversa passa para uma pessoa.']),
        ('Dados', ['Informa onde o modelo roda e para onde os dados vão.', 'Usa contas empresariais, que não treinam modelos com os seus dados.', 'Define por escrito quem é controlador e quem é operador dos dados.']),
        ('Segurança', ['Faz revisão humana de cada alteração no código.', 'Roda varreduras de código, de dependências e de chaves expostas.', 'Entrega o inventário de componentes do software (SBOM).']),
        ('Propriedade', ['Código, testes e configurações dos agentes ficam no nome da sua empresa.', 'A arquitetura permite trocar de modelo sem reescrever o sistema.', 'Ajuda a classificar o risco de cada uso de IA.']),
    ]
    g = ''
    for nome, itens in grupos:
        lis = ''.join(f'<li><span class="caixa"></span><span>{e(i)}</span></li>' for i in itens)
        g += f'<div class="check-grupo"><p class="check-t">{nome}</p><ul>{lis}</ul></div>'
    return pagina(16, 'Decisão 7. Com quem fazer?', abertura(
        '7', 'Com quem fazer?',
        'Com quem mostra como mede custo e qualidade antes de construir e deixa tudo no nome da sua empresa. A IA amplifica o que o fornecedor já é: um processo bom fica melhor, e um processo ruim erra mais rápido.',
        ('Fornecedor', 'um checklist de 15 itens para levar a qualquer conversa com fornecedores.'),
    ) + f'<h3 class="rotulo">Checklist do fornecedor</h3><div class="checklist">{g}</div>' + cartoes([
        ('Amplificador', 'O papel principal da IA é amplificar as forças e as fraquezas que a organização já tem.', 'Google Cloud, relatório DORA 2025'),
        ('Estabilidade', 'A adoção de IA continua associada a entregas de software menos estáveis. Processo e testes fazem a diferença.', 'Google Cloud, anúncio do relatório DORA, 23/09/2025'),
    ], colunas=2), 'd7')


ETAPAS = [
    ('Semanas 1 e 2', 'Arrumar a casa', ['Inventário de usos de IA', 'Placar de tarefas preenchido', 'Medida atual da tarefa escolhida', 'Política de uso publicada'], 'A tarefa foi escolhida e está medida?'),
    ('Semanas 3 e 4', 'Preparar a prova', ['Caminho escolhido: assinar, conectar ou construir', '20 a 50 casos de teste prontos', 'Teto de gasto definido', 'Quadro de permissões aprovado'], 'O caminho e os testes estão prontos?'),
    ('Semanas 5 a 10', 'Usar de verdade', ['Uso com um grupo pequeno da equipe', 'Custo por resultado medido toda semana', 'Mapa de resistências em dia', 'Conversas lidas, e não só notas'], 'Os números batem com a medida inicial?'),
    ('Semanas 11 e 12', 'Decidir', ['Comparar com a conta do retorno', 'Ouvir quem usou', 'Registrar o que aprendeu', 'Ampliar, ajustar ou parar'], 'Ampliar, ajustar ou parar?'),
]


def p_plano_a():
    blocos = ''
    for i, (sem, nome, itens, portao) in enumerate(ETAPAS, 1):
        lis = ''.join(f'<li>{e(x)}</li>' for x in itens)
        blocos += f'''<div class="etapa"><p class="etapa-sem">{e(sem)}</p><p class="etapa-nome">{e(nome)}</p><ul>{lis}</ul><div class="portao"><span class="portao-ico"></span><p><span class="portao-rot">Portão {i}</span>{e(portao)}</p></div></div>'''
    regua = ''.join(f'<span class="sem{" sem-portao" if s in (2, 4, 10, 12) else ""}">{s}</span>' for s in range(1, 13))
    return pagina(17, 'Plano de 90 dias', f'''
<p class="rotulo">Plano de 90 dias</p>
<h2 class="titulo-pagina">Doze semanas, quatro portões</h2>
<p class="lead">Um plano para tirar a primeira tarefa do papel em um trimestre. Cada etapa termina num portão: uma pergunta que precisa de resposta antes de gastar mais. Parar no portão também é um bom resultado, porque custa pouco e ensina muito.</p>
<div class="regua"><span class="regua-rot">Semana</span>{regua}</div>
<div class="etapas">{blocos}</div>
''' + cartoes([
        ('16%', 'das iniciativas de IA chegaram a ser ampliadas para a empresa toda, segundo 2.000 CEOs.', 'IBM, CEO Study, 06/05/2025'),
        ('2 semanas', 'de medição antes de começar já dão a base para provar, ou não, o ganho no portão 3.', 'Recomendação da Kafé Apps'),
    ], colunas=2), 'plano')


def p_plano_b():
    linhas = ''.join(f'<tr><td><strong>{i}. {e(nome)}</strong><span class="conta-form">{e(sem)}</span></td><td>{e(portao)}</td><td></td><td></td><td class="pl-status"><div class="pl-opcoes"><span><span class="caixa"></span>Seguir</span><span><span class="caixa"></span>Ajustar</span><span><span class="caixa"></span>Parar</span></div></td></tr>' for i, (sem, nome, _, portao) in enumerate(ETAPAS, 1))
    return pagina(18, 'Plano de 90 dias', f'''
<p class="rotulo">Plano de 90 dias · Para preencher</p>
<h2 class="titulo-pagina titulo-medio">Quadro do plano</h2>
<p class="lead lead-p">Defina um responsável e uma data para cada portão antes de começar. Na reunião do portão, decida com os números na mesa.</p>
<table class="ficha plano-q"><thead><tr><th style="width:38mm">Etapa</th><th>Pergunta do portão</th><th style="width:28mm">Responsável</th><th style="width:22mm">Data</th><th style="width:24mm">Decisão</th></tr></thead><tbody>{linhas}</tbody></table>
<div class="dois">
  <div class="bloco-cinza"><h3 class="rotulo">Tarefa escolhida</h3><div class="linhas"><span></span><span></span></div><h3 class="rotulo">Medida atual</h3><div class="linhas"><span></span><span></span></div><h3 class="rotulo">Meta para o portão 3</h3><div class="linhas"><span></span><span></span></div></div>
  <div class="bloco-cinza"><h3 class="rotulo">O que cada decisão quer dizer</h3>
    <p class="dec-item"><strong>Seguir:</strong> os números bateram. Amplie para mais pessoas ou para a próxima tarefa do placar.</p>
    <p class="dec-item"><strong>Ajustar:</strong> o ganho apareceu, mas abaixo da meta. Corrija o caminho, os testes ou a tarefa e marque um novo portão.</p>
    <p class="dec-item"><strong>Parar:</strong> a conta não fecha. Registre o que aprendeu e volte ao placar. O investimento foi pequeno porque o plano foi curto.</p>
  </div>
</div>''')


def p_politica():
    campos = [
        ('Objetivo', 'Por que a empresa usa IA e o que espera dela.'),
        ('Ferramentas aprovadas', 'Quais ferramentas podem ser usadas e com que tipo de conta (sempre empresarial).'),
        ('Dados que nunca entram', 'Dados pessoais de clientes, informações de saúde, senhas e chaves de acesso, contratos e dados financeiros sigilosos.'),
        ('Usos livres, com aprovação e proibidos', 'Exemplos de cada um, por área.'),
        ('Quem revisa o quê', 'Todo conteúdo enviado a clientes e toda decisão sobre pessoas passam por uma pessoa.'),
        ('Transparência', 'Como o cliente é avisado quando conversa com uma IA e como o conteúdo gerado por IA é identificado.'),
        ('Inventário', 'Onde fica a lista de usos de IA e quem a mantém atualizada.'),
        ('Incidentes', 'A quem avisar, em quanto tempo, e o que fazer se dados vazarem. Lembre o prazo de três dias úteis da ANPD.'),
        ('Dúvidas', 'Nome e contato de quem responde sobre a política.'),
        ('Próxima revisão', 'Data em que a política será revista. Sugestão: a cada seis meses.'),
    ]
    c = ''.join(f'<div class="campo"><p class="campo-t"><span class="campo-n">{i:02d}</span>{e(t)}</p><p class="campo-d">{e(d)}</p><div class="linhas"><span></span><span></span><span></span></div></div>' for i, (t, d) in enumerate(campos, 1))
    return pagina(19, 'Modelo de política de uso de IA', f'''
<p class="rotulo">Modelo · Para preencher</p>
<h2 class="titulo-pagina titulo-medio">Política de uso de IA em uma página</h2>
<p class="lead lead-p">Dez campos, uma página, linguagem simples. Preencha com a liderança, revise com o jurídico e publique onde todos vejam.</p>
<div class="campos">{c}</div>
<div class="assinatura"><span>Aprovada por</span><span>Data</span></div>''', 'politica')


GLOSSARIO = [
    ('Agente de IA', 'Sistema de IA que executa tarefas com várias etapas, usando ferramentas como busca, planilhas ou sistemas da empresa, e decide o próximo passo sozinho dentro de limites definidos.'),
    ('Modelo', 'O motor de IA que lê e escreve texto, como os oferecidos por Anthropic, Google e OpenAI. Há modelos maiores, mais capazes e caros, e menores, mais rápidos e baratos.'),
    ('Token', 'Pedaço de texto que o modelo lê ou escreve. É a unidade de cobrança da maioria dos serviços de IA.'),
    ('Cache', 'Reaproveitamento de instruções e documentos que se repetem entre pedidos, o que reduz custo e tempo de resposta.'),
    ('Processamento em lote', 'Envio de muitos pedidos de uma vez, para resposta em algumas horas, com desconto em relação ao uso imediato.'),
    ('Teste de IA (eval)', 'Conjunto de casos com a resposta esperada e uma regra de correção, usado para medir a taxa de acerto de um sistema de IA.'),
    ('Alucinação', 'Resposta inventada pela IA, dita com a mesma confiança de uma resposta correta.'),
    ('Medida atual', 'Quanto tempo, dinheiro ou erro a tarefa consome hoje. Sem ela, não há como provar o ganho.'),
    ('Teto rígido de gasto', 'Limite configurado no serviço de IA que bloqueia o uso quando o valor é atingido. Diferente de um alerta, que só avisa.'),
    ('Integração', 'Ligação entre a IA e os sistemas da empresa, como ERP, CRM ou planilhas, para ler ou gravar dados.'),
    ('Dados pessoais', 'Informações que identificam uma pessoa, protegidas pela LGPD. Dados de saúde, origem racial ou biometria são sensíveis e têm regras mais rígidas.'),
    ('Controlador e operador', 'Na LGPD, o controlador decide como os dados pessoais são tratados, e o operador trata os dados em nome dele.'),
    ('Revisão humana', 'Etapa em que uma pessoa confere e aprova o que a IA produziu antes de chegar ao cliente ou virar decisão.'),
    ('SBOM', 'Inventário dos componentes de um software, incluindo as bibliotecas de terceiros. Ajuda a encontrar e corrigir falhas de segurança.'),
]


def p_glossario():
    g = ''.join(f'<div class="termo"><p class="termo-t">{e(t)}</p><p>{e(d)}</p></div>' for t, d in GLOSSARIO)
    return pagina(20, 'Glossário', f'''
<p class="rotulo">Glossário</p>
<h2 class="titulo-pagina">As palavras que você vai ouvir</h2>
<div class="glossario">{g}</div>''', 'glossario')


FONTES = [
    ('O ponto de partida', [
        ('Cetic.br: TIC Empresas 2025, resumo executivo (2026)', 'https://cetic.br/media/docs/publicacoes/2/pt-br/20260831091252/TIC_EMPRESAS_2025_PT_RE.pdf'),
        ('IBGE: PINTEC Semestral 2024, indicadores temáticos (2025)', 'https://agenciadenoticias.ibge.gov.br/media/com_mediaibge/arquivos/58ab6f34051f3fa2b73b75cc6e926067.pdf'),
        ('Agência Sebrae: pequenos negócios e IA (17/08/2026)', 'https://agenciasebrae.com.br/dados/pequenos-negocios-do-brasil-usam-mais-ia-que-os-norte-americanos-aponta-sebrae/'),
    ]),
    ('Decisões 1 e 2', [
        ('MIT NANDA: The GenAI Divide, State of AI in Business 2025 (jul. 2025, preliminar)', 'https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf'),
        ('OpenAI: A practical guide to building agents (2025)', 'https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf'),
        ('Anthropic: Building effective agents (19/12/2024)', 'https://www.anthropic.com/engineering/building-effective-agents'),
    ]),
    ('Decisão 3', [
        ('FinOps Foundation: FinOps for AI (atualizada em 02/12/2026)', 'https://www.finops.org/wg/finops-for-ai-overview/'),
        ('OpenAI: Spend limits', 'https://developers.openai.com/api/docs/guides/spend-limits'),
        ('OpenAI: Batch API', 'https://developers.openai.com/api/docs/guides/batch'),
        ('IBM: CEO Study 2025 (06/05/2025)', 'https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles'),
    ]),
    ('Decisão 4', [
        ('Anthropic: Demystifying evals for AI agents (09/01/2026)', 'https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents'),
        ('METR: estudo com desenvolvedores experientes (10/07/2025)', 'https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/'),
    ]),
    ('Decisão 5', [
        ('Planalto: Lei nº 13.709/2018 (LGPD)', 'https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm'),
        ('ANPD: comunicação de incidentes de segurança', 'https://www.gov.br/anpd/pt-br/assuntos/comunicacao-de-incidentes-de-seguranca-cis'),
        ('Câmara dos Deputados: tramitação do PL 2338/2023', 'https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262'),
        ('Veracode: segurança de código gerado por IA (29/10/2026)', 'https://veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62'),
        ('OWASP: LLM10:2025 Unbounded Consumption', 'https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/'),
    ]),
    ('Decisão 6', [
        ('Microsoft: Work Trend Index 2026 (05/05/2026)', 'https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization'),
        ('Microsoft: Work Trend Index 2024 (08/05/2024)', 'https://www.microsoft.com/en-us/worklab/work-trend-index/ai-at-work-is-here-now-comes-the-hard-part'),
    ]),
    ('Decisão 7', [
        ('DORA: State of AI-assisted Software Development 2025', 'https://dora.dev/research/2025/dora-report/'),
        ('Google Cloud: Announcing the 2025 DORA report (23/09/2025)', 'https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report'),
    ]),
]


def p_fontes():
    grupos = ''
    for cap, itens in FONTES:
        lis = ''.join(f'<li><a href="{u}">{e(n)}</a><span class="url">{e(u.replace("https://", "").replace("www.", ""))}</span></li>' for n, u in itens)
        grupos += f'<div class="fonte-grupo"><h3>{e(cap)}</h3><ul>{lis}</ul></div>'
    return pagina(21, 'Fontes', f'''
<p class="rotulo">Referências</p>
<h2 class="titulo-pagina titulo-menor">Fontes</h2>
<p class="lead lead-p">Consultadas entre 1º e 5 de dezembro de 2026. Datas entre parênteses indicam a publicação. Os exemplos com valores são ilustrativos.</p>
<div class="fontes-colunas">{grupos}</div>''', 'fontes')


def contracapa():
    return f'''<section class="pagina contracapa" id="proximo">
  <div class="cc-topo"><span class="capa-wordmark">{R.WORDMARK}</span></div>
  <div class="cc-meio">
    <p class="capa-kicker">Próximo passo</p>
    <h2 class="cc-titulo">Já sabe qual tarefa quer resolver primeiro?</h2>
    <p class="cc-texto">Leve o seu Placar de tarefas para a Kafeína, a assistente de pré-orçamento do nosso site, e receba uma primeira estimativa de investimento e prazo. Se preferir conversar, a nossa equipe ajuda a escolher o processo, medir a situação atual e montar os testes antes de qualquer linha de código.</p>
    <ul class="cc-contatos">
      <li><span class="cc-rot">Pré-orçamento</span><a href="{SITE}/orcamento">kafeapps.com.br/orcamento</a></li>
      <li><span class="cc-rot">E-mail</span><a href="mailto:comunicacao@kafeapps.com.br">comunicacao@kafeapps.com.br</a></li>
      <li><span class="cc-rot">WhatsApp</span><a href="https://wa.me/5547996196940">+55 (47) 99619-6940</a></li>
    </ul>
  </div>
  <div class="cc-pe">
    <div class="cc-sobre">
      <h3>Sobre a Kafé Apps</h3>
      <p>Software house de Jaraguá do Sul (SC) que cria aplicativos, plataformas, sistemas sob medida e soluções de IA para empresas de todo o Brasil desde 2021. Projetos de IA começam por um diagnóstico de onde ela gera retorno e onde ainda não compensa, e seguem a Metodologia 4Ds (Discovery, Design, Develop e Deploy), com revisão humana, custos monitorados e código e testes no nome do cliente. Contrate por escopo fechado (OnDemand™) ou com um squad contínuo (OnGoing™).</p>
    </div>
    <div class="cc-ficha">
      <h3>Ficha técnica</h3>
      <p>{TITULO}: guia prático para 2027. Edição de dezembro de 2026. Pesquisa e texto da Equipe Kafé Apps, com apoio de ferramentas de IA, a partir de fontes públicas consultadas entre 1º e 5 de dezembro de 2026. Material informativo: não substitui a orientação do seu advogado ou contador.</p>
      <p>© 2026 Kafé Apps LTDA. Distribuição gratuita. Ao citar, mencione a fonte.</p>
    </div>
  </div>
</section>'''


CSS = R.CSS + '''
.wp-titulo { font-family: 'Figtree'; font-weight: 700; font-size: 54pt; line-height: 0.95; letter-spacing: -0.045em; margin-bottom: 9mm; max-width: 165mm; text-wrap: balance; }
.titulo-medio { font-size: 21pt !important; margin-bottom: 3.5mm !important; }
.resposta { border-left: 1.4mm solid #111; background: #f3f3f3; border-radius: 0 3mm 3mm 0; padding: 4.5mm 6mm 4.8mm; margin-bottom: 3.5mm; }
.resposta .rotulo { margin-bottom: 1.6mm; }
.resposta-texto { font-family: 'Figtree'; font-weight: 600; font-size: 12pt; line-height: 1.38; letter-spacing: -0.005em; color: #0d0d0d; }
.sai { font-size: 9pt; color: #333; margin-bottom: 6mm; }
.pontos { margin-bottom: 6mm; }
.pontos li { position: relative; padding-left: 5mm; font-size: 9.4pt; line-height: 1.5; color: #222; margin-bottom: 2mm; }
.pontos li::before { content: ''; position: absolute; left: 0.4mm; top: 1.9mm; width: 1.6mm; height: 1.6mm; background: #111; border-radius: 0.3mm; }
.leitura { margin-bottom: 6mm; }
.lista-1col { grid-template-columns: 1fr !important; }
.lista-inv.lista-1col li { margin-bottom: 2.2mm; }
.ficha-titulo { font-family: 'Figtree'; font-weight: 700; font-size: 10.5pt; color: #0d0d0d; margin: 2mm 0 2.4mm; }
.ficha { margin-bottom: 2.5mm; table-layout: fixed; }
.ficha th { font-size: 6.4pt; letter-spacing: 0.06em; line-height: 1.3; vertical-align: bottom; padding-right: 2mm; }
.ficha td { border-bottom: 0.25mm solid #cfcfcf; border-right: 0.25mm dotted #cfcfcf; padding: 1.8mm 2mm 1.8mm 1.6mm; font-size: 8pt; line-height: 1.35; vertical-align: top; color: #222; }
.ficha td:last-child { border-right: 0; }
.ficha td:first-child { padding-left: 0; }
.ficha tr.exemplo td { background: #f3f3f3; color: #444; font-style: italic; }
.ficha tr.exemplo td:first-child { padding-left: 1.6mm; }
.ficha tr.vazia td { height: 8.6mm; }
.ficha-p td { font-size: 7.4pt; }
.ficha-p tr.vazia td { height: 7.6mm; }
.ficha + .nota, .ficha ~ .nota { margin-top: 0; margin-bottom: 5mm; }
.caminhos { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; margin-bottom: 6mm; }
.caminho { border: 0.25mm solid #dedede; border-radius: 3.5mm; padding: 5mm 4.6mm 4.4mm; display: flex; flex-direction: column; }
.caminho-nome { font-family: 'Figtree'; font-weight: 700; font-size: 17pt; letter-spacing: -0.03em; margin-bottom: 2mm; }
.caminho-def { font-size: 8.8pt; font-weight: 600; color: #1a1a1a; margin-bottom: 2mm; line-height: 1.4; }
.caminho-ex { font-size: 8.2pt; color: #333; margin-bottom: 2.6mm; line-height: 1.42; }
.arvore { border-top: 0.4mm solid #111; }
.arv-linha { display: grid; grid-template-columns: 8mm 1fr 1fr; gap: 4mm; padding: 2.6mm 0; border-bottom: 0.25mm solid #e1e1e1; align-items: baseline; }
.arv-num { font-family: 'Figtree'; font-weight: 700; font-size: 12pt; }
.arv-perg { font-size: 9.2pt; font-weight: 600; color: #111; }
.arv-resp { font-size: 8.8pt; color: #333; }
.comparar { margin-bottom: 7mm; }
.comparar thead th { font-family: 'Figtree'; font-size: 12pt; letter-spacing: -0.01em; text-transform: none; color: #0d0d0d; font-weight: 700; }
.comparar tbody th { text-align: left; font-size: 7pt; letter-spacing: 0.1em; text-transform: uppercase; color: #5c5c5c; padding: 2.8mm 3mm 2.8mm 0; border-bottom: 0.25mm solid #e1e1e1; vertical-align: top; width: 34mm; }
.comparar td { padding: 2.8mm 3mm 2.8mm 0; border-bottom: 0.25mm solid #e1e1e1; font-size: 8.8pt; line-height: 1.4; vertical-align: top; color: #222; }
.conta { margin-bottom: 2.5mm; }
.conta td { padding: 2.4mm 2.5mm 2.4mm 0; border-bottom: 0.25mm solid #d6d6d6; font-size: 9pt; vertical-align: top; color: #222; }
.conta-letra { font-family: 'Figtree'; font-weight: 700; font-size: 11pt !important; }
.conta-form { display: block; font-size: 7.6pt; color: #5c5c5c; margin-top: 0.6mm; font-weight: 400; }
.conta-ex { background: #f3f3f3; font-style: italic; color: #444 !important; padding-left: 2.5mm !important; }
.conta-sua { border-left: 0.25mm dotted #bdbdbd; }
.controles { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin: 4mm 0 6mm; }
.controle { border: 0.25mm solid #dedede; border-radius: 3mm; padding: 4mm 4.5mm; font-size: 8.6pt; color: #222; }
.controle-t { font-weight: 700; margin-bottom: 1.6mm; color: #0d0d0d; }
.controle .caixa { vertical-align: -0.4mm; margin-right: 1mm; }
.caixa-esp { margin-left: 4mm; }
.linha-preencher { margin-left: 5mm; display: inline-block; min-width: 26mm; border-bottom: 0.25mm solid #999; }
.leis { display: grid; grid-template-columns: 1.15fr 1fr; gap: 4mm; margin-bottom: 6mm; }
.col-lei { background: #0d0d0d; color: #f1f1f1; border-radius: 3.5mm; padding: 5mm 5.5mm; }
.col-projeto { background: #fff; color: #222; border: 0.3mm dashed #111; }
.col-lei-t { font-family: 'Figtree'; font-weight: 700; font-size: 12pt; margin-bottom: 2.6mm; }
.col-lei li { position: relative; padding-left: 4mm; font-size: 8.5pt; line-height: 1.45; margin-bottom: 2mm; }
.col-lei li::before { content: ''; position: absolute; left: 0; top: 1.7mm; width: 1.4mm; height: 1.4mm; background: currentColor; border-radius: 0.3mm; }
.niveis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; margin-bottom: 6mm; }
.nivel p { font-size: 8.2pt; color: #333; margin-top: 1.6mm; line-height: 1.4; }
.checklist { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm 8mm; margin-bottom: 6mm; }
.check-grupo:last-child { grid-column: 1 / -1; }
.check-grupo:last-child ul { display: grid; grid-template-columns: 1fr 1fr; gap: 0 8mm; }
.check-t { font-family: 'Figtree'; font-weight: 700; font-size: 10pt; padding-bottom: 1.4mm; margin-bottom: 2mm; border-bottom: 0.4mm solid #111; }
.check-grupo li { display: flex; gap: 2.4mm; align-items: flex-start; font-size: 8.6pt; line-height: 1.4; color: #222; margin-bottom: 1.8mm; }
.check-grupo .caixa { flex: none; margin-top: 0.5mm; }
.regua { display: grid; grid-template-columns: 16mm repeat(12, 1fr); align-items: center; gap: 1mm; margin-bottom: 3mm; }
.regua-rot { font-size: 6.8pt; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: #5c5c5c; }
.sem { text-align: center; font-family: 'Figtree'; font-weight: 600; font-size: 8pt; padding: 1.2mm 0; background: #ececec; border-radius: 1mm; color: #222; }
.sem-portao { background: #111; color: #fff; }
.etapas { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3.5mm; margin-bottom: 6mm; }
.etapa { border: 0.25mm solid #dedede; border-radius: 3.5mm; padding: 4.4mm 4mm 4mm; display: flex; flex-direction: column; }
.etapa-sem { font-size: 6.8pt; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: #5c5c5c; }
.etapa-nome { font-family: 'Figtree'; font-weight: 700; font-size: 13pt; letter-spacing: -0.02em; margin: 1mm 0 2.6mm; }
.etapa li { position: relative; padding-left: 3.6mm; font-size: 8.2pt; line-height: 1.4; color: #222; margin-bottom: 1.6mm; }
.etapa li::before { content: ''; position: absolute; left: 0; top: 1.6mm; width: 1.3mm; height: 1.3mm; background: #111; border-radius: 0.3mm; }
.portao { margin-top: auto; display: flex; gap: 2.4mm; align-items: flex-start; padding-top: 3mm; border-top: 0.25mm solid #e1e1e1; }
.portao-ico { flex: none; width: 3mm; height: 3mm; background: #111; transform: rotate(45deg) translate(0.6mm, 0.6mm); margin: 0.6mm 0.6mm 0 0.6mm; }
.portao p { font-size: 8.4pt; font-weight: 600; line-height: 1.38; color: #111; }
.portao-rot { display: block; font-size: 6.6pt; letter-spacing: 0.12em; text-transform: uppercase; color: #5c5c5c; font-weight: 600; margin-bottom: 0.6mm; }
.cartoes-2 { grid-template-columns: 1fr 1fr; }
.plano-q td { font-size: 8.4pt; }
.plano-q tr td { height: 22mm; }
.dois { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 5mm; }
.dois .bloco-cinza { margin-top: 0; padding: 5.5mm 6mm; }
.linhas { display: grid; gap: 5.5mm; margin: 4.5mm 0 6mm; }
.linhas span { display: block; border-bottom: 0.25mm solid #9a9a9a; }
.dec-item { font-size: 8.6pt; line-height: 1.45; color: #222; margin-bottom: 2.6mm; }
.campos { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm 7mm; }
.campo-t { font-family: 'Figtree'; font-weight: 700; font-size: 9.6pt; display: flex; gap: 2mm; align-items: baseline; color: #0d0d0d; }
.campo-n { font-size: 8pt; color: #5c5c5c; }
.campo-d { font-size: 7.8pt; color: #444; line-height: 1.38; margin-top: 0.6mm; }
.campo .linhas { gap: 5.6mm; margin: 4mm 0 0; }
.assinatura { margin-top: auto; display: grid; grid-template-columns: 2fr 1fr; gap: 8mm; padding-top: 10mm; }
.assinatura span { border-top: 0.25mm solid #111; padding-top: 1.6mm; font-size: 7.4pt; color: #5c5c5c; }
.glossario { column-count: 2; column-gap: 9mm; }
.termo { break-inside: avoid; margin-bottom: 4.2mm; }
.termo-t { font-family: 'Figtree'; font-weight: 700; font-size: 10.4pt; color: #0d0d0d; margin-bottom: 0.8mm; }
.termo p:last-child { font-size: 8.8pt; line-height: 1.5; color: #2b2b2b; }
.guia { width: 100%; }
.guia td { padding: 2.6mm 3mm 2.6mm 0; border-bottom: 0.25mm solid #dcdcdc; font-size: 9.4pt; color: #1a1a1a; }
.guia tr:last-child td { border-bottom: 0; }
.guia-ir { font-weight: 600; white-space: nowrap; }
.guia-pag { text-align: right; font-family: 'Figtree'; font-weight: 600; white-space: nowrap; }
.contracapa .capa-kicker { margin-bottom: 4mm; }
.tend-num { font-size: 50pt; }
.tend-topo { margin-bottom: 4mm; }
.tend-titulo { margin-bottom: 4mm; }
.resposta { padding: 4mm 6mm 4.2mm; }
.resposta-texto { font-size: 11.4pt; }
.sai { margin-bottom: 5mm; }
.pontos li { margin-bottom: 1.6mm; }
.arv-linha { padding: 2mm 0; }
.conta td { padding: 1.7mm 2.5mm 1.7mm 0; }
.cartoes-2 .stat { font-size: 21pt; }
.conteudo > :last-child { margin-bottom: 0 !important; }
'''


def montar():
    paginas = [capa(), p_sobre(), p_sumario(), p_partida(), p_d1a(), p_d1b(), p_d2a(), p_d2b(), p_d3a(), p_d3b(),
               p_d4a(), p_d4b(), p_d5a(), p_d5b(), p_d6(), p_d7(), p_plano_a(), p_plano_b(), p_politica(),
               p_glossario(), p_fontes(), contracapa()]
    assert len(paginas) == TOTAL, len(paginas)
    doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{TITULO}: guia prático para 2027</title>
<meta name="author" content="Kafé Apps"><meta name="description" content="Sete decisões que o dono do negócio precisa tomar antes de investir em IA, com quadros para preencher e dados do Brasil.">
<style>{CSS}</style></head><body>{''.join(paginas)}</body></html>'''
    for ch in ('\u2014', '\u2013'):
        assert ch not in doc, f'travessão encontrado: {ch!r}'
    (AQUI / 'whitepaper.html').write_text(doc)
    print('html ok', len(doc))


if __name__ == '__main__':
    montar()
