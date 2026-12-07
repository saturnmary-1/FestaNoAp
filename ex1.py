nome = input("Digite seu nome: ")
idade = int (input( "Digite sua idade: "))
altura = float(input("Digite sua altura: "))
genero = int(input("Digite (1) para masculino ou (2) para feminino: "))

ehhomem = genero == 1
ehmaior = idade >= 18
ehalto = altura >= 1.70

if ehmaior:
	if ehhomem:
		if ehalto:
			print("Homem, pode entrar")
		else:
			print("Homem menor que 1,70 não pode entrar")
	else:
		print("Mulher, pode entrar")
else:
	print("você é criança, não pode entrar")
