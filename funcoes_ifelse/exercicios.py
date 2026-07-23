# numero = int(input("Insira um número inteiro: "))

# def verificar_numero():
#     if numero % 2 == 0:
#         print("O número é par.")
#     else:
#         print("O número é ímpar.")

# verificar_numero()

# idade_usuario = int(input("Qual a sua idade?\n"))

# def classificar_usuario():
#     if 0 <= idade_usuario and idade_usuario <= 12:
#         print("Criança")
#     elif 13 <= idade_usuario and idade_usuario <= 18:
#         print("Adolescente")
#     else:
#         print("Adulto")

# classificar_usuario()

# nome_usuario = input("Insira um nome de usuário: ")
# senha = input("Defina uma senha: ")

# def verificacao():
#     if nome_usuario == "lolatramontin" and senha == "adeus321":
#         print("Acesso permitido!")
#     else:
#         print("Acesso negado!")

# verificacao()

coordenada_x = float(input("Insira a coordenada X: "))
coordenada_y = float(input("Insira a coordenada Y: "))

def localizacao_nos_quadrantes():
    if coordenada_x > 0 and coordenada_y > 0:
        print("Primeiro Quadrante")
    elif coordenada_x < 0 and coordenada_y > 0:
        print("Segundo Quadrante")
    elif coordenada_x < 0 and coordenada_y < 0:
        print("Terceiro Quadrante")
    elif coordenada_x > 0 and coordenada_y < 0:
        print ("Quarto Quadrante")
    else:
        print ("O ponto está localizado no eixo.")

localizacao_nos_quadrantes()