'''
010: Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos Dólares ela pode comprar.
Considere $1,00 = 3,27
'''

dinheiros = float(input('Quanto dinheiro você tem na carteira? R$ '))
dolares = dinheiros / 5.07

print('Com {} você pode comprar US${:.2f}'.format(dinheiros, dolares))