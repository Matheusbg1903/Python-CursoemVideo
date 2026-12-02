'''
020: O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos. 
Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada
'''
from random import shuffle
alun1 = input('Primeiro aluno: ')
alun2 = input('Segundo aluno: ')
alun3 = input('Terceiro aluno: ')
alun4 = input('Quarto aluno: ')

lista = [alun1, alun2, alun3, alun4]
shuffle(lista)
print('A ordem de apresentação será: ', lista)