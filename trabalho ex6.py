#Inicializações
total_recurso = 0
maior_num_multas = 0
carteira_recordista = ""

while True:
    nome = input("\nDigite o nome do motorista (ou'fim' para encerrar): ")
    if nome.lower() == "fim": # condição de parada
        break

    carteira = int(input("Digite o numero da carteira de motorista: "))
    num_multas = int(input("Digite o numero de multas: "))

    vldivida = 0 # Reinicia o valor da divida
    n = 1 # Reinicia o contador de multas

    # Laço para ler o valor de cada multa
    while n <= num_multas:
        vlmultas = float(input("Digite o valor da multa: R$ "))
        vldivida = vldivida + vlmultas
        
        n = n + 1

    print("\nO motorista ", nome, " deve R$ ", vldivida, "\n")

    # Atualizar o total geral
    total_recurso = total_recurso + vldivida

    # Verificar quem tem mais multas
    if num_multas > maior_num_multas:
        maior_num_multas = num_multas
        carteira_recordista = carteira
# Resultados finais
print("\n__________________________________\n")
print("Total arrecadado com multas: R$ ", total_recurso)
print("Carteira com maior numero de multas: ", carteira_recordista)
