import random
import math

def getSoma(conjunto, subconjunto):
    somaAtual = 0
    if len(conjunto) != len(subconjunto):
        return -1
    for i in range(0, len(subconjunto)):
        somaAtual += conjunto[i] * int(subconjunto[i])
    return somaAtual

def getObjetivo(conjunto, subconjunto, alvo):
    soma = getSoma(conjunto, subconjunto)
    return soma if soma <= alvo else -soma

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

def getDifBits(mAtual, mProxima):
    diferenca = 0
    if len(mAtual) != len(mProxima):
        return len(mAtual) + 1
    for i in range(0, len(mAtual)):
        if mAtual[i] != mProxima[i]:
            diferenca += 1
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
    # Transição linear de 100 para 0
    temp = 100 * (1 - i / (tamanho - 1)) if tamanho > 1 else 100
    T.append(temp)
  return T

def simulatedAnnealing(conjunto, alvo, tamanhoAgenda):
    mAtual, sAtual, vAtual = geraEstadoAleatorio(conjunto, alvo)
    mMelhor, sMelhor, vMelhor = mAtual, sAtual, vAtual
    T = geraAgenda(tamanhoAgenda)
    for t in T:
        if t == 0:
            break 
        nBits = int((len(conjunto)*t)/100)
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

import csv
import ast

def print_progress_bar(iteration, total, prefix='', suffix='', decimals=1, length=50, fill='█', printEnd="\r"):
    percent = ("{0:." + str(decimals) + "f}").format(100 * (iteration / float(total)))
    filledLength = int(length * iteration // total)
    bar = fill * filledLength + '-' * (length - filledLength)
    print(f'\r{prefix} |{bar}| {percent}% {suffix}', end=printEnd)
    if iteration == total: 
        print()

with open('tabela.csv', mode='r', encoding='utf-8') as arquivo_csv:
    linhas = [linha.strip() for linha in arquivo_csv if linha.strip()]

total_linhas = len(linhas)

with open("simulatedAnnealing.txt", "w", encoding="utf-8") as arquivo_saida:
    print_progress_bar(0, total_linhas, prefix='Progresso:', suffix='Completo', length=50)
    for i, linha in enumerate(linhas):
        primeira_virgula = linha.find(',')
        target_str = linha[:primeira_virgula]
        conjunto_str = linha[primeira_virgula+1:]

        target = int(target_str)
        conjunto = ast.literal_eval(conjunto_str)

        subconjunto_resposta, soma_resultado = simulatedAnnealing(conjunto, target, 5000)
        arquivo_saida.write(f"{soma_resultado}, {subconjunto_resposta}\n")
        print_progress_bar(i + 1, total_linhas, prefix='Progresso:', suffix='Completo', length=50)

print("\nProcessamento concluído. Verifique o arquivo 'simulatedAnnealing.txt'.")