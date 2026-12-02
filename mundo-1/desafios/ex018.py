'''018: Faça um programa que leiaum ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo'''
import math

ang = float(input('Digite o ângulo que voce deseja: '))
seno = math.sin(math.radians(ang))
print('o ângulo de {} tem o SENO de {:.2f}'.format(ang, seno))
cosseno = math.cos(math.radians(ang))
print('o ângulo de {} tem o COSSENO de {:.2f}'.format(ang, cosseno))
tangente = math.tan(math.radians(ang))
print('O Ângulo de {} tem a TANGENTE de {:.2f}'.format(ang, tangente))