# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.

tabuadaautomatica = int(input("Digite um número para ver a tabuada: "))

for i in range(1, 10 + 1):
    resultado = tabuadaautomatica * i
    print(f"{tabuadaautomatica} x {i} = {resultado}")