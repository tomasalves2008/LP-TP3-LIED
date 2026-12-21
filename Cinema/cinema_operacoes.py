"""
Módulo cinema_operacoes - lógica do Centro Comercial (sem entrada/saída de dados).
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 3.

Contém a reserva de lugares e os cálculos de ocupação e de receita, ao nível
da sessão, da sala e do Centro Comercial. As receitas e as taxas de ocupação
são sempre calculadas a partir dos lugares ocupados, por isso estão sempre
atualizadas e nunca podem ficar inconsistentes com as matrizes.
"""

import cinema_dados as dados


# ---------------------------------------------------------------------------
# Ao nível da sessão e da sala
# ---------------------------------------------------------------------------
def capacidade(sala):
    """Lotação de uma sala (por sessão) = filas x colunas."""
    return sala["filas"] * sala["colunas"]


def lugares_ocupados(sala, hora):
    """Conta os lugares ocupados (valor 1) na matriz de uma sessão."""
    total = 0
    for fila in sala["sessoes"][hora]:
        for lugar in fila:
            if lugar == 1:
                total = total + 1
    return total


def taxa_ocupacao(sala, hora):
    """Taxa de ocupação (%) de uma sessão."""
    return lugares_ocupados(sala, hora) / capacidade(sala) * 100


def receita_sessao(sala, hora):
    """Valor acumulado em bilhetes de uma sessão = lugares ocupados x preço."""
    return lugares_ocupados(sala, hora) * sala["preco"]


def ocupados_sala(sala):
    """Lugares ocupados em todas as sessões da sala."""
    total = 0
    for hora in dados.SESSOES:
        total = total + lugares_ocupados(sala, hora)
    return total


def capacidade_total_sala(sala):
    """Lugares disponíveis na sala ao longo do dia (lotação x nº de sessões)."""
    return capacidade(sala) * len(dados.SESSOES)


def taxa_ocupacao_sala(sala):
    """Taxa de ocupação (%) da sala, considerando as 3 sessões."""
    return ocupados_sala(sala) / capacidade_total_sala(sala) * 100


def receita_sala(sala):
    """Valor acumulado em bilhetes da sala (todas as sessões)."""
    return ocupados_sala(sala) * sala["preco"]


# ---------------------------------------------------------------------------
# Ao nível do Centro Comercial
# ---------------------------------------------------------------------------
def ocupados_centro(centro):
    """Lugares ocupados em todas as salas e sessões."""
    total = 0
    for sala in centro.values():
        total = total + ocupados_sala(sala)
    return total


def capacidade_total_centro(centro):
    """Lugares disponíveis em todo o Centro ao longo do dia."""
    total = 0
    for sala in centro.values():
        total = total + capacidade_total_sala(sala)
    return total


def taxa_ocupacao_centro(centro):
    """Taxa de ocupação (%) de todo o Centro Comercial."""
    return ocupados_centro(centro) / capacidade_total_centro(centro) * 100


def receita_centro(centro):
    """Valor acumulado em bilhetes de todo o Centro Comercial."""
    total = 0.0
    for sala in centro.values():
        total = total + receita_sala(sala)
    return total


# ---------------------------------------------------------------------------
# Reserva de lugares e configuração
# ---------------------------------------------------------------------------
def reservar(sala, hora, fila, n):
    """
    Reserva n lugares CONSECUTIVOS livres na fila indicada (1, 2, 3, ...)
    da sessão 'hora'. Procura da esquerda para a direita o primeiro bloco livre.

    Retorna: (True, coluna_inicial)  se a reserva foi feita (coluna a partir de 0)
             (False, motivo)         se não foi possível
    """
    if hora not in sala["sessoes"]:
        return False, "Sessão inexistente."
    if fila < 1 or fila > sala["filas"]:
        return False, f"Fila inexistente: esta sala tem {sala['filas']} filas."
    if n < 1 or n > sala["colunas"]:
        return False, f"O número de lugares tem de estar entre 1 e {sala['colunas']}."

    lugares = sala["sessoes"][hora][fila - 1]
    for inicio in range(sala["colunas"] - n + 1):
        livres = True
        for k in range(n):
            if lugares[inicio + k] == 1:
                livres = False
                break
        if livres:
            for k in range(n):
                lugares[inicio + k] = 1
            return True, inicio
    return False, "Não existem lugares consecutivos livres nessa fila."


def reconfigurar_sala(centro, nome, filas, colunas, preco):
    """
    Altera o número de filas, de colunas e o preço de uma sala.
    Só é permitido se ainda não foi vendido nenhum bilhete nessa sala
    (caso contrário, as reservas existentes ficariam inválidas).

    Retorna: (True, mensagem) ou (False, motivo)
    """
    if ocupados_sala(centro[nome]) > 0:
        return False, "Não é possível: já existem bilhetes vendidos nesta sala."
    try:
        centro[nome] = dados.criar_sala(filas, colunas, preco)
    except ValueError as erro:
        return False, str(erro)
    return True, f"{nome} reconfigurada: {filas} filas x {colunas} lugares, {preco:.2f} euros."
