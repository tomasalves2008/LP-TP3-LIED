"""
Módulo galo_funcoes - Jogo do Galo (Tic-Tac-Toe) - Versão 2.0
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 2.

Este módulo contém:
    1. As funções do Trabalho 2 (mantidas sem alterações):
       criar_tabuleiro, mostrar_tabuleiro, verificar_vitoria,
       tabuleiro_cheio, mostrar_score.
    2. As funções novas do Trabalho 3:
       - casas_livres, adversario
       - valor_posicao e melhor_jogada  (estratégia ganhadora: minimax)
       - jogada_humano                  (leitura da jogada com validação)
       - jogar_partida                  (uma partida em 3 modos possíveis)

Modos de jogo:
    "HC" - Humano (O) contra Computador (X)
    "CC" - Computador contra Computador (joga X e O)
    "HH" - Humano contra Humano (versão do Trabalho 2)
O jogador X começa sempre.
"""


# ===========================================================================
# PARTE 1 - Funções do Trabalho 2 (sem alterações)
# ===========================================================================
def criar_tabuleiro():
    """Cria um tabuleiro 3x3 vazio (lista de listas com espaços)."""
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]


def mostrar_tabuleiro(tabuleiro):
    """Mostra o tabuleiro na consola, com os índices das linhas e colunas."""
    print()
    print("  0   1   2")
    for i in range(3):
        print(i, end=" ")
        for j in range(3):
            print(tabuleiro[i][j], end="")
            if j < 2:
                print(" | ", end="")
        print()
        if i < 2:
            print("  ---------")
    print()


def verificar_vitoria(tabuleiro, jogador):
    """Devolve True se o jogador tem três símbolos iguais em linha, coluna ou diagonal."""
    # Verificar linhas
    for i in range(3):
        if tabuleiro[i][0] == jogador and tabuleiro[i][1] == jogador and tabuleiro[i][2] == jogador:
            return True
    # Verificar colunas
    for j in range(3):
        if tabuleiro[0][j] == jogador and tabuleiro[1][j] == jogador and tabuleiro[2][j] == jogador:
            return True
    # Verificar diagonais
    if tabuleiro[0][0] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][2] == jogador:
        return True
    if tabuleiro[0][2] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][0] == jogador:
        return True
    return False


def tabuleiro_cheio(tabuleiro):
    """Devolve True se não existe nenhuma casa livre."""
    for i in range(3):
        for j in range(3):
            if tabuleiro[i][j] == " ":
                return False
    return True


def mostrar_score(vitorias_X, vitorias_O, empates):
    """Apresenta o registo de vitórias e empates."""
    print("\n========== SCORE ==========")
    print(f"Vitórias do Jogador X : {vitorias_X}")
    print(f"Vitórias do Jogador O : {vitorias_O}")
    print(f"Empates               : {empates}")
    print("===========================\n")


# ===========================================================================
# PARTE 2 - Funções novas (Trabalho 3)
# ===========================================================================
def casas_livres(tabuleiro):
    """Devolve a lista das posições livres, como tuplos (linha, coluna)."""
    livres = []
    for i in range(3):
        for j in range(3):
            if tabuleiro[i][j] == " ":
                livres.append((i, j))
    return livres


def adversario(jogador):
    """Devolve o símbolo do outro jogador."""
    if jogador == "X":
        return "O"
    return "X"


# Dicionário de memorização: guarda o valor já calculado de cada situação de
# jogo, para que a mesma situação nunca seja analisada duas vezes.
#   chave : (tabuleiro como tuplo de tuplos, jogador a jogar)
#   valor : valor da situação do ponto de vista do jogador X
memoria = {}


def valor_posicao(tabuleiro, jogador):
    """
    Algoritmo MINIMAX (recursivo) com memorização.

    Calcula o valor de uma situação de jogo, supondo que AMBOS os jogadores
    jogam da melhor forma possível a partir daqui. O valor é sempre medido
    do ponto de vista de X:
        > 0  : X ganha  (valor = 1 + nº de casas livres -> vitórias rápidas valem mais)
        = 0  : empate
        < 0  : O ganha  (valor = -(1 + nº de casas livres))
    X escolhe a jogada de valor máximo; O escolhe a de valor mínimo.

    Parâmetros:
        tabuleiro : situação atual
        jogador   : o jogador a quem cabe jogar ("X" ou "O")
    """
    chave = (tuple(tuple(linha) for linha in tabuleiro), jogador)
    if chave in memoria:
        return memoria[chave]

    livres = casas_livres(tabuleiro)

    # Casos de paragem da recursão
    if verificar_vitoria(tabuleiro, "X"):
        resultado = 1 + len(livres)
    elif verificar_vitoria(tabuleiro, "O"):
        resultado = -(1 + len(livres))
    elif len(livres) == 0:
        resultado = 0
    else:
        # Caso recursivo: experimentar todas as jogadas possíveis
        valores = []
        for (i, j) in livres:
            tabuleiro[i][j] = jogador                       # jogar
            valores.append(valor_posicao(tabuleiro, adversario(jogador)))
            tabuleiro[i][j] = " "                           # desfazer
        if jogador == "X":
            resultado = max(valores)
        else:
            resultado = min(valores)

    memoria[chave] = resultado
    return resultado


def melhor_jogada(tabuleiro, jogador):
    """
    Estratégia ganhadora: devolve a melhor jogada possível para o jogador.
    Experimenta cada casa livre, avalia a situação resultante com o minimax
    e fica com a de melhor valor (máximo para X, mínimo para O).
    Em caso de igualdade fica com a primeira encontrada.

    Retorna: ((linha, coluna), valor da jogada)
    """
    melhor = None
    melhor_valor = None
    for (i, j) in casas_livres(tabuleiro):
        tabuleiro[i][j] = jogador
        valor = valor_posicao(tabuleiro, adversario(jogador))
        tabuleiro[i][j] = " "
        if melhor is None:
            melhor = (i, j)
            melhor_valor = valor
        elif jogador == "X" and valor > melhor_valor:
            melhor = (i, j)
            melhor_valor = valor
        elif jogador == "O" and valor < melhor_valor:
            melhor = (i, j)
            melhor_valor = valor
    return melhor, melhor_valor


def jogada_humano(tabuleiro):
    """
    Pede a jogada a um jogador humano, repetindo o pedido até ser válida.
    Usa try/except para não falhar se o utilizador escrever texto.
    Retorna: (linha, coluna)
    """
    while True:
        try:
            linha = int(input("Linha (0, 1 ou 2): "))
            coluna = int(input("Coluna (0, 1 ou 2): "))
        except ValueError:
            print("Valor inválido! Introduza números inteiros.")
            continue

        if 0 <= linha <= 2 and 0 <= coluna <= 2:
            if tabuleiro[linha][coluna] == " ":
                return linha, coluna
            else:
                print("Posição já ocupada! Tente novamente.")
        else:
            print("Posição inválida! Use apenas 0, 1 ou 2.")


def e_computador(modo, jogador):
    """Indica se, neste modo de jogo, o jogador é controlado pelo computador."""
    if modo == "CC":
        return True
    if modo == "HC":
        return jogador == "X"      # o computador é o X; o humano é o O
    return False                   # modo "HH"


def jogar_partida(modo, mostrar=True):
    """
    Joga uma partida completa no modo indicado ("HC", "CC" ou "HH").
    Se mostrar=False não escreve nada na consola (útil nas experiências).
    Retorna: "X", "O" (vencedor) ou "empate"
    """
    tabuleiro = criar_tabuleiro()
    jogador_atual = "X"

    while True:
        if mostrar:
            mostrar_tabuleiro(tabuleiro)
            print(f"É a vez do jogador {jogador_atual}")

        if e_computador(modo, jogador_atual):
            (linha, coluna), valor = melhor_jogada(tabuleiro, jogador_atual)
            if mostrar:
                print(f"O computador ({jogador_atual}) joga na linha {linha}, coluna {coluna}")
        else:
            linha, coluna = jogada_humano(tabuleiro)

        tabuleiro[linha][coluna] = jogador_atual

        if verificar_vitoria(tabuleiro, jogador_atual):
            if mostrar:
                mostrar_tabuleiro(tabuleiro)
                print(f"Parabéns! O jogador {jogador_atual} ganhou!")
            return jogador_atual

        if tabuleiro_cheio(tabuleiro):
            if mostrar:
                mostrar_tabuleiro(tabuleiro)
                print("Empate! O tabuleiro está cheio.")
            return "empate"

        jogador_atual = adversario(jogador_atual)
