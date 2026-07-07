# crie um dicionário que relacione os números de 1 a 5 aos seus respectivos quadrados.
# usar for foi opcional para criar automático o dicionário
quadrados = {}

for numero in range(1,6):
    quadrados[numero] = numero ** 2

print(quadrados)