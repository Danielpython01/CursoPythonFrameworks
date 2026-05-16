from os import system as limptela
limptela("cls")
print("\n")
dia_da_semana = input("Digite o dia da semana: ").lower()
print("\n")
fds = dia_da_semana == "sabado" or dia_da_semana == "domingo"

print(f"É final de semana? {fds}")