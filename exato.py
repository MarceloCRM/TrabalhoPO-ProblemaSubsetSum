import ast

def calcV(conjunto, target, vet):
  valor = 0
  peso = 0
  for i in vet:
    valor = valor + conjunto[i]
    peso = peso + conjunto[i]
  return valor if peso <= target else valor * (-1)

def divEConq(conjunto, target, a, vet):
  if a == len(conjunto):
    return vet
  else:
    l = vet[:a]
    r = vet[:a]
    r.append(a)
    vetl = divEConq(conjunto, target, a+1, l)
    vetr = divEConq(conjunto, target, a+1, r)
    vl = calcV(conjunto, target, vetl)
    vr = calcV(conjunto, target, vetr)
    return vetl if vl > vr else vetr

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

with open("exato.txt", "w", encoding="utf-8") as arquivo_saida:
    print_progress_bar(0, total_linhas, prefix='Progresso:', suffix='Completo', length=50)
    for i, linha in enumerate(linhas):
        primeira_virgula = linha.find(',')
        target_str = linha[:primeira_virgula]
        conjunto_str = linha[primeira_virgula+1:]

        target = int(target_str)
        conjunto = ast.literal_eval(conjunto_str)

        vet_resultado = divEConq(conjunto, target, 0, [])
        valores_subconjunto = [conjunto[idx] for idx in vet_resultado]
        soma_atingida = calcV(conjunto, target, vet_resultado)
        
        arquivo_saida.write(f"{soma_atingida}, {valores_subconjunto}\n")
        print_progress_bar(i + 1, total_linhas, prefix='Progresso:', suffix='Completo', length=50)

print("\nProcessamento concluído. Verifique o arquivo 'exato.txt'.")
