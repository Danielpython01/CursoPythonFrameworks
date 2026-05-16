from os import system as limptela
limptela("cls")
print("\n")

numero = float(input("Digite um número: "))
esta_no_intervalo = numero > 10 and numero < 20
print(f"O número está entre 10 e 20? {esta_no_intervalo}")


