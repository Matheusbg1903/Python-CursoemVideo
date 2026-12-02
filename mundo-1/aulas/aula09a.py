#Exibir a letra partindo a contagem de 0
frase = '    Curso em Vídeo Python      '
print(frase[3])
#retorna a 4 letra

#Exibir somente o que está no intervalo 
print(frase[3:13:2])

'''
caso o inicio não seja declarado mostra a frase do começo até a marcação
caso o final não seja declarado mostra a frase da marcação até o final
'''

print(frase.count('o')) #conta quantas vezes determinado caractere aparece na string
print(len(frase)) #conta a quantidade de caracteres na string
print(frase.upper()) #coloca a frase em caixa alta
print(frase.lower()) #coloca a frase em caixa baixa
print(frase.strip) #remove os espaços 'adicionais'
print(frase.replace('Python', 'Android')) #substitui uma string pela outra
print('Curso' in frase) #verifica se a palavra está dentro da variável
print(frase.find ('em')) #localiza a posição da palavra dentro da variável
  

print(frase.split()) # Transforma a frase em uma lista python
dividido = (frase.split())
print(dividido[2]) # Mostra determinado item da lista
