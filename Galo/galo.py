"""
Programa principal - Jogo do Galo (Tic-Tac-Toe) - Versão 2.0
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 2.

Menu:
    1 - Humano (O) contra Computador (X)
    2 - Computador contra Computador
    3 - Humano contra Humano (versão do Trabalho 2)
    0 - Sair
O score (vitórias de X, vitórias de O e empates) é mantido entre partidas.
"""

import galo_funcoes as g

# Variáveis da pontuação de cada jogador
vitorias_X = 0
vitorias_O = 0
empates = 0

print("=== JOGO DO GALO 2.0 ===")
print("O jogador X começa sempre!\n")

while True:
    print("1 - Humano (O) contra Computador (X)")
    print("2 - Computador contra Computador")
    print("3 - Humano contra Humano")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        break

    elif opcao == "1" or opcao == "2" or opcao == "3":
        # Escolher o modo e o número de partidas
        if opcao == "1":
            modo = "HC"
        elif opcao == "2":
            modo = "CC"
        else:
            modo = "HH"

        numero_partidas = 1
        if modo == "CC":
            try:
                numero_partidas = int(input("Quantas partidas (1 a 100)? "))
            except ValueError:
                numero_partidas = 0
            if numero_partidas < 1 or numero_partidas > 100:
                print("Número inválido! Será jogada 1 partida.")
                numero_partidas = 1

        # Com várias partidas do computador não se mostram as jogadas
        mostrar = (numero_partidas == 1)

        for partida in range(numero_partidas):
            resultado = g.jogar_partida(modo, mostrar)
            if resultado == "X":
                vitorias_X = vitorias_X + 1
            elif resultado == "O":
                vitorias_O = vitorias_O + 1
            else:
                empates = empates + 1

        g.mostrar_score(vitorias_X, vitorias_O, empates)

    else:
        print("Opção inválida!\n")

print("\nObrigado por jogarem!")
g.mostrar_score(vitorias_X, vitorias_O, empates)
