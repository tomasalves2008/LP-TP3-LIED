"""
Módulo cinema_relatorios - apresentação de mapas e relatórios na consola.
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 3.

Funções:
    mostrar_mapa      - mapa de lugares de uma sala numa sessão
    relatorio_sala    - ocupação e receita de uma sala, por sessão
    relatorio_centro  - ocupação e receita de todo o Centro Comercial
"""

import cinema_dados as dados
import cinema_operacoes as op


def mostrar_mapa(nome, sala, hora):
    """Mostra o estado dos lugares ('.' = livre, 'O' = ocupado) de uma sala numa sessão."""
    print(f"\n{nome} - sessão das {hora} "
          f"({sala['filas']} filas x {sala['colunas']} lugares, "
          f"{sala['preco']:.2f} euros por bilhete)")

    cabecalho = "         "                      # alinhado com "Fila 01: "
    for j in range(sala["colunas"]):
        cabecalho = cabecalho + dados.LETRAS[j] + " "
    print(cabecalho)

    for i in range(sala["filas"]):
        print(f"Fila {i + 1:02d}: ", end="")
        for j in range(sala["colunas"]):
            if sala["sessoes"][hora][i][j] == 0:
                print(". ", end="")
            else:
                print("O ", end="")
        print()
    print()


def relatorio_sala(nome, sala):
    """Ocupação e valor acumulado de uma sala, sessão a sessão e no total."""
    cap = op.capacidade(sala)
    print(f"\n{nome}: {sala['filas']} filas x {sala['colunas']} lugares = {cap} lugares, "
          f"{sala['preco']:.2f} euros por bilhete")
    print(f"{'Sessão':<8}{'Ocupados':>12}{'Ocupação':>11}{'Receita':>14}")
    print("-" * 45)
    for hora in dados.SESSOES:
        ocupados = op.lugares_ocupados(sala, hora)
        print(f"{hora:<8}{str(ocupados) + '/' + str(cap):>12}"
              f"{op.taxa_ocupacao(sala, hora):>10.1f}%"
              f"{op.receita_sessao(sala, hora):>10.2f} EUR")
    print("-" * 45)
    total = op.ocupados_sala(sala)
    total_cap = op.capacidade_total_sala(sala)
    print(f"{'Total':<8}{str(total) + '/' + str(total_cap):>12}"
          f"{op.taxa_ocupacao_sala(sala):>10.1f}%"
          f"{op.receita_sala(sala):>10.2f} EUR")
    print()


def relatorio_centro(centro):
    """Ocupação (por sala e sessão) e valor acumulado de todo o Centro Comercial."""
    print("\n" + "=" * 86)
    print("CENTRO COMERCIAL - OCUPAÇÃO E RECEITA")
    print("=" * 86)
    cabecalho = f"{'Sala':<8}{'Preço':>8}"
    for hora in dados.SESSOES:
        cabecalho = cabecalho + f"{hora:>11}"
    cabecalho = cabecalho + f"{'Ocupação':>11}{'Receita':>16}"
    print(cabecalho)
    print("-" * 86)

    for nome, sala in centro.items():
        cap = op.capacidade(sala)
        linha = f"{nome:<8}{sala['preco']:>8.2f}"
        for hora in dados.SESSOES:
            ocupados = op.lugares_ocupados(sala, hora)
            linha = linha + f"{str(ocupados) + '/' + str(cap):>11}"
        linha = linha + f"{op.taxa_ocupacao_sala(sala):>10.1f}%{op.receita_sala(sala):>12.2f} EUR"
        print(linha)

    print("-" * 86)
    print(f"{'TOTAL':<8}{'':>8}{'':>33}"
          f"{op.taxa_ocupacao_centro(centro):>11.1f}%{op.receita_centro(centro):>12.2f} EUR")
    print(f"Lugares ocupados: {op.ocupados_centro(centro)} "
          f"de {op.capacidade_total_centro(centro)} disponíveis ao longo do dia")
    print()
