"""
Programa de testes - Jogo do Galo 2.0 (resultados experimentais).
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 2(c).

Experiências:
    1. Custo do minimax: tempo e nº de situações guardadas na memória
    2. Computador contra Computador (uma partida, jogada a jogada)
    3. Prova exaustiva: o computador NUNCA perde, qualquer que seja
       a jogada do adversário (como X e como O)
    4. 1000 partidas do computador contra um jogador aleatório
    5. 1000 partidas Computador contra Computador
"""

import time
import random
import galo_funcoes as g


def explorar(tabuleiro, jogador, computador, contagem):
    """
    Percorre TODAS as partidas possíveis em que o 'computador' joga sempre
    a sua melhor jogada e o adversário experimenta todas as jogadas possíveis.
    Soma em 'contagem' o resultado de cada partida terminada.
    """
    if g.verificar_vitoria(tabuleiro, "X"):
        contagem["X"] = contagem["X"] + 1
        return
    if g.verificar_vitoria(tabuleiro, "O"):
        contagem["O"] = contagem["O"] + 1
        return
    if g.tabuleiro_cheio(tabuleiro):
        contagem["empate"] = contagem["empate"] + 1
        return

    if jogador == computador:
        (i, j), valor = g.melhor_jogada(tabuleiro, jogador)
        tabuleiro[i][j] = jogador
        explorar(tabuleiro, g.adversario(jogador), computador, contagem)
        tabuleiro[i][j] = " "
    else:
        for (i, j) in g.casas_livres(tabuleiro):
            tabuleiro[i][j] = jogador
            explorar(tabuleiro, g.adversario(jogador), computador, contagem)
            tabuleiro[i][j] = " "


def partida_contra_aleatorio(computador):
    """Uma partida: o computador contra um jogador que joga ao acaso. Retorna o resultado."""
    tabuleiro = g.criar_tabuleiro()
    jogador = "X"
    while True:
        if jogador == computador:
            (i, j), valor = g.melhor_jogada(tabuleiro, jogador)
        else:
            i, j = random.choice(g.casas_livres(tabuleiro))
        tabuleiro[i][j] = jogador
        if g.verificar_vitoria(tabuleiro, jogador):
            return jogador
        if g.tabuleiro_cheio(tabuleiro):
            return "empate"
        jogador = g.adversario(jogador)


def partida_aleatorio_vs_aleatorio():
    """Uma partida em que ambos os jogadores jogam ao acaso (referência)."""
    tabuleiro = g.criar_tabuleiro()
    jogador = "X"
    while True:
        i, j = random.choice(g.casas_livres(tabuleiro))
        tabuleiro[i][j] = jogador
        if g.verificar_vitoria(tabuleiro, jogador):
            return jogador
        if g.tabuleiro_cheio(tabuleiro):
            return "empate"
        jogador = g.adversario(jogador)


def contar(resultados):
    """Conta vitórias de X, de O e empates numa lista de resultados."""
    return {"X": resultados.count("X"), "O": resultados.count("O"),
            "empate": resultados.count("empate")}


# ---------------------------------------------------------------------------
print("=" * 60)
print("1. CUSTO DO ALGORITMO MINIMAX (tabuleiro vazio)")
print("=" * 60)
t0 = time.time()
jogada, valor = g.melhor_jogada(g.criar_tabuleiro(), "X")
t1 = time.time()
print(f"Melhor jogada inicial de X : linha {jogada[0]}, coluna {jogada[1]}")
print(f"Valor da posição inicial   : {valor}  (0 = empate com jogo perfeito)")
print(f"Tempo de cálculo           : {t1 - t0:.3f} segundos")
print(f"Situações guardadas na memória: {len(g.memoria)}")

# ---------------------------------------------------------------------------
print()
print("=" * 60)
print("2. COMPUTADOR CONTRA COMPUTADOR (uma partida)")
print("=" * 60)
resultado = g.jogar_partida("CC", True)
print(f"Resultado: {resultado}")

# ---------------------------------------------------------------------------
print()
print("=" * 60)
print("3. PROVA EXAUSTIVA - o computador nunca perde")
print("=" * 60)
for computador in ["X", "O"]:
    contagem = {"X": 0, "O": 0, "empate": 0}
    explorar(g.criar_tabuleiro(), "X", computador, contagem)
    total = contagem["X"] + contagem["O"] + contagem["empate"]
    outro = g.adversario(computador)
    print(f"Computador = {computador} contra TODAS as jogadas possíveis de {outro}:")
    print(f"  partidas possíveis   : {total}")
    print(f"  vitórias do computador ({computador}): {contagem[computador]}")
    print(f"  empates              : {contagem['empate']}")
    print(f"  derrotas do computador: {contagem[outro]}")

# ---------------------------------------------------------------------------
print()
print("=" * 60)
print("4. 1000 PARTIDAS CONTRA UM JOGADOR ALEATÓRIO (semente 2026)")
print("=" * 60)
random.seed(2026)
for computador in ["X", "O"]:
    lista = []
    for k in range(1000):
        lista.append(partida_contra_aleatorio(computador))
    c = contar(lista)
    outro = g.adversario(computador)
    print(f"Computador = {computador}: vitórias {c[computador]}, "
          f"empates {c['empate']}, derrotas {c[outro]}")

lista = []
for k in range(1000):
    lista.append(partida_aleatorio_vs_aleatorio())
c = contar(lista)
print(f"Referência - aleatório contra aleatório: vitórias de X {c['X']}, "
      f"vitórias de O {c['O']}, empates {c['empate']}")

# ---------------------------------------------------------------------------
print()
print("=" * 60)
print("5. 1000 PARTIDAS COMPUTADOR CONTRA COMPUTADOR")
print("=" * 60)
lista = []
for k in range(1000):
    lista.append(g.jogar_partida("CC", False))
c = contar(lista)
print(f"Vitórias de X: {c['X']}   Vitórias de O: {c['O']}   Empates: {c['empate']}")
