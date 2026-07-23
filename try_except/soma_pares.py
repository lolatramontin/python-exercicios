
numeros_pares = [2, 4, 6, 8, 10]
soma_pares = 0

for numero in numeros_pares:
    try:
        soma_pares += numero
    except TypeError:
        print(f"'{numero} não é um número e foi ignorado")

print(soma_pares)
