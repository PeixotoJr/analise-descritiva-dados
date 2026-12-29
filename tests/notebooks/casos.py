"""Chamadas feitas a cada laboratório, com vários valores de cada controle.

Erro dentro de um controle do ipywidgets não interrompe o notebook. Por isso as funções são chamadas diretamente.
"""

CASOS = {
    "lab01": """
for m in ['Total de atrasos','Taxa (%)','Pedidos']:
  for c in ['Todas','Eletro']: compara(m, c, (2, 3))
for b in ['Mês anterior','x']: variacao(b)
""",
    "lab02": """
for v in GABARITO:
  for e in ['Nominal','Ordinal','Intervalar','Razão']: resumo(v, e)
notas(45,5,0,5,45); notas(0,0,0,0,0); dobro(1,40,50,500)
""",
    "lab03": """
grandes_numeros(.5,10,1,3); grandes_numeros(.9,5000,10,50)
for p in PARES:
  for q in ['Contagem','Total geral (conjunta)','Linha','Coluna']: tabela(p,q)
  embaralha(p,100)
""",
    "lab04": """
for f in ['Normal','Cauda longa']: estoque_servico(80,f,60,60); lucro_estoque(5,100,f,60); lucro_estoque(40,5,f,15)
bayes(.5,50,0); bayes(50,100,30)
""",
    "lab05": """
import itertools
for a in itertools.product([0,1],repeat=3): efeito(*a)
for t in ['Zero','Mediana geral','Mediana do canal','Excluir']: trata_prazo(t)
""",
    "lab06": """
for m in ['Cercas','Escore z']:
  for k in [.5,1.5,3,6]:
    for g in [False,True]: detector(m,k,g)
for u in [20,90,2000]: um_ponto(u)
for v in ['renda_mensal','idade','meses_relacionamento']:
  for t in ['Original','Log10','Padronização (z)','Min-max']: transforma(v,t)
""",
    "lab07": """
erro_amostral(5,200,'idade'); erro_amostral(600,3000,'satisfacao'); vies(0,0,0,0,0,200); vies(100,100,100,100,100,12000); vies(60,40,8,12,45,200)
for c in ped.categoria.unique():
  for w in [50,100,200,400,1000]: frequencias(c,w)
""",
    "lab08": """
for w in [25,100,2000]:
  for g in [0,1]: histograma(w,g)
for a in ['Contagem','Densidade']: desiguais(a,250,1250,4000)
frete(50); frete(2500)
for k in CRUZ:
  for n in ['Contagem','% da linha','% da coluna']: cruza(k,n)
""",
    "lab09": """
gangorra(100,0,0,0,0); ricos(0,20000,1); ricos(50,1000000,25); composicao(800,150,10,400)
for b in ['Renda dos clientes','Idade dos clientes','Valor do pedido','Itens por pedido','Meses como cliente']: medidas(b)
""",
    "lab10": """
promessa(0,'Loja'); promessa(14,'Site'); custo_promessa(5,10.0); custo_promessa(200,0.0); custo_promessa(45,3.0)
for v in ['2, 3','a, b','1, 1, 1, 1','2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 150','1,5, 2, 3, 9']:
  for m in ['Metades (aula)','Interpolação (pandas)']: meu_box(v,m)
for v in ['Boxplot','Boxplot com pontos','Histograma','Violino']: esconde(v,20); esconde(v,400)
""",
    "lab11": """
seis_passos(0,0,0,0,0); seis_passos(100,0,1,2,3)
for m in ['Desvio-padrão','CV']:
  for f in [0,1]: ranking(m,f)
n_menos_1(2,20000)
for v in ['Idade','Renda','Valor do pedido','Receita das lojas']:
  for k in [1.0,4.0]: regra(v,k)
folga(50); folga(100)
""",
    "lab12": """
for f in ['Normal','Cauda à direita','Cauda à esquerda','Uniforme','Dois picos','Caudas pesadas']:
  for n in [30,20000]: formas(f,n)
extremo(10000)
for k in ANS: anscombe(k,True)
for v in ['receita_mil','receita_m2','receita_por_func','kwh_m2']:
  for c in [700,900,1100,1300]: porte(v,c)
""",
    "lab13": """
olho(1.0,10,True,1); olho(-1.0,500,False,30); isolado(0,20); isolado(20,20)
for a in [-2.0,0.0,2.0]: simpson(a,-10.0); simpson(a,10.0)
coincidencias(5,12,True,1); coincidencias(60,120,False,40)
for e in ['Todos os meses','Jan. a out.','Nov. e dez.']:
  for c in ['Nada','Loja','Área']: marketing(e,c)
""",
    "lab14": """
reta(2.8,1.4); reta(0.0,-1.0); extremo(12.0,0.0); prever(0); prever(120); prever(30); ranking('Área'); ranking('Nenhuma')
""",
    "lab15": """
nuvem(10,150); nuvem(288,10); erro_padrao(10,200,1.0); erro_padrao(500,10,12.0); acaso(500,15); acaso(5000,288); cobertura(10,80); cobertura(200,99)
""",
    "lab16": """
import itertools
for a in itertools.product([False,True],repeat=5): modelo(*a)
ruido(0,50,1); ruido(40,50,2); ruido(40,288,3); cenario(0,300,True); cenario(60,2500,False); cenario(30,800,False); avaliacao('Só marketing'); avaliacao('Marketing, área e época')
""",
    "lab17": """
for t in ['Nenhum','Curva','Funil','Dependência','Caudas pesadas']:
  for f in [0,2.5,5.0]: defeito(t,f)
for r in range(1,21): adivinhe(r,True)
influente(2.5,0.0); influente(18.0,18.0)
for m_ in ['Original','Com interação','Log da receita']:
  for e in ['Usuais','Robustos (HC3)','Agrupados por loja']: tratamento(m_,e)
""",
    "lab18": """
import itertools
gemeos(0,30); gemeos(.98,1000); gemeos(.96,60)
for a in itertools.product([False,True],repeat=3): escolha(*a)
sobreajuste(0,1); sobreajuste(100,10)
""",
    "lab19": """
moldar(-3.0,2.0,True); moldar(3.0,-2.0,False); moldar(.58,-.54,False); conversor(.01,.1); conversor(.99,5.0); cliente(1,5,1,True); cliente(5,0,120,False); calibracao(3); calibracao(15)
""",
    "lab20": """
corte_matriz(.05); corte_matriz(.80); corte_matriz(.2); corte_dinheiro(100,50,10); corte_dinheiro(5,1000,100); corte_dinheiro(30,150,50); corte_dinheiro(30,300,50)
for v in ['Completo','Só satisfação','Só idade']: roc(v)
for g in G: equidade(g,.05); equidade(g,.6); equidade(g,.2)
""",
    "lab21": """
for c in ['Posição','Comprimento','Ângulo','Área']: experimento(c,1,50,False); experimento(c,5,100,True)
resultado()
for d in ['Cor','Forma','Cor e forma']: busca(d,10,1); busca(d,200,20)
for t in ['Tabela','Pontos iguais, valor na cor','Barras']:
  for o in [0,1]: representacao(t,o,o)
""",
    "lab22": """
T, F = True, False
for r in [F,T]:
  grafico7(T,T,T,3,T,T,r); grafico7(F,F,F,0,F,F,r)
mensagem('a','b','Loja'); mensagem('','','Nenhum'); tabela('Do sistema'); tabela('Para gente')
""",
    "lab23": """
for p in PERGUNTAS:
  for g in ['Barras','Linha','Pizza','Dispersão','Histograma']: seletor(p,g)
for e in ['Categorias','Meses']:
  for t_ in ['Linha','Barras']: embaralhar(e,t_,0); embaralhar(e,t_,7)
for q in ['Tudo junto','Quadrinhos','Destaque em L03']: quadros(q,True,12); quadros(q,False,3)
""",
    "lab24": """
for t in ['Barras','Linha']: eixo(0.0,t); eixo(62.5,t)
for k in [1,3,12,14]: suaviza(k,False); suaviza(k,True)
for b in BASES: base100('L01','L02',b)
base100('L03','L03',BASES[0])
for m in range(1,13): anos('Rede',m); anos('L07',m)
""",
    "lab25": """
for k in [3,24,100]:
  for e in ['Log','Linear']: classes(k,e,'Todas'); classes(k,e,'Móveis' if 'Móveis' in set(ped.categoria) else ped.categoria[0])
for f in ['Histogramas','Violino','Boxplot','Acumulada']:
  for g in ['categoria','canal']:
    for v in ['valor_total','prazo_entrega_dias']: retratos(f,g,v,True); retratos(f,g,v,False)
frete(100); frete(3000); morros(0.0,5,50); morros(20.0,95,2000)
""",
    "lab26": """
for t in ['Barra da média','Boxplot','Violino','Pontos']:
  for g in ['canal','categoria']: compara(t,g,'prazo_entrega_dias',True); compara(t,g,'valor_total',False)
for m in ['Só boxplot','Histograma','Violino']: escondido(0.0,m); escondido(14.0,m)
tamanho(3,1); tamanho(240,30)
for t in ['Desvio-padrão','Erro-padrão','IC de 95%']: barras_erro(t,5); barras_erro(t,100)
""",
    "lab27": """
nuvem(.05,2,.4); nuvem(1.0,14,0.0)
for v in ['Receita (R$ mil)','Desvio da média da loja (%)','Desvio da média do trimestre (%)','Mesmo trimestre do ano anterior (%)']:
  for p in ['Sequencial','Divergente','Arco-íris']: calor(v,p,True,True); calor(v,p,False,False)
dia_mes('Contagem'); dia_mes('Pedidos por dia'); acaso(0); acaso(30)
for m in ['Área','Raio']: bolhas(m,True); bolhas(m,False)
""",
    "lab28": """
testar('#87B7FE','#FFFFFF'); testar('azul','#FFF'); testar('#000000','#000000')
for p in PALETAS:
  for v in ['Visão típica','Deuteranopia','Protanopia','Tons de cinza']: daltonismo(p,v,False); daltonismo(p,v,True)
enganoso(21,24,4.8,True,False,'x'); enganoso(24,1,0.0,False,True,'x'); enganoso(5,5,2.0,True,False,''); dois_eixos(0,600,7,14); dois_eixos(220,280,0,60)
""",
    "lab29": """
for d in ['Aplicativo','Site','Loja','Nenhum']: foco(d,'x',True,True); foco(d,'x',False,False)
for c_ in ['Aplicativo','Site','Loja']: anotar(c_,1,'a'); anotar(c_,4,'')
for a_ in ['Atraso faz o cliente cancelar','Quem sofre atraso dá nota baixa','O aplicativo demora mais que o site','O aplicativo atrasa mais que o site']: frase(a_)
roteiro({'Público':'','Pedido':'x'})
""",
    "lab30": """
cartoes(0); cartoes(40); media_taxas(0,0); media_taxas(60,40)
for c_ in ['Aplicativo','Site','Loja']: promessa(1,0.0,c_); promessa(30,5.0,c_)
metas(0); metas(12); ficha({'a':''})
""",
    "lab31": """
for i in range(len(BLOCOS)): mover(i,11,12,12,6); mover(i,0,0,1,1)
celular(RUIM); assert conferir(BLOCOS)==[]
""",
    "lab32": """
for i in ['Cancelamento (%)','Satisfação 4 ou 5 (%)','Renda média (R$)']:
  for m in ['Uma linha por pedido (depois da junção)','Clientes que compraram em 2025','Uma linha por cliente (cadastro)']: granularidade(i,m)
for p in ['canal','categoria','cidade','mes']: tabela(p)
""",
    "lab33": """
for a in CAN:
  for b in CAT:
    for d in CID: filtrar(a,b,d,True)
filtrar('Todos','Todos','Todos',False)
for p in ['canal, categoria e cidade','canal e cidade','categoria e cidade','canal']: funil(1,p); funil(100,p)
sorteio(1); sorteio(50); denominador('Loja'); denominador('Site')
""",
    "lab34": """
versao('Diretora'); versao('Analista'); comando('um cliente',6,False,False); auditar(''); auditar('2.630.385,50 e 10,7%.')
""",
    "lab35": """
verificar(base,{}); priorizar([('x',3,5,False)]); revisar_conclusao({})
""",
}
