'''023: Faça um programa que leia de 0 a 9999 e mostre na teka cada um dos dígitos separados.'''

num = int(input('Informe um número: '))
unidade = num // 1 % 10
dezena = num // 10 % 10
centena = num // 100 % 10
milhar = num // 1000 % 10

print('analisando número ', num)
print('Unidade: {}'.format(unidade))
print('Dezena: {}'.format(dezena))
print('Centena: {}'.format(centena))
print('Milhar: {}'.format(milhar))