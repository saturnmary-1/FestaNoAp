nome = input("Digite seu nome: ")
idade = int (input( "Digite sua idade: "))
altura = float(input("Digite sua altura: "))

if (idade < 18 and altura <1.70):
	print(f"{nome} Nao entra")
else:
	print(f"pode entra, {nome}")
