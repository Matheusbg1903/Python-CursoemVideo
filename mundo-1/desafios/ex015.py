'''
015:Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado.
Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 ppor Km rodados
'''
dias = int(input('Quantos dias alugados? '))
Km = float(input('Quantos Km rodados? '))
total_dias = dias * 60
 
total_km = Km * 0.15
total = total_dias + total_km

print('o total a pagar é R${:.2f}'.format(total))