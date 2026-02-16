notas = [] 

while True:
    entrada = input("Digite a nota do aluno (ou -1 para encerrar): ")
    try:
        nota = float(entrada)
    except ValueError:
        print("Entrada inválida. Digite um número.")
        continue

    if nota == -1:
        break
    else:
        notas.append(nota)

if len(notas) == 0:
    print("Não há dados para calcular.")
else:
    quantidade = len(notas)
    media = sum(notas) / quantidade
    maior = max(notas)
    menor = min(notas)

    print("\n--- Estatísticas ---")
    print(f"Quantidade de notas: {quantidade}")
    print(f"Média das notas: {media:.2f}")
    print(f"Maior nota: {maior}")
    print(f"Menor nota: {menor}")
