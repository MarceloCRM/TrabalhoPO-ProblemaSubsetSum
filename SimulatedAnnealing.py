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
    retSubconjunto, retSoma, retObjetivo = geraEstadoAleatorio(conjunto, alvo)
    while getDifBits(mAtual, retSubconjunto) > temperatura:
      retSubconjunto, retSoma, retObjetivo = geraEstadoAleatorio(conjunto, alvo)
    return retSubconjunto, retSoma, retObjetivo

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

print(simulatedAnnealing([3, 7, 8, 12, 15, 18], 26, 100))