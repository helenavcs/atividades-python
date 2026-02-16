celsius = float(input("Digite a temperatura em graus Celsius: "))

fahrenheit = celsius * 9/5 + 32

print(f"Temperatura em Fahrenheit: {fahrenheit:.2f}")

if celsius < 0:
    print("Abaixo do ponto de congelamento da água.")
