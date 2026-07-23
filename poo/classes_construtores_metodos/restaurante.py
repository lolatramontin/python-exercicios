class Restaurante():

    def __init__ (self, nome, categoria, estado = False):
        self.nome = nome
        self.categoria = categoria
        self.estado = estado
         

restaurante_italiano = Restaurante ('Bon Giorno', 'Italiano')

#Acesse o valor do atributo nome da instância restaurante_praca da classe Restaurante.
print(f'Categoria: {restaurante_italiano.categoria}')

#Verifique o valor inicial do atributo ativo para a instância restaurante_praca e exiba uma mensagem informando se o restaurante está ativo ou inativo.
if restaurante_italiano.estado == True:
    print('O restaurante está ativo.')
else:
    print('O restaurante não está ativo.')

#Acesse o valor do atributo de classe categoria diretamente da classe Restaurante e armazene em uma variável chamada categoria.
categoria = restaurante_italiano.categoria

print(categoria)

#Altere o valor do atributo nome para 'Bistrô'.
restaurante_italiano.nome = 'Mamma Mia'

#Crie uma nova instância da classe Restaurante chamada restaurante_pizza com o nome 'Pizza Place' e categoria 'Fast Food'.
restaurante_pizza = Restaurante('Pizza Place', 'Fast Food')

#Verifique se a categoria da instância restaurante_pizza é 'Fast Food'.
print (restaurante_pizza.categoria)

#Mude o estado da instância restaurante_pizza para ativo.
restaurante_pizza.estado = True

