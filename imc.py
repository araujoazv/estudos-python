nome = input("Seu nome: ")
peso = float(input("Seu peso em kg: "))
altura = float(input("Sua altura em metros: "))

imc = peso / (altura **2)

if imc < 18.5:
    faixa = "abaixo do peso"
elif imc < 25:
    faixa = "peso normal"
elif imc < 30:
    faixa = "sobrepeso"
else:
    faixa = "obesidade"
print (f"{nome}, seu IMC é {imc: .2f} - {faixa}")
