class CalculadoraFinanceira:
    def __init__(self):
        pass

    def mostrar_boas_vindas(self):
        print("Bem-vindo(a) à Calculadora Financeira!")

    def calcular_juros(self, valor, taxa):
        return valor * taxa / 100

    def calcular_total(self, valor, taxa):
        juros = self.calcular_juros(valor, taxa)
        return valor + juros

    def dobrar_valor(self, valor):
        return valor * 2


if __name__ == "__main__":
    calc = CalculadoraFinanceira()
    calc.mostrar_boas_vindas()

    while True:
        print("\nEscolha uma opção:")
        print("1 - Calcular juros")
        print("2 - Calcular total com juros")
        print("3 - Dobrar valor")
        print("4 - Sair")

        opcao = input("Digite o número da opção desejada: ")

        if opcao == "1":
            valor = float(input("Digite o valor: "))
            taxa = float(input("Digite a taxa (%): "))
            juros = calc.calcular_juros(valor, taxa)
            print(f"Juros sobre R${valor:.2f} a {taxa}%: R${juros:.2f}")

        elif opcao == "2":
            valor = float(input("Digite o valor: "))
            taxa = float(input("Digite a taxa (%): "))
            total = calc.calcular_total(valor, taxa)
            print(f"Total com juros: R${total:.2f}")

        elif opcao == "3":
            valor = float(input("Digite o valor: "))
            dobro = calc.dobrar_valor(valor)
            print(f"O dobro de R${valor:.2f} é R${dobro:.2f}")

        elif opcao == "4":
            print("Encerrando a calculadora. Até logo!")
            break

        else:
            print("Opção inválida. Tente novamente.")
