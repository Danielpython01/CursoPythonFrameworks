from os import system as limptela
limptela("cls")
print("\n")

resultado_correto = 25 * 5

palpite = int(input("Quanto é 25 * 5? Digite a resposta: "))

acertou = palpite == resultado_correto

print(f"O resultado correto é {resultado_correto}.")
print(f"Você acertou? {acertou}")
