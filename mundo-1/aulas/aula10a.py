nome = str(input("Qual é o seu nome? "))
if nome == "Matheus":
    print("que nome lindo voce tem")
else:
    print("seu nome é tão normal")
print("Bom dia, {}!".format(nome))


n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
media = n1 + n2 / 2
print("a sua média foi {:.1f}".format(media))

if media >= 6.0:
    print("sua média foi boa, parabens!")
else:
    print("sua média foi ruim, estude mais!")
    