"""
Módulo dash_analises - análises sobre as séries temporais do BPstat.
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 4.

Funções principais:
    selecionar / filtrar_periodo : escolher séries e um intervalo de datas
    variacao_homologa            : taxa de variação (%) face ao mesmo período do ano anterior
    analise_despesa              : PIB na ótica da despesa, D = C + I + G + X - M
    pesos_pib                    : peso de cada componente no PIB (%)
    estatisticas                 : estatísticas descritivas
    exportar_csv                 : grava uma tabela em CSV
"""

import pandas as pd
import dash_dados as dd

PIB = "PIB (trimestral, preços correntes)"
COMPONENTES = {
    "C": "Consumo privado (C)",
    "G": "Consumo público (G)",
    "I": "Investimento - FBCF (I)",
    "X": "Exportações (X)",
    "M": "Importações (M)",
}
VE = "Variação de existências (VE)"


def converter_data(texto, fim=False):
    """
    Converte texto numa data. Aceita 'AAAA' (ano) ou 'AAAA-MM-DD'.
    Para um ano, devolve 1 de janeiro (início) ou 31 de dezembro (fim=True).
    Texto vazio devolve None (sem limite). Levanta ValueError se a data for inválida.
    """
    texto = texto.strip()
    if texto == "":
        return None
    if len(texto) == 4 and texto.isdigit():
        if fim:
            texto = texto + "-12-31"
        else:
            texto = texto + "-01-01"
    return pd.to_datetime(texto)


def selecionar(dados, rotulos):
    """Devolve uma tabela larga (índice = data, uma coluna por série) com as séries pedidas."""
    escolhidas = dados[dados["rotulo"].isin(rotulos)]
    if escolhidas.empty:
        return pd.DataFrame()
    tabela = escolhidas.pivot(index="data", columns="rotulo", values="valor")
    colunas = [r for r in rotulos if r in tabela.columns]
    return tabela[colunas].dropna(how="all")


def filtrar_periodo(tabela, inicio, fim):
    """Mantém só as linhas entre as datas inicio e fim (None = sem limite)."""
    if inicio is not None:
        tabela = tabela[tabela.index >= inicio]
    if fim is not None:
        tabela = tabela[tabela.index <= fim]
    return tabela


def variacao_homologa(tabela):
    """
    Taxa de variação (%) de cada série face ao mesmo período do ano anterior:
    1 período para séries anuais, 4 para trimestrais, 12 para mensais.
    (Calcula-se sobre a série completa; filtra-se o período depois.)
    """
    resultado = pd.DataFrame(index=tabela.index)
    for coluna in tabela.columns:
        serie = tabela[coluna].dropna()
        tipo = dd.periodicidade(list(serie.index))
        if tipo == "trimestral":
            passo = 4
        elif tipo == "mensal":
            passo = 12
        else:
            passo = 1
        resultado[coluna] = (serie / serie.shift(passo) - 1) * 100
    return resultado.dropna(how="all")


def analise_despesa(dados):
    """
    PIB na ótica da despesa, trimestre a trimestre.

        D = C + G + I + X - M      (equação do enunciado)
        D + VE                     (se a variação de existências estiver carregada)

    Só entram os trimestres para os quais existem TODAS as séries necessárias.
    Retorna um DataFrame com as componentes, D, o PIB oficial e as diferenças.
    Levanta ValueError se faltarem séries.
    """
    rotulos = [PIB] + list(COMPONENTES.values())
    tem_ve = VE in set(dados["rotulo"])
    if tem_ve:
        rotulos.append(VE)

    tabela = selecionar(dados, rotulos)
    faltam = [r for r in rotulos if r not in tabela.columns]
    if len(faltam) > 0:
        raise ValueError("Faltam as séries: " + "; ".join(faltam))
    tabela = tabela.dropna()
    if tabela.empty:
        raise ValueError("Não há trimestres com todas as séries disponíveis.")

    r = pd.DataFrame(index=tabela.index)
    for sigla, rotulo in COMPONENTES.items():
        r[sigla] = tabela[rotulo]
    r["D = C+G+I+X-M"] = r["C"] + r["G"] + r["I"] + r["X"] - r["M"]
    r["PIB"] = tabela[PIB]
    r["PIB - D"] = r["PIB"] - r["D = C+G+I+X-M"]
    if tem_ve:
        r["VE"] = tabela[VE]
        r["D + VE"] = r["D = C+G+I+X-M"] + r["VE"]
        r["Resíduo (PIB - D - VE)"] = r["PIB"] - r["D + VE"]
        r["Resíduo (% PIB)"] = r["Resíduo (PIB - D - VE)"] / r["PIB"] * 100
    else:
        r["Diferença (% PIB)"] = r["PIB - D"] / r["PIB"] * 100
    return r


def pesos_pib(despesa):
    """Peso (%) de cada componente da despesa no PIB, em cada trimestre."""
    pesos = pd.DataFrame(index=despesa.index)
    colunas = ["C", "G", "I", "X", "M"]
    if "VE" in despesa.columns:
        colunas.append("VE")
    for coluna in colunas:
        pesos[coluna] = despesa[coluna] / despesa["PIB"] * 100
    return pesos


def estatisticas(tabela):
    """Estatísticas descritivas (contagem, média, desvio padrão, mínimo, quartis e máximo) de cada série."""
    est = tabela.describe().T
    est.index.name = "Série"
    return est


def texto_datas(tabela):
    """Cópia da tabela com as datas do índice em texto 'AAAA-MM-DD' (para HTML e CSV)."""
    copia = tabela.copy()
    copia.index = copia.index.strftime("%Y-%m-%d")
    copia.index.name = "Período"
    return copia


def exportar_csv(tabela, ficheiro, indice_datas=True):
    """
    Grava a tabela num CSV (separador ';', decimais com vírgula, utf-8 com BOM),
    formato que o Excel em português abre diretamente.
    """
    if indice_datas:
        tabela = texto_datas(tabela)
    tabela.round(3).to_csv(ficheiro, sep=";", decimal=",", encoding="utf-8-sig")
