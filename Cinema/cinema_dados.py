"""
Módulo cinema_dados - estruturas de dados do Centro Comercial.
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 3.

Estrutura de dados usada (dicionário de dicionários com matrizes):

    centro = {
        "Sala 1": {
            "filas": 8,                  # número de filas (linhas)
            "colunas": 10,               # número de cadeiras por fila (colunas)
            "preco": 7.50,               # preço do bilhete desta sala
            "sessoes": {                 # uma matriz de lugares por sessão
                "15h00": [[0, 0, ...], ...],     # 0 = livre, 1 = ocupado
                "18h00": [[...]],
                "21h00": [[...]],
            }
        },
        "Sala 2": {...},
        ...
    }
"""

# As 3 sessões diárias, em horas fixas
SESSOES = ["15h00", "18h00", "21h00"]

# Letras das cadeiras (no máximo 26 colunas)
LETRAS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
          "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

# Limites para a configuração de uma sala
MAX_FILAS = 30
MAX_COLUNAS = 26

# Configuração inicial das 5 salas: nome -> (filas, colunas, preço do bilhete)
CONFIGURACAO_INICIAL = {
    "Sala 1": (8, 10, 7.50),     #  80 lugares
    "Sala 2": (10, 12, 8.50),    # 120 lugares
    "Sala 3": (6, 8, 6.50),      #  48 lugares
    "Sala 4": (12, 14, 9.50),    # 168 lugares
    "Sala 5": (5, 6, 12.00),     #  30 lugares (sala VIP)
}


def validar_configuracao(filas, colunas, preco):
    """Levanta ValueError se o número de filas, colunas ou o preço forem inválidos."""
    if not isinstance(filas, int) or filas < 1 or filas > MAX_FILAS:
        raise ValueError(f"O número de filas tem de estar entre 1 e {MAX_FILAS}.")
    if not isinstance(colunas, int) or colunas < 1 or colunas > MAX_COLUNAS:
        raise ValueError(f"O número de colunas tem de estar entre 1 e {MAX_COLUNAS}.")
    if preco <= 0:
        raise ValueError("O preço do bilhete tem de ser positivo.")


def criar_sala(filas, colunas, preco):
    """
    Cria uma sala com 'filas' x 'colunas' lugares e o respetivo preço.
    Cada uma das 3 sessões recebe a sua própria matriz, com todos os lugares livres.
    """
    validar_configuracao(filas, colunas, preco)
    sessoes = {}
    for hora in SESSOES:
        sessoes[hora] = [[0 for j in range(colunas)] for i in range(filas)]
    return {"filas": filas, "colunas": colunas, "preco": preco, "sessoes": sessoes}


def criar_centro(configuracao):
    """Cria o Centro Comercial: um dicionário com uma sala por cada entrada da configuração."""
    centro = {}
    for nome, (filas, colunas, preco) in configuracao.items():
        centro[nome] = criar_sala(filas, colunas, preco)
    return centro
