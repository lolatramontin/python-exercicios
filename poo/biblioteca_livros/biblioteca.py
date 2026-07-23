#Crie um arquivo chamado biblioteca.py e importe a classe Livro neste arquivo.
#No arquivo biblioteca.py, empreste o livro chamando o método emprestar e imprima se o livro está disponível ou não após o empréstimo.
#No arquivo biblioteca.py, utilize o método estático verificar_disponibilidade para obter a lista de livros disponíveis publicados em um ano específico.

from livros import Livro

livro1 = Livro('Outsider', 'Stephen King', 2018)
livro2 = Livro('Amor, Teoricamente', 'Ali Hazelwood', 2023)
livro3 = Livro('Aniquilação', 'Jeff VanderMeer', 2014)
livro4 = Livro('Livro 4', 'Jeff VanderMeer', 2014)
livro5 = Livro('Livro 5', 'Jeff VanderMeer', 2014)

livro1.emprestar()

print(livro1)
print(livro1.disponivel)

livros_2014 = Livro.verificar_por_ano(2014)

for livro in livros_2014:
    print(livro)

