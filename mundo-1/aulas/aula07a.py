'''nome = str(input('Qual é seu nome? '))
print('Prazer em te conhecer {:^20}!'.format(nome))'''

n1 = int(input('Um valor: '))
n2 = int(input('Outro valor: '))

soma = n1 + n2
multiplicação = n1 * n2
divisão = n1 / n2
divisão_inteira = n1 // n2
potência = n1 ** n2 

print(' A soma é {},\n o produto é {} \n a divisão é {:.2f}'.format(soma, multiplicação, divisão))
print(' A divisão inteira é {} \n e potência {:.2f}'.format(divisão_inteira, potência))