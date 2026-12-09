'''
ex035: Desenvolva um programa que leia um comprimento de 3 retas e diga ao usuário se elas podem ou não formar um triângulo
'''

print('=-=-' *10)
print('Analisador de Triângulos')
print('=-=-' *10)

r1 = int(input('Primeiro segmento: '))
r2 = int(input('Segundo segmento: '))
r3 = int(input('Terceiro segmento: '))

if r1 + r2 >= r3:
    print('Os segmentos acima não podem formar um triângulo')
if r2 + r3 >= r1:
    print('Os segmentos acima não podem formar um triângulo')
if r1 + r3 >= r2:
    print('Os seguimentos acima não podem formar um triângulo')
    
else:
    print('Os seguimentos acima PODEM formar um triângulo')