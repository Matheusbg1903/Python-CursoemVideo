'''
028: Faça um programa que faça o computador "pensar" em um número de 0 a 5
e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador. 
O programa deverá escrever na tela se o usuário venceu ou perdeu
'''
import random
num = random.randint(0, 5)
chute = int(input("Em qual número eu pensei? "))

if chute == num:
    print("PARABÉNS! Você conseguiu me vencer")
else:
    print("GANHEI!Eu pensei no número {}".format(num))
