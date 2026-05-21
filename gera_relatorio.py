import ast
import time
import random
import math
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

# --- Funções dos Algoritmos ---

# First Fit
def FirstFit(conjunto, target):
    soma = 0
    novo_conjunto = []
    for i in conjunto:
        if soma == target:
            return soma, novo_conjunto
        elif soma < target:
            if (i + soma) <= target:
                novo_conjunto.append(i)
                soma += i
    return soma, novo_conjunto

# Hill Climbing
def getSoma(conjunto, subconjunto):
    somaAtual = 0
    if len(conjunto) != len(subconjunto): return -1
    for i in range(0, len(subconjunto)):
        somaAtual += conjunto[i] * int(subconjunto[i])
    return somaAtual

def getObjetivo(conjunto, subconjunto, alvo):
    soma = getSoma(conjunto, subconjunto)
    return soma if soma <= alvo else -soma

def geraEstadoInicial(conjunto, alvo):
    estadoAtual = random.randint(0, (2 ** len(conjunto)) - 1)
    mAtual = bin(estadoAtual)[2:].zfill(len(conjunto))
    sAtual = getSoma(conjunto, mAtual)
    while sAtual > alvo:
        estadoAtual = random.randint(0, (2 ** len(conjunto)) - 1)
        mAtual = bin(estadoAtual)[2:].zfill(len(conjunto))
        sAtual = getSoma(conjunto, mAtual)
    vAtual = getObjetivo(conjunto, mAtual, alvo)
    return mAtual, sAtual, vAtual

def melhorVizinho(mAtual, conjunto, alvo):
    retSubconjunto = mAtual
    retSoma    = getSoma(conjunto, mAtual)
    retObjetivo   = getObjetivo(conjunto, mAtual, alvo)
    for i in range(0, len(mAtual)):
      tSubconjunto = ""
      for j in range(0, len(mAtual)):
        if i == j:
          tSubconjunto = tSubconjunto + ('0' if mAtual[j] == '1' else '1')
        else:
          tSubconjunto = tSubconjunto + mAtual[j]
      tSoma = getSoma(conjunto, tSubconjunto)
      tObjetivo = getObjetivo(conjunto, tSubconjunto, alvo)
      if tObjetivo > retObjetivo:
        retSubconjunto = tSubconjunto
        retSoma    = tSoma
        retObjetivo   = tObjetivo
    return retSubconjunto, retSoma, retObjetivo

def subidaDeEncosta(conjunto, alvo):
    mAtual, sAtual, vAtual = geraEstadoInicial(conjunto, alvo)
    while True:
        mProxima, sProxima, vProxima = melhorVizinho(mAtual, conjunto, alvo)
        if vProxima > vAtual:
            mAtual, sAtual, vAtual = mProxima, sProxima, vProxima
        else:
            break
    valores_subconjunto = [conjunto[i] for i in range(len(mAtual)) if mAtual[i] == '1']
    return valores_subconjunto, sAtual

# Simulated Annealing
def getDifBits(mAtual, mProxima):
    diferenca = 0
    if len(mAtual) != len(mProxima): return len(mAtual) + 1
    for i in range(0, len(mAtual)):
        if mAtual[i] != mProxima[i]: diferenca += 1
    return diferenca

def geraVizinhoAleatorio(mAtual, conjunto, alvo, temperatura):
    mudar = []
    for i in range(0, temperatura):
        mudar.append(random.randint(0, len(mAtual) - 1))
    mudar = list(set(mudar))
    mudar.sort()
    retSubconjunto = [] 
    for i in range(0, len(mAtual)): 
        if i in mudar:
            retSubconjunto.append('1' if mAtual[i] == '0' else '0')
        else:
            retSubconjunto.append(mAtual[i])    
    retSubconjunto_str = "".join(retSubconjunto)
    retSoma = getSoma(conjunto, retSubconjunto_str)
    retObjetivo = getObjetivo(conjunto, retSubconjunto_str, alvo)
    return retSubconjunto_str, retSoma, retObjetivo

def geraAgenda(tamanho):
  T = []
  for i in range(tamanho):
    temp = 100 * (1 - i / (tamanho - 1)) if tamanho > 1 else 100
    T.append(temp)
  return T

def simulatedAnnealing(conjunto, alvo, tamanhoAgenda):
    mAtual, sAtual, vAtual = geraEstadoAleatorio(conjunto, alvo)
    mMelhor, sMelhor, vMelhor = mAtual, sAtual, vAtual
    T = geraAgenda(tamanhoAgenda)
    for t in T:
        if t == 0: break 
        nBits = int((len(conjunto)*t)/100)
        if nBits == 0: nBits = 1
        mProxima, sProxima, vProxima = geraVizinhoAleatorio(mAtual, conjunto, alvo, nBits)
        if vProxima > vAtual:
            mAtual, sAtual, vAtual = mProxima, sProxima, vProxima
            if vProxima > vMelhor:
                mMelhor, sMelhor, vMelhor = mProxima, sProxima, vProxima
        else:
            y = math.exp((vProxima - vAtual) / t)
            if random.random() < y:
                mAtual, sAtual, vAtual = mProxima, sProxima, vProxima
    valores_subconjunto = [conjunto[i] for i in range(len(mMelhor)) if mMelhor[i] == '1']
    return valores_subconjunto, sMelhor

def geraEstadoAleatorio(conjunto, alvo):
    estadoAtual = random.randint(0, (2 ** len(conjunto)) - 1)
    mAtual = bin(estadoAtual)[2:].zfill(len(conjunto))
    sAtual = getSoma(conjunto, mAtual)
    while sAtual > alvo:
        estadoAtual = random.randint(0, (2 ** len(conjunto)) - 1)
        mAtual = bin(estadoAtual)[2:].zfill(len(conjunto))
        sAtual = getSoma(conjunto, mAtual)
    vAtual = getObjetivo(conjunto, mAtual, alvo)
    return mAtual, sAtual, vAtual

# --- Execução e Coleta de Dados ---
linhas = []
with open('tabela.csv', mode='r', encoding='utf-8') as arquivo_csv:
    for linha in arquivo_csv:
        linha = linha.strip()
        if not linha: continue
        primeira_virgula = linha.find(',')
        target = int(linha[:primeira_virgula])
        conjunto = ast.literal_eval(linha[primeira_virgula+1:])
        linhas.append((target, conjunto))

resultados = []

for idx, (target, conjunto) in enumerate(linhas):
    # First Fit
    t_inicio = time.perf_counter()
    soma_ff, _ = FirstFit(conjunto, target)
    t_ff = (time.perf_counter() - t_inicio) * 1000  # em ms
    
    # Hill Climbing
    t_inicio = time.perf_counter()
    _, soma_hc = subidaDeEncosta(conjunto, target)
    t_hc = (time.perf_counter() - t_inicio) * 1000
    
    # Simulated Annealing
    t_inicio = time.perf_counter()
    _, soma_sa = simulatedAnnealing(conjunto, target, 100)
    t_sa = (time.perf_counter() - t_inicio) * 1000

    resultados.append({
        'instancia': idx + 1,
        'target': target,
        'n': len(conjunto),
        'ff_soma': soma_ff, 'ff_diff': target - soma_ff, 'ff_time': t_ff,
        'hc_soma': soma_hc, 'hc_diff': target - soma_hc, 'hc_time': t_hc,
        'sa_soma': soma_sa, 'sa_diff': target - soma_sa, 'sa_time': t_sa
    })

# --- Geração do Documento DOCX ---
doc = Document()

# Estilos ABNT
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(12)

# Título
titulo = doc.add_heading('Relatório de Análise: Problema Subset Sum', 0)
titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# 1. Tabela Comparativa
doc.add_heading('1. Tabela Comparativa', level=1)
p = doc.add_paragraph("A tabela abaixo apresenta os resultados obtidos pelas três heurísticas abordadas (First Fit, Hill Climbing e Simulated Annealing) ao longo das 10 instâncias analisadas. Os tempos de execução estão dispostos em milissegundos (ms).")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

table = doc.add_table(rows=1, cols=11)
table.style = 'Table Grid'
table.autofit = False

hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Inst.'
hdr_cells[1].text = 'Alvo'
hdr_cells[2].text = 'FF Soma'
hdr_cells[3].text = 'FF Dif'
hdr_cells[4].text = 'FF Tempo'
hdr_cells[5].text = 'HC Soma'
hdr_cells[6].text = 'HC Dif'
hdr_cells[7].text = 'HC Tempo'
hdr_cells[8].text = 'SA Soma'
hdr_cells[9].text = 'SA Dif'
hdr_cells[10].text = 'SA Tempo'

otimos_locais_hc = []

for res in resultados:
    row_cells = table.add_row().cells
    row_cells[0].text = str(res['instancia'])
    row_cells[1].text = str(res['target'])
    row_cells[2].text = str(res['ff_soma'])
    row_cells[3].text = str(res['ff_diff'])
    row_cells[4].text = f"{res['ff_time']:.3f}"
    row_cells[5].text = str(res['hc_soma'])
    row_cells[6].text = str(res['hc_diff'])
    row_cells[7].text = f"{res['hc_time']:.3f}"
    row_cells[8].text = str(res['sa_soma'])
    row_cells[9].text = str(res['sa_diff'])
    row_cells[10].text = f"{res['sa_time']:.3f}"
    
    if res['hc_diff'] > 0:
        otimos_locais_hc.append(str(res['instancia']))

doc.add_paragraph()

# 2. Análise do First Fit
doc.add_heading('2. Análise do First Fit', level=1)
p = doc.add_paragraph("O algoritmo First Fit é uma heurística construtiva de caráter guloso que percorre o conjunto de itens na ordem em que são fornecidos. O ordenamento prévio dos itens exerce uma forte influência no resultado final desta heurística. No modelo implementado, o algoritmo empacota o primeiro item que couber. Caso os dados estivessem previamente ordenados em ordem decrescente (do maior para o menor), o algoritmo tenderia a empacotar itens de maior valor primeiro, frequentemente ocupando o alvo com maior eficiência e reduzindo a fragmentação no início, gerando assim resultados superiores em comparação com o conjunto totalmente desordenado ou em ordem crescente (como costumam aparecer em algumas instâncias).")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

# 3. Ótimos Locais
doc.add_heading('3. Ótimos Locais', level=1)
instancias_txt = ", ".join(otimos_locais_hc) if otimos_locais_hc else "nenhuma das instâncias avaliadas nesta execução específica"
p = doc.add_paragraph(f"A Subida de Encosta (Hill Climbing) é uma busca local que avalia e avança para a melhor solução vizinha imediata, sem mecanismos para aceitar pioras temporárias. Dessa forma, ela possui grande tendência a ficar aprisionada em ótimos locais visíveis. Durante a execução simulada, verificou-se que o algoritmo Hill Climbing ficou preso em ótimos locais (quando a diferença para o alvo não foi zerada, assumindo que a solução ótima atinja o alvo) nas instâncias: {instancias_txt}.")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

# 4. Ajuste de Parâmetros (SA)
doc.add_heading('4. Ajuste de Parâmetros (Simulated Annealing)', level=1)
p = doc.add_paragraph("No algoritmo de Têmpera Simulada (Simulated Annealing), os parâmetros implementados para garantir um balanço eficaz entre tempo de execução e a qualidade de convergência foram:")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
doc.add_paragraph("- Temperatura Inicial: Configurada indiretamente através da função 'geraAgenda', que mapeou as iterações iniciando com valor t = 100, traduzido para uma taxa de perturbação no estado atual (número de bits mutáveis baseados nessa proporção).", style='List Bullet')
doc.add_paragraph("- Temperatura Final: A temperatura decaiu de forma linear de 100 até atingir o limite de convergência t = 0 no final da agenda programada.", style='List Bullet')
doc.add_paragraph("- Taxa de Resfriamento: O decaimento foi linear. Para uma agenda de tamanho 100, aplicou-se a formulação '100 * (1 - i / (tamanho - 1))', permitindo que o algoritmo, nos estágios iniciais, explorasse grandes saltos no espaço de estados e afunilasse nas proximidades da convergência sem estender drasticamente o tempo computacional.", style='List Bullet')

doc.add_paragraph()

# 5. Conclusão
doc.add_heading('5. Conclusão', level=1)
p = doc.add_paragraph("À medida que o tamanho do problema 'n' cresce, os métodos exatos, como a estratégia de força bruta (divisão e conquista), sofrem do fenômeno da explosão combinatória. O algoritmo exato testado avalia o espaço de busca na ordem de O(2^n), o que assegura a optimalidade global garantida (a melhor desvantagem sendo o custo de execução nulo em erro). Todavia, para instâncias robustas (como a última avaliada de 50 itens), calcular mais de um quatrilhão de combinações se torna humanamente e computacionalmente inviável, delineando sua maior desvantagem: a alta complexidade de tempo.")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p = doc.add_paragraph("Em contraponto, as metaheurísticas como Hill Climbing e Simulated Annealing apresentam tempos de execução restritos (polinomiais / limitados pela agenda), provendo escalabilidade essencial. A grande vantagem é que conseguem processar instâncias gigantescas na escala dos milissegundos entregando valores ótimos locais - muitas vezes próximos ou iguais ao alvo real. A desvantagem inerente a essas heurísticas recai sobre a incerteza de convergência global; em casos de busca restrita, elas se retêm em ótimos locais. Com o Simulated Annealing mitigando este defeito pontual com probabilidades variadas, observa-se que, para crescentes de 'n', a abdicação da prova de optimalidade em função de tempo viável em heurísticas é o compromisso mais favorável e realista.")
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.save('Relatorio_SubsetSum.docx')
print("Documento DOCX gerado com sucesso!")
