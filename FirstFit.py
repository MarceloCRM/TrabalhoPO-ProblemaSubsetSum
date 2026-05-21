import csv
import ast

def FirstFit(conjunto, target):
    soma = 0
    novo_conjunto = []
    for i in conjunto:
        if soma == target:
            return soma, novo_conjunto
        elif soma < target:
            if (i + soma) <= target:  # Ajustado de '<' para '<=' para permitir que atinja o alvo exatamente
                novo_conjunto.append(i)
                soma += i

    return soma, novo_conjunto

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

with open("firstFit.txt", "w", encoding="utf-8") as arquivo_saida:
    print_progress_bar(0, total_linhas, prefix='Progresso:', suffix='Completo', length=50)
    for i, linha in enumerate(linhas):
        primeira_virgula = linha.find(',')
        target_str = linha[:primeira_virgula]
        conjunto_str = linha[primeira_virgula+1:]
        
        target = int(target_str)
        conjunto = ast.literal_eval(conjunto_str)
        
        soma_resultado, subconjunto_resposta = FirstFit(conjunto, target)
        
        arquivo_saida.write(f"{soma_resultado}, {subconjunto_resposta}\n")
        print_progress_bar(i + 1, total_linhas, prefix='Progresso:', suffix='Completo', length=50)

print("\nProcessamento concluído. Verifique o arquivo 'firstFit.txt'.")
