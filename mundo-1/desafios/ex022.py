'''
022: Crie um programa que leia o nome completo de uma pessoae mostre:
--> O nome completo com todas as letras maiúsculas e minúsculas
--> Quantas letras ao todo (sem considerar espaços)
--> Quantas letras tem o primeiro nome
'''
name = str(input('Digite seu nome completo: ')).strip()
first_name = (name.split())

print('Analisando seu nome...')
print('Seu nome em maiúsculas: ', (name.upper()))
print('Seu nome em minúsculas: ', (name.lower()))
print('Seu nome tem ao todo {} letras'.format(len(name) - name.count(' ')))
print('Seu primeiro nome é {} e ele tem {} letras'.format(first_name[0], len(first_name[0])))