from os import system as limpeta
limpeta ("cls")

resultado = 12*5
palpite = int(input("Quanto é 12*5: "))
acertou = palpite == resultado 
print(f"O resultado correto é {resultado}")
print(f"Voce acertou ? {acertou}")