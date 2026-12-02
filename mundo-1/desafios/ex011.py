'''
011: Faça um programa que leia a largura e a altura de uma parede em metros, 
calcule a sua área e a quantidade de tinta necessária para pinta-la,
sabendo que cada litro de tinta pinta uma área de 2m².
'''

largura_parede = float(input('Largura da parede: '))
altura_parede = float(input('Altura da parede: '))
area_parede = largura_parede * altura_parede
litros_tint = area_parede / 2


print('Sua parede tem dimensão de {}x{} e sua área é de {}m².'.format(largura_parede, altura_parede, area_parede))
print('Para pintar essa parede, você precisará de {}l de tinta.'.format(litros_tint))