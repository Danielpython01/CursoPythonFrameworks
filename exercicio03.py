from os import system as limptela
limptela("cls")
print("\n")
numero = int(input("Digite um número inteiro: "))


e_par = (numero % 2) == 0

print(f"O número {numero} é par? {e_par}")