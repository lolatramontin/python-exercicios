lista_media = [1, 5, 10, 15, 20, 25, 30, 35]
length = len(lista_media)
soma_media = 0
media = 0
for numero in lista_media:
    try:
        soma_media += numero
        media = soma_media / length
    except length == 0:
        print("A lista está vazia.")

print(f"A média dos números da lista é: {media}")
