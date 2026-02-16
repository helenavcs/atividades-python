produtos = {
    "arroz": (5.50, 20),
    "feijao": (7.20, 15),
    "macarrao": (4.00, 30),
    "oleo": (6.00, 10),
    "cafe": (12.50, 8)
}

nome = input("Digite o nome do produto: ").lower()

if nome in produtos:
    preco, estoque = produtos[nome]
    print(f"Produto: {nome}")
    print(f"Preço: R$ {preco:.2f}")
    print(f"Quantidade em estoque: {estoque}")
else:
    print("Produto não encontrado no catálogo.")

valor_total = 0
for preco, estoque in produtos.values():
    valor_total += preco * estoque

print(f"\nValor total em estoque: R$ {valor_total:.2f}")
