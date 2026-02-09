import random

meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "n": "significa Não",
            "s": "significa Sim",
            "pq": "Singnifica qualquer um dos 4 porques",
            "gg": "significa good game, que em portugues significaria boa jogada ou bom jogo",
            "sigma": "alguém que farma muita aura e faz mewing",
            }

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict[word])
else:
    # O que devemos fazer se a palavra não for encontrada?
    print("Palavra não encontrada")
