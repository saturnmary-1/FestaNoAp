nome = input("Digite seu nome: ")
idade = int (input( "Digite sua idade: "))
altura = float(input("Digite sua altura: "))

if (idade < 18 or  altura < 1.7):
	print(f"{nome} Nao entra")
else:
	print(f"pode entra, {nome}")
