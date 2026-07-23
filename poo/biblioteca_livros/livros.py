#Crie uma classe chamada Livro com um construtor que aceita os parâmetros titulo, autor e ano_publicacao. Inicie um atributo chamado disponivel como True por padrão.
#Na classe Livro, adicione um método especial str que retorna uma mensagem formatada com o título, autor e ano de publicação do livro. Crie duas instâncias da classe Livro e imprima essas instâncias.
#Adicione um método de instância chamado emprestar à classe Livro que define o atributo disponivel como False. Crie uma instância da classe, chame o método emprestar e imprima se o livro está disponível ou não.
#Adicione um método estático chamado verificar_disponibilidade à classe Livro que recebe um ano como parâmetro e retorna uma lista dos livros disponíveis publicados nesse ano.

class Livro:

    livros = []

    def __init__ (self, titulo, autor, ano_publicacao, disponivel = True):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = disponivel
        Livro.livros.append(self)

    def __str__(self):
        return f'Nome: {self.titulo} | Autor: {self.autor} | Ano de Publicação: {self.ano_publicacao}'

    def emprestar (self):
        self.disponivel = not self.disponivel

    @staticmethod
    def verificar_por_ano (ano):
        livros_do_ano = []
        for livro in Livro.livros:
            if livro.ano_publicacao == ano and livro.disponivel == True:
                livros_do_ano.append(livro)
        return livros_do_ano

    
        


