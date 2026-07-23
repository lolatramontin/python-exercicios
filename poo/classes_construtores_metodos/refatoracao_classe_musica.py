class Musica:

    musicas = []

    def __init__ (self, nome, artista, duracao):
        self.nome = nome
        self.artista = artista
        self.duracao = duracao
        Musica.musicas.append(self)

    def __str__ (self):
        return f'{self.nome} por {self.artista} | {self.duracao}s'
    
    def listarMusicas():
        for musica in Musica.musicas:
            print(musica)

musica_rock = Musica ('Wasting Love', 'Iron Maiden', 547)
musica_pop = Musica ('Making The Bed', 'Olivia Rodrigo', 319)
musica_rap = Musica ('Trust Nobody', 'Hippie Sabotage', 346)

Musica.listarMusicas()