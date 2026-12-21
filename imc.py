nome = input("Seu nome: ")
peso = float(input("Seu peso em kg: "))
altura = float(input("Sua altura em metros: "))

imc = peso / (altura **2)
print (f"{nome}, seu IMC é {imc:.2f}")
