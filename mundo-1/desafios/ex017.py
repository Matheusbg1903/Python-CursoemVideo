'''017: Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa'''
import math
cat_opos = float(input('Comprimento do cateto oposto: '))
cat_adja = float(input('Comprimento do cateto adjacente: ')) 

hip = math.hypot(cat_opos, cat_adja)
print('A hipotenusa vai medir{:.2f}'.format(hip))