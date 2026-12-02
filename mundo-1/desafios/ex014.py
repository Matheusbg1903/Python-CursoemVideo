'''014: Escreva um programa que converta uma temperatura digitada em °C e converta para  °F'''

temp  = float(input('Informe a temperatura em °C: '))
conver = 9 * temp / 5 + 32

print('A temperatura de {}°C corresponde a {:.1f}°F'.format(temp, conver))