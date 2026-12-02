'''
029: Escreva um programa que leia a velocidade de um carro.
Se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado.
A multa vai custar R$7,00 por cada Km acima do limite
'''
Velocidade_Carro = float(input("Qual é a velocidade atual do carro?" ))
Multa =  (Velocidade_Carro - 80 ) * 7

if Velocidade_Carro >80:
    print("MULTADO! Você excedeu o limite de permitido que é de 80Km/h")
    print("Você deve pagar uma multa de R$ {:.2f}".format(Multa))

print("Tenha um bom dia! Tenha um bom dia, dirija com segurança")