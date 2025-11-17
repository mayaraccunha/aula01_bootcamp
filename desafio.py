# Cálculo de Bônus com Entrada do Usuário

# Escreva um programa em Python que solicita ao usuário para digitar seu nome, o valor do
# seu salário mensal e o valor do bônus que recebeu. O programa deve então imprimir uma
# mensagem saudando o usuário pelo nome e informando o valor do salário em
# comparação com o bônus recebido

CONSTANTE_BONUS = 1000

nome = input("Digite seu nome: ")
salario = float(input("Informe o seu salário: "))
bonus = float(input("Digite seu bônus recebido: "))
valor_do_bonus = salario * bonus * CONSTANTE_BONUS

print(f"O usuário {nome} possui o bonus de {valor_do_bonus}")