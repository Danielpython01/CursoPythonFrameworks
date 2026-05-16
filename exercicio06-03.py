from datetime import datetime
from os import system as limptela
limptela ("cls")
ano_nascimento = int(input("Digite seu ano de nascimento:"))
idade = datetime.now().year - ano_nascimento
if idade <= 18:
    print("Lamento , acesso negado , va para casa assitir TV")
    print("Deve estar passando ZORRA TOTAL.")
if idade >=18:
    print("Bem vindo ao cinema ,esta preparado?")

idade = 25

if idade >= 18:
    print("Ingresso para o filme de terror liberado. \U0001F3AB")    