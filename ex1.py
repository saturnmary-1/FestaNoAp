nome = input("Digite seu nome: ")
idade = int (input( "Digite sua idade: "))

if (idade < 18):
	print(f"{nome} Nao entra")
else:
	print(f"pode entra, {nome}")
