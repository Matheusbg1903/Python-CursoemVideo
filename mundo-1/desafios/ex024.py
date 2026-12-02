'''
024: Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com nome "Santo"
'''

cidade = str(input('Em que cidade você nasceu? ')).strip()
print(cidade[:5].upper() == 'Santo')