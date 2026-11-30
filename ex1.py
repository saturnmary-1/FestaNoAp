nome = input("Digite seu nome: ")
idade = int (input( "Digite sua idade: "))
altura = float(input("Digite sua altura: "))
genero = input("Você é homem ou mulher? ")


if (idade < 18 or  altura < 1.7 or genero == "homem"):
	print(f"{nome} Nao entra")
else:
	print(f"pode entra, {nome}")
