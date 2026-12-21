"""
Módulo dash_graficos - gráficos com matplotlib, guardados em ficheiros PNG.
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 4.

Funções:
    grafico_linhas    - uma linha por série
    grafico_barras    - barras agrupadas por período
    grafico_despesa   - componentes da despesa (barras empilhadas) e PIB
    grafico_pesos     - peso médio de cada componente no PIB (%)
"""

import matplotlib.pyplot as plt
import dash_dados as dd


def _etiquetas(indice):
    """Etiquetas do eixo horizontal ('2024', '2024-T3', ...) para um índice de datas."""
    tipo = dd.periodicidade(list(indice))
    etiquetas = []
    for data in indice:
        etiquetas.append(dd.etiqueta_periodo(data, tipo))
    return etiquetas


def _finalizar(titulo, ylabel, ficheiro, legenda=True):
    """Acrescenta título, eixos e grelha, grava o PNG e fecha a figura."""
    plt.title(titulo)
    plt.ylabel(ylabel)
    plt.grid(True, axis="y", alpha=0.4)
    if legenda:
        plt.legend()
    plt.tight_layout()
    plt.savefig(ficheiro, dpi=150)
    plt.close()


def grafico_linhas(tabela, titulo, ylabel, ficheiro, zero=False):
    """
    Gráfico de linhas: uma linha por coluna da tabela (índice = datas).
    O eixo horizontal mostra o período ('2024', '2024-T3', ...) e não a data de
    fim do período, para que cada ponto fique por baixo da etiqueta certa.
    """
    etiquetas = _etiquetas(tabela.index)
    posicao = {}
    for k in range(len(tabela.index)):
        posicao[tabela.index[k]] = k

    plt.figure(figsize=(10, 5.5))
    for coluna in tabela.columns:
        serie = tabela[coluna].dropna()
        x = [posicao[data] for data in serie.index]
        plt.plot(x, serie.values, marker="o", markersize=3, label=coluna)
    if zero:
        plt.axhline(0, color="black", linewidth=0.8)
    passo = max(1, len(etiquetas) // 20)
    plt.xticks(range(0, len(etiquetas), passo),
               [etiquetas[k] for k in range(0, len(etiquetas), passo)], rotation=45)
    plt.xlabel("Período")
    _finalizar(titulo, ylabel, ficheiro)


def grafico_barras(tabela, titulo, ylabel, ficheiro, zero=False):
    """Gráfico de barras agrupadas: um grupo por período, uma barra por coluna."""
    etiquetas = _etiquetas(tabela.index)
    n_colunas = len(tabela.columns)
    largura = 0.8 / n_colunas
    plt.figure(figsize=(10, 5.5))
    for k in range(n_colunas):
        posicoes = [i + k * largura for i in range(len(tabela))]
        plt.bar(posicoes, tabela.iloc[:, k].values, width=largura, label=tabela.columns[k])
    # Se houver muitos períodos, mostra só algumas etiquetas
    passo = max(1, len(etiquetas) // 20)
    posicoes_eixo = [i + 0.4 - largura / 2 for i in range(0, len(etiquetas), passo)]
    plt.xticks(posicoes_eixo, [etiquetas[i] for i in range(0, len(etiquetas), passo)], rotation=45)
    if zero:
        plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Período")
    _finalizar(titulo, ylabel, ficheiro)


def grafico_despesa(despesa, titulo, ficheiro):
    """
    Componentes da despesa em barras empilhadas (C, G, I e X acima de zero,
    M abaixo de zero) e linha com o PIB oficial.
    """
    etiquetas = _etiquetas(despesa.index)
    x = list(range(len(despesa)))
    c = list(despesa["C"])
    g = list(despesa["G"])
    i = list(despesa["I"])
    exp = list(despesa["X"])
    imp = list(despesa["M"])

    base_g = c
    base_i = [a + b for a, b in zip(c, g)]
    base_x = [a + b for a, b in zip(base_i, i)]

    plt.figure(figsize=(10, 6))
    plt.bar(x, c, label="Consumo privado (C)")
    plt.bar(x, g, bottom=base_g, label="Consumo público (G)")
    plt.bar(x, i, bottom=base_i, label="Investimento (I)")
    plt.bar(x, exp, bottom=base_x, label="Exportações (X)")
    plt.bar(x, [-v for v in imp], label="Importações (M, negativas)")
    plt.plot(x, list(despesa["PIB"]), color="black", marker="o", label="PIB oficial")
    plt.plot(x, list(despesa["D = C+G+I+X-M"]), color="gold", linestyle="--", marker="x",
             label="D = C+G+I+X-M")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xticks(x, etiquetas, rotation=45)
    plt.xlabel("Trimestre (barras acima de 0 menos as importações abaixo de 0 = D)")
    plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.25), ncol=4, fontsize=8)
    plt.title(titulo)
    plt.ylabel("Milhões de euros (preços correntes)")
    plt.grid(True, axis="y", alpha=0.4)
    plt.tight_layout()
    plt.savefig(ficheiro, dpi=150)
    plt.close()


def grafico_pesos(medias, titulo, ficheiro):
    """Barras com o peso médio (% do PIB) de cada componente; as importações aparecem negativas."""
    nomes = []
    valores = []
    for sigla in medias.index:
        nomes.append(sigla)
        if sigla == "M":
            valores.append(-medias[sigla])
        else:
            valores.append(medias[sigla])
    plt.figure(figsize=(8, 5))
    barras = plt.bar(nomes, valores)
    for barra, valor in zip(barras, valores):
        if valor >= 0:
            posicao = barra.get_height() + 1
        else:
            posicao = barra.get_height() - 4
        plt.text(barra.get_x() + barra.get_width() / 2, posicao, f"{valor:.1f}%", ha="center")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel("Componente (C, G, I, X, M e VE = variação de existências)")
    _finalizar(titulo, "% do PIB", ficheiro, legenda=False)
