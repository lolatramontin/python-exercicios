#escreva um código que conte a frequência de cada palavra em uma frase utilizando um dicionário.

frase = 'mariana contra três mariana contra três é um é dois é três'

palavras = frase.split()

print(palavras)

frequencia = {}

for palavra in palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1

print(frequencia)