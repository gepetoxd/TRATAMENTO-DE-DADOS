valor_casa = float(input("Digite aqui o valor da casa: "))
salario = float(input("Digite aqui o salário: "))
anos = int(input("Digite aqui a quantidade de anos para pagar: "))

meses = anos * 12
prestacao = valor_casa / meses
limite = salario * 0.30

if prestacao <= limite:
    print("Empréstimo aprovado")
else:
    print("Empréstimo negado")

print("Valor da prestação mensal:", prestacao)

