import random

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

with open("hillClimb.txt", "w", encoding="utf-8") as arquivo_saida:
    print_progress_bar(0, total_linhas, prefix='Progresso:', suffix='Completo', length=50)
    for i, linha in enumerate(linhas):
        primeira_virgula = linha.find(',')
        target_str = linha[:primeira_virgula]
        conjunto_str = linha[primeira_virgula+1:]
        
        target = int(target_str)
        conjunto = ast.literal_eval(conjunto_str)
        
        subconjunto_resposta, soma_resultado = subidaDeEncosta(conjunto, target)
        arquivo_saida.write(f"{soma_resultado}, {subconjunto_resposta}\n")
        print_progress_bar(i + 1, total_linhas, prefix='Progresso:', suffix='Completo', length=50)

print("\nProcessamento concluído. Verifique o arquivo 'hillClimb.txt'.")