'''
031: Faça um programa que pergunte a distância de uma viagem em Km. Calcule o preço da passagem
cobrando R$0,50 por Km para viagens de até 200km e R$0,45 para viagens mais longas.
'''

dist_viagem = int(input('Qual a distância da sua viagem? '))
print('Você está prestes a começar uma viagem de {}.0km'.format(dist_viagem))

if dist_viagem <= 200:
    custo = dist_viagem * 0.50
else: 
    custo = dist_viagem * 0.45
print("E o preço da sua viagem será de R${:.2f}".format(custo))