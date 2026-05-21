import csv

def FirstFit(set, target):
    sum = 0
    newSet = []
    for i in set:
        if sum == target:
            return sum,  newSet
        
        elif sum < target:
            if (i + sum) < target:
                newSet.append(i)
                sum += i

    return sum, newSet


target = 0
v = []

with open(f'tabela.csv', mode='r', encoding='utf-8') as arquivo:
        leitor = csv.reader(arquivo)
        
    
            
    

    # with open("desempenho.txt", "a", encoding="utf-8") as arquivo:
    #     arquivo.write(f"---------------------------ARQUIVO f{l} - FirstFit------------------------------\n")
    #     arquivo.write(str(valores) + "\n")
    #     arquivo.write(str(mochila) + "\n")
    #     arquivo.write("valor: " + str(valor) + "\n")
    #     arquivo.write("Capacidade: " + str(capacidade) + "\n")
    #     arquivo.write("O peso é: " + str(peso) + "\n")
    #     arquivo.write("\n")