from os import system as limptela
limptela ("cls")
altura = float(input("Digite sua altura em metros (ex: 1.75): "))

if altura >= 1.60:
    print("Entrada permitida no brinquedo! Divirta-se!")
else:
    print("Desculpe, sua altura está abaixo do mínimo permitido.")