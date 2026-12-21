"""
Programa principal - Gestão de Reserva de Lugares em Várias Salas de Cinema
(Centro Comercial com 5 salas e 3 sessões por sala).
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 3.

Menu:
    1 - Ver o estado de ocupação de uma sala/sessão (mapa de lugares)
    2 - Reservar lugares consecutivos
    3 - Ocupação e valor acumulado de uma sala
    4 - Ocupação e valor acumulado de todo o Centro Comercial
    5 - Configurar uma sala (filas, colunas e preço)
    0 - Finalizar (apresenta o resumo final do Centro Comercial)
"""

import cinema_dados as dados
import cinema_operacoes as op
import cinema_relatorios as rel


def ler_inteiro(mensagem, minimo, maximo):
    """Pede um inteiro entre minimo e maximo, repetindo até ser válido."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Valor inválido! Introduza um número inteiro.")
            continue
        if valor < minimo or valor > maximo:
            print(f"Valor fora do intervalo! Use um número entre {minimo} e {maximo}.")
        else:
            return valor


def escolher_sala(centro):
    """Mostra as salas e pede ao utilizador que escolha uma. Retorna o nome da sala."""
    nomes = list(centro.keys())
    for k in range(len(nomes)):
        sala = centro[nomes[k]]
        print(f"  {k + 1} - {nomes[k]} ({sala['filas']} filas x {sala['colunas']} lugares, "
              f"{sala['preco']:.2f} euros)")
    escolha = ler_inteiro("Sala: ", 1, len(nomes))
    return nomes[escolha - 1]


def escolher_sessao():
    """Mostra as sessões e pede ao utilizador que escolha uma. Retorna a hora."""
    for k in range(len(dados.SESSOES)):
        print(f"  {k + 1} - {dados.SESSOES[k]}")
    escolha = ler_inteiro("Sessão: ", 1, len(dados.SESSOES))
    return dados.SESSOES[escolha - 1]


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
centro = dados.criar_centro(dados.CONFIGURACAO_INICIAL)

print("=== CENTRO COMERCIAL - GESTÃO DE SALAS DE CINEMA ===")
print(f"{len(centro)} salas, {len(dados.SESSOES)} sessões por sala "
      f"({', '.join(dados.SESSOES)})\n")

while True:
    print("1 - Ver estado de ocupação de uma sala/sessão")
    print("2 - Reservar lugares")
    print("3 - Ocupação e receita de uma sala")
    print("4 - Ocupação e receita do Centro Comercial")
    print("5 - Configurar uma sala")
    print("0 - Finalizar")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = escolher_sala(centro)
        hora = escolher_sessao()
        rel.mostrar_mapa(nome, centro[nome], hora)

    elif opcao == "2":
        nome = escolher_sala(centro)
        sala = centro[nome]
        hora = escolher_sessao()
        fila = ler_inteiro(f"Em que fila (1 a {sala['filas']})? ", 1, sala["filas"])
        n = ler_inteiro(f"Quantos lugares consecutivos (1 a {sala['colunas']})? ",
                        1, sala["colunas"])
        ok, resultado = op.reservar(sala, hora, fila, n)
        if ok:
            primeira = dados.LETRAS[resultado]
            ultima = dados.LETRAS[resultado + n - 1]
            valor = n * sala["preco"]
            print(f"Reserva efetuada: {nome}, sessão das {hora}, Fila {fila}, "
                  f"lugares {primeira} a {ultima}. Total a pagar: {valor:.2f} euros.\n")
        else:
            print(f"Reserva não efetuada: {resultado}\n")

    elif opcao == "3":
        nome = escolher_sala(centro)
        rel.relatorio_sala(nome, centro[nome])

    elif opcao == "4":
        rel.relatorio_centro(centro)

    elif opcao == "5":
        nome = escolher_sala(centro)
        filas = ler_inteiro(f"Número de filas (1 a {dados.MAX_FILAS}): ", 1, dados.MAX_FILAS)
        colunas = ler_inteiro(f"Lugares por fila (1 a {dados.MAX_COLUNAS}): ", 1, dados.MAX_COLUNAS)
        try:
            preco = float(input("Preço do bilhete (euros): "))
        except ValueError:
            preco = 0
        ok, mensagem = op.reconfigurar_sala(centro, nome, filas, colunas, preco)
        print(mensagem + "\n")

    elif opcao == "0":
        print("\nProcesso finalizado. Resumo final:")
        rel.relatorio_centro(centro)
        break

    else:
        print("Opção inválida!\n")
