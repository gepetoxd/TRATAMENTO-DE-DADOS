preco = float(input("Digite o preço da mercadoria: "))
desconto_percentual = float(input("Digite o percentual de desconto: "))

desconto = preco * desconto_percentual / 100
preco_final = preco - desconto

print("Valor do desconto:", desconto)
print("Preço a pagar:", preco_final)
