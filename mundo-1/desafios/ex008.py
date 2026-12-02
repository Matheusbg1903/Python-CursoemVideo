'''008: Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.'''

metros = float(input('Uma distância em metros: '))

print('A medida de {}m corresponde a')
print('{}km'.format(metros/1000))
print('{}hm'.format(metros/100))
print('{}dam'.format(metros/10))
print('{}dm'.format(metros*10))
print('{}cm'.format(metros*100))
print('{}mm'.format(metros*1000))