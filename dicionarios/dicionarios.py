pessoas = {'satorugojo':{'nome':'Satoru Gojo', 'idade':28, 'profissao':'Feiticeiro Mais Forte'},
           'sukunaryomen':{'nome':'Sukuna Ryomen', 'idade':1000, 'profissao':'Rei das Maldições'},
           'tojifushiguro':{'nome':'Toji Fushiguro', 'idade':30, 'profissao':'Assassino de Aluguel'}}

pessoas['satorugojo']['idade'] = 29

print (pessoas)
#atualizando um item no dicionario

pessoas['satorugojo']['nivel'] = 'Especial'

print(pessoas)
#adicionando um item no dicionario

del pessoas ['tojifushiguro']['profissao']
# pessoas['tojifushiguro'].pop('profissao)
#deletando um item do dicionario

#del pessoas['sukunaryomen']
#remove uma pessoa inteira

print(pessoas)


# crie um dicionário e verifique se uma chave específica existe dentro desse dicionário.
if "idade" in pessoas['satorugojo']:
    print("Existe")
else:
    print("Não existe")

