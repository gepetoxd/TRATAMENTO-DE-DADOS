km = float(input("Digite a quantidade de km rodados: "))
dias = int(input("Digite a quantidade de dias alugados: "))

preco = (dias * 60) + (km * 0.15)
print("Preço total a pagar: R$", preco)
