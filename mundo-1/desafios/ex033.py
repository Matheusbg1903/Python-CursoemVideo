'''
033: Faça um programa que leia 3 números e mostre qual é o maior e qual é o menor.
'''

a = int(input('Primeiro valor: '))
b = int(input('Segundo valor: '))
c = int(input('Terceiro valor: '))

menor = a
if b < a and b < c:
    menor = b
if c < a and c < b:
    menor = c
print('o menor valor é {}'.format(menor))

maior = a
if  b > a and b > c:
    maior = b
if c > a and c > b:
    c = maior
print('o maior valor é {}'.format(maior))