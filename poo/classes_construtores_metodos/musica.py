class Musica:
    nome = ''
    artista = ''
    duracao = int


musica_rock = Musica()
musica_rock.nome = 'Wasting Love'
musica_rock.artista = 'Iron Maiden'
musica_rock.duracao = 5

musica_pop = Musica()
musica_pop.nome = 'Making The Bed'
musica_pop.artista = 'Olivia Rodrigo'
musica_pop.duracao = 3

musica_rap = Musica()
musica_rap.nome = 'Trust Nobody'
musica_rap.artista = 'Hippie Sabotage'
musica_rap.duracao = 4

print(vars(musica_rock))
print(vars(musica_pop))
print(vars(musica_rap))

    