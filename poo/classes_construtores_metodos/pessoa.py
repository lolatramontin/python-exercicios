class Pessoa:

    def __init__(self, nome, idade, profissao):
        self.nome =nome
        self.idade =idade
        self.profissao = profissao

    def __str__(self):
        return f'Nome: {self.nome} | Idade: {self.idade} | Profissão: {self.profissao}'

    def aniversario (self):
        self.idade += 1

    @property
    def saudacao(self):
        return f'Sua profissão é {self.profissao}'
    

lola = Pessoa('Lola', 22, 'Auxiliar')

lola.aniversario()

print(lola)

print(lola.saudacao)



