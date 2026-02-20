import random
from time import sleep
a = random.randint(1,3)
j = int(input("""Bem-vindo ao jogo de pedra/papel/tesoura!
- digite 1: para jogar pedra
- digite 2: para jogar papel
- digite 3 para jogar tesoura!
Digite o seu número:"""))
sleep(1)
print('.')
sleep(1)
print('.')
sleep(1)
print('.')

if a == 1:
    if j == 1:
        print('ambos jogaram PEDRA! é um empate!')
    elif j == 2:
        print('O computador jogou PEDRA, o Jogador PAPEL, PLAYER WINS!')
    elif j == 3:
        print('O computador jogou PEDRA, o Jogador TESOURA, MACHINE WINS!')
    else:
        print('Opa! o jogador fez um sinal de ARMA! jogada inválida!')
elif a == 2:
    if j == 1:
        print('O computador jogou PAPEL, o Jogador PEDRA, MACHINE WINS!')
    elif j == 2:
        print('ambos jogaram PAPEL! é um empate!')
    elif j == 3:
        print('O computador jogou PAPEL, o Jogador TESOURA, PLAYER WINS!')
    else:
        print('Opa! o jogador fez um sinal de ARMA! jogada inválida!')
elif a == 3:
    if j == 1:
        print('O computador jogou TESOURA, o Jogador PEDRA, PLAYER WINS!')
    elif j == 2:
        print('O computador jogou TESOURA, o Jogador PAPEL, MACHINE WINS!')
    elif j == 3:
        print('ambos jogaram TESOURA! é um empate!')
    else:
        print('Opa! o jogador fez um sinal de ARMA! jogada inválida!')