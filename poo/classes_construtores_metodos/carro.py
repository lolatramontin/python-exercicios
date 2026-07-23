class Carro:

    carros = []

    def __init__ (self, modelo, marca, cor, ano):
        self.modelo = modelo
        self.marca = marca
        self.cor = cor
        self.ano = ano
        Carro.carros.append(self)
    
    def __str__ (self):
        return f'Modelo: {self.modelo} | Marca: {self.marca} | Cor: {self.cor} | Ano: {self.ano}'
    
    def listarCarros():
        for carro in Carro.carros:
            print(carro)

carro_do_fernando = Carro('Lancer', 'Mitsubishi', 'Branco', 2013)
carro_da_mae = Carro('Onix', 'Chevrolet', 'Preto', 2016)
carro_do_pai = Carro('T-cross', 'Volkswagen', 'Branco', 2021)

Carro.listarCarros()