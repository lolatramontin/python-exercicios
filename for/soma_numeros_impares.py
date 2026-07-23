soma_numeros_impares = 0

for numero in range(11):
    if numero % 2 != 0:
        soma_numeros_impares += numero

print(f"A soma dos números ímpares é {soma_numeros_impares}")
