from os import system as limptela
limptela ("cls")
numero1 = int(input("Digite o primeiro número inteiro, por favor: "))
numero2 = int(input("Digite o segundo: "))

if numero1 > numero2:
    print(f"O número {numero1} é maior que o número {numero2}.")
elif numero2 > numero1:
    print(f"O número {numero2} é maior que o número {numero1}.")
else:
    print("Os dois números são iguais.")
