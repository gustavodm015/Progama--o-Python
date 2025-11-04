
import os
import math
import random


# === Função 1: Raiz Quadrada ===
def raiz_quadrada():
    numero = float(input("Digite um número para calcular a raiz quadrada: "))
    if numero < 0:
        print("Não é possível calcular a raiz quadrada de número negativo.")
    else:
        resultado = math.sqrt(numero)
        print(f"A raiz quadrada de {numero} é {resultado}")
    input("Pressione qualquer tecla para continuar...")


# === Função 2: Potência ===
def potencia():
    base = float(input("Digite a base: "))
    expoente = float(input("Digite o expoente: "))
    resultado = math.pow(base, expoente)
    print(f"{base} elevado a {expoente} é igual a {resultado}")
    input("Pressione qualquer tecla para continuar...")


# === Função 3: Número Aleatório ===
def numero_aleatorio():
    inicio = int(input("Digite o valor inicial do intervalo: "))
    fim = int(input("Digite o valor final do intervalo: "))
    if inicio > fim:
        print("O valor inicial deve ser menor ou igual ao valor final.")
    else:
        numero = random.randint(inicio, fim)
        print(f"Número aleatório gerado entre {inicio} e {fim}: {numero}")
    input("Pressione qualquer tecla para continuar...")


# === Função 4: Cálculos entre dois números (novo módulo) ===
def calculos():
    print("\n=== MÓDULO DE CÁLCULOS ===")
    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))

        print("\n--- RESULTADOS ---")
        print(f"Soma: {n1 + n2}")
        print(f"Subtração: {n1 - n2}")
        print(f"Multiplicação: {n1 * n2}")
        if n2 != 0:
            print(f"Divisão: {n1 / n2}")
        else:
            print("Divisão: impossível (divisão por zero)")
        print(f"Potência: {n1 ** n2}")

    except ValueError:
        print("Erro: digite apenas números válidos.")
    input("Pressione qualquer tecla para continuar...")


# === Menu Principal ===
def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=== MENU DE OPERAÇÕES ===")
        print("1 - Raiz quadrada")
        print("2 - Potência")
        print("3 - Número aleatório")
        print("4 - Cálculos (soma, subtração, etc.)")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            raiz_quadrada()
        elif opcao == '2':
            potencia()
        elif opcao == '3':
            numero_aleatorio()
        elif opcao == '4':
            calculos()
        elif opcao == '5':
            print("Saindo do programa... Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
            input("Pressione qualquer tecla para continuar...")


if __name__ == "__main__":
    main()
