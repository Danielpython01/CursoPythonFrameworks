from os import  system as limptela
limptela("cls")
telefones = ["9999-1111", "8888-2222", "7777-3333"]
texto = " | ".join(telefones)
print(texto)


dia, mes, ano = input().split("/")
print(f"Ano:{ano}, Mes:{mes}, Dia:{dia}")

