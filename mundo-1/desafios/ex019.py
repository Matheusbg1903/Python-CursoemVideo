'''
019: Um professor quer sortear um dos seus quatro alunos para pagar o quadro. 
Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido
'''
from random import choice
alun1 = input('Primeiro aluno: ')
alun2 = input('Segundo aluno: ')
alun3 = input('Terceiro aluno: ')
alun4 = input('Quarto aluno: ')

lista = [alun1, alun2, alun3, alun4]

escolhido = choice(lista)
print('O aluno escolhido foi {}'.format(escolhido))
