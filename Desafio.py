import os

def limpar_console():
    os.system('cls' if os.name == 'nt' else 'clear')

name = str(input("Digite o nome da Filial: "))
coleta_valores = []

while True:
    valor = float(input("Digite valor de venda: "))
    coleta_valores.append(valor)
          
    x = int(input("Digite ( 0- Sair ) ou ( 1- Receber outro valor de Venda ): "))

    if x == 1:
        continue
    elif x == 0:
        break
    else:
        print("Número Inválido - Digite ( 0- Sair ) ou ( 1- Continuar )")

def limpar_vendas(lista):
    nova_lista = []

    for valor in lista:
        if 0 < valor < 10000:
            nova_lista.append(valor)

    return nova_lista

def analisar_dados(v):
    fatTotal = sum(v)
    media = sum(v) / len(v)
    return fatTotal, media

lista_limpa = limpar_vendas(coleta_valores)

fatTotal, media = analisar_dados(lista_limpa)

def definir_status(media):
    if media > 5000:
        return "Alta Performance"
    elif 2000 <= media <= 5000:
        return "Performance Estável"
    else:
        return "Performance Crítica"
    
status = definir_status(media)

print("\nRELATÓRIO : ")
print(f"Nome da Filial: {name}")
print(f"Lista limpa: {lista_limpa}")
print(f"Faturamento total: R${fatTotal:.2f}")
print(f"Média: R${media:.2f}")
print(f"Status de Performance: {status}")


    
    



    
