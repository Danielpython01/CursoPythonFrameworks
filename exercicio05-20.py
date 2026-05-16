from os import system as limptela
limptela("cls")
print("\n")
dia_da_semana = input("Que dia é hoje?")
fds = dia_da_semana == "sabado" or dia_da_semana == "domingo"
print(f"É fim de semana? {fds} ")