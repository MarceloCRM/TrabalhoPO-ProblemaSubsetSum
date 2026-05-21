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

print(subidaDeEncosta([3, 7, 8, 12, 15, 18], 26))