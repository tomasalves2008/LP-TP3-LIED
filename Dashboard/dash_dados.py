"""
Módulo dash_dados - leitura e preparação dos ficheiros CSV do BPstat.
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 4.

Os ficheiros do BPstat (https://bpstat.bportugal.pt) têm o formato:
    # Série;Designação da série (PT);Métrica;Unidade de Medida;Período de referência;Valor;Estado
    separador ';', decimais com '.', codificação utf-8 ou Windows (cp1252).

Depois de lidos, os dados ficam num DataFrame "longo" (uma linha por observação)
com as colunas: serie, designacao, unidade, data, valor, rotulo.
"""

import pandas as pd

# Nomes das colunas do ficheiro -> nomes usados no programa
COLUNAS = {
    "# Série": "serie",
    "Designação da série (PT)": "designacao",
    "Unidade de Medida": "unidade",
    "Período de referência": "data",
    "Valor": "valor",
}

# Rótulos curtos para as séries conhecidas (identificador BPstat -> rótulo).
# Para as restantes séries usa-se a designação que vem no ficheiro.
ROTULOS = {
    12518283: "PIB (trimestral, preços correntes)",
    12518285: "Consumo privado (C)",
    12518286: "Consumo público (G)",
    12518288: "Investimento - FBCF (I)",
    12518360: "Variação de existências (VE)",
    12518362: "Exportações (X)",
    12518365: "Importações (M)",
    12518356: "PIB (anual, preços correntes)",
    12518324: "PIB (anual, volume encadeado)",
}


def ler_ficheiro(caminho):
    """
    Lê um ficheiro CSV do BPstat e devolve o DataFrame longo.
    Tenta primeiro utf-8 e depois cp1252. Levanta ValueError se o formato
    não for o esperado (e FileNotFoundError se o ficheiro não existir).
    """
    dados = None
    for codificacao in ["utf-8-sig", "cp1252"]:
        try:
            dados = pd.read_csv(caminho, sep=";", encoding=codificacao, decimal=".")
            break
        except UnicodeDecodeError:
            pass
    if dados is None:
        raise ValueError("Não foi possível ler o ficheiro (codificação desconhecida).")

    em_falta = [c for c in COLUNAS if c not in dados.columns]
    if len(em_falta) > 0:
        raise ValueError("O ficheiro não tem o formato BPstat esperado. "
                         "Colunas em falta: " + ", ".join(em_falta))

    dados = dados[list(COLUNAS.keys())].rename(columns=COLUNAS)
    dados = dados.dropna(subset=["valor"])                  # ignora observações sem valor
    dados["data"] = pd.to_datetime(dados["data"])
    dados["rotulo"] = [ROTULOS.get(s, d) for s, d in zip(dados["serie"], dados["designacao"])]
    return dados.sort_values(["rotulo", "data"]).reset_index(drop=True)


def juntar(dados_a, dados_b):
    """Junta dois DataFrames longos, eliminando observações repetidas (mesma série e data)."""
    if dados_a.empty:
        return dados_b
    junto = pd.concat([dados_a, dados_b])
    junto = junto.drop_duplicates(subset=["serie", "data"])
    return junto.sort_values(["rotulo", "data"]).reset_index(drop=True)


def periodicidade(datas):
    """Deduz a periodicidade de uma série ('anual', 'trimestral' ou 'mensal') pelo intervalo mediano entre datas."""
    datas = sorted(datas)
    if len(datas) < 2:
        return "n/d"
    intervalos = []
    for k in range(len(datas) - 1):
        intervalos.append((datas[k + 1] - datas[k]).days)
    intervalos.sort()
    mediana = intervalos[len(intervalos) // 2]
    if mediana > 300:
        return "anual"
    if mediana > 60:
        return "trimestral"
    return "mensal"


def etiqueta_periodo(data, tipo):
    """Texto para o eixo dos gráficos: '2024' (anual), '2024-T3' (trimestral) ou '2024-07' (mensal)."""
    if tipo == "anual":
        return str(data.year)
    if tipo == "trimestral":
        return f"{data.year}-T{(data.month - 1) // 3 + 1}"
    return data.strftime("%Y-%m")


def resumo(dados):
    """Tabela-resumo das séries carregadas: periodicidade, unidade, período coberto e nº de observações."""
    linhas = []
    for rotulo, grupo in dados.groupby("rotulo"):
        linhas.append({
            "Série": rotulo,
            "Periodicidade": periodicidade(list(grupo["data"])),
            "Unidade": grupo["unidade"].iloc[0],
            "Início": grupo["data"].min().strftime("%Y-%m-%d"),
            "Fim": grupo["data"].max().strftime("%Y-%m-%d"),
            "Observações": len(grupo),
        })
    return pd.DataFrame(linhas)
