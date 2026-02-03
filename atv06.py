cigarros_dia = int(input("Quantos cigarros você fuma por dia? "))
anos = int(input("Há quantos anos você fuma? "))

total_cigarros = cigarros_dia * 365 * anos
minutos_perdidos = total_cigarros * 10
dias_perdidos = minutos_perdidos / 1440

print("Dias de vida perdidos:", dias_perdidos)

