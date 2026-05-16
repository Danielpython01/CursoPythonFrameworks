from datetime import datetime
from os import system as limptela
limptela("cls")


print("Bem vindo a festa de barretos")
print("Para entrar digite o ano do seu nascimento")
ano_nascimento = int(input("Digite seu ano de nascimento:"))

idade = datetime.now().year - ano_nascimento
if idade <= 18:
    print("Voce não pode acessar, lamento!")
print("Acesso liberado , seja bem vindo")    

temperatura_atual = 31

if temperatura_atual > 29:
    print("Clima típico de Sertãozinho! Cuidado com o calor.")