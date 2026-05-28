print("Olá mundo!")

nome = input("Digite seu nome: ")
print(f"Bem-vindo, {nome}!")

print("Vamos fazer uma conta simples.")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2


print(f"A soma de {num1} e {num2} é: {soma}")
print(f"A subtração de {num1} e {num2} é: {subtracao}")
print(f"A multiplicação de {num1} e {num2} é: {multiplicacao}")
print(f"A divisão de {num1} e {num2} é: {divisao}")

if soma > 100:
    print("A soma é maior que 100!")
else:
    print("A soma é menor ou igual a 100.")

print("Agora vamos ver os números pares até 10:")

for i in range(1, 11):
    if i % 2 == 0:
        print(i)

print("Programa finalizado com sucesso!")

print("Obrigado por usar o programa. Até mais!")