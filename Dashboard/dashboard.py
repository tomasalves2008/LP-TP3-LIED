"""
Programa principal - Economics Dashboard (dados do Banco de Portugal, BPstat).
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 4.

Uso interativo :  python dashboard.py
Uso automático :  python dashboard.py --auto ficheiro1.csv [ficheiro2.csv ...]
                  (carrega os ficheiros e gera todos os PNG, CSV e a página HTML)

Menu:
    1 - Carregar um ficheiro CSV (do computador local)
    2 - Listar as séries carregadas
    3 - Criar um gráfico (PNG) e um CSV filtrado, à escolha do utilizador
    4 - Análise do PIB pela ótica da despesa (D = C + I + G + X - M)
    5 - Gerar tudo (PNG, CSV e página HTML)
    0 - Sair
Os ficheiros de saída ficam na pasta 'saida'.
"""

import os
import sys
import pandas as pd
import dash_dados as dd
import dash_analises as an
import dash_graficos as gr
import dash_html as ht

PASTA_SAIDA = "saida"


# ---------------------------------------------------------------------------
# Funções auxiliares de entrada e formatação
# ---------------------------------------------------------------------------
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


def ler_lista(mensagem, maximo):
    """Pede números (1 a maximo) separados por vírgulas, por exemplo '1, 3, 4'."""
    while True:
        texto = input(mensagem)
        numeros = []
        valido = True
        for parte in texto.split(","):
            try:
                n = int(parte.strip())
            except ValueError:
                valido = False
                break
            if n < 1 or n > maximo:
                valido = False
                break
            if n not in numeros:
                numeros.append(n)
        if valido and len(numeros) > 0:
            return numeros
        print(f"Entrada inválida! Escreva números entre 1 e {maximo} separados por vírgulas.")


def fmt(valor):
    """Formata um número com espaços nos milhares e sem casas decimais (ex.: 308 538)."""
    return f"{valor:,.0f}".replace(",", " ")


def caminho_saida(nome):
    """Devolve o caminho de um ficheiro dentro da pasta de saída (criando a pasta se for preciso)."""
    os.makedirs(PASTA_SAIDA, exist_ok=True)
    return os.path.join(PASTA_SAIDA, nome)


def mostrar_series(dados):
    """Lista numerada das séries carregadas. Retorna a lista dos rótulos, pela ordem apresentada."""
    resumo = dd.resumo(dados)
    rotulos = list(resumo["Série"])
    print()
    for k in range(len(resumo)):
        linha = resumo.iloc[k]
        print(f"  {k + 1} - {linha['Série']}  [{linha['Periodicidade']}, "
              f"{linha['Início']} a {linha['Fim']}, {linha['Observações']} obs.]")
    print()
    return rotulos


# ---------------------------------------------------------------------------
# Opção 3 - gráfico e CSV à escolha do utilizador
# ---------------------------------------------------------------------------
def criar_grafico(dados):
    """Pergunta séries, período, tipo de análise e de gráfico; grava o PNG e o CSV filtrado."""
    rotulos = mostrar_series(dados)
    numeros = ler_lista("Séries a analisar (números separados por vírgulas): ", len(rotulos))
    escolhidas = [rotulos[n - 1] for n in numeros]

    inicio_txt = input("Início (AAAA ou AAAA-MM-DD; Enter = desde o princípio): ")
    fim_txt = input("Fim (AAAA ou AAAA-MM-DD; Enter = até ao fim): ")
    try:
        inicio = an.converter_data(inicio_txt)
        fim = an.converter_data(fim_txt, True)
    except ValueError:
        print("Data inválida!\n")
        return

    tipo_analise = ler_inteiro("Análise: 1 - valores | 2 - variação homóloga (%): ", 1, 2)
    tipo_grafico = ler_inteiro("Gráfico: 1 - linhas | 2 - barras: ", 1, 2)
    nome = input("Nome base dos ficheiros de saída (Enter = 'grafico'): ").strip()
    if nome == "":
        nome = "grafico"

    tabela = an.selecionar(dados, escolhidas)
    if tipo_analise == 2:
        tabela = an.variacao_homologa(tabela)
        titulo = "Variação homóloga (%)"
        ylabel = "Variação face ao período homólogo (%)"
    else:
        titulo = "Evolução das séries"
        ylabel = "Milhões de euros"
    tabela = an.filtrar_periodo(tabela, inicio, fim)
    if tabela.empty:
        print("Não há dados para essa escolha de séries e período.\n")
        return

    ficheiro_png = caminho_saida(nome + ".png")
    ficheiro_csv = caminho_saida(nome + ".csv")
    zero = (tipo_analise == 2)
    if tipo_grafico == 1:
        gr.grafico_linhas(tabela, titulo, ylabel, ficheiro_png, zero)
    else:
        gr.grafico_barras(tabela, titulo, ylabel, ficheiro_png, zero)
    an.exportar_csv(tabela, ficheiro_csv)
    print(f"\nGráfico guardado em {ficheiro_png}")
    print(f"CSV filtrado guardado em {ficheiro_csv} ({len(tabela)} linhas, {len(tabela.columns)} série(s))\n")


# ---------------------------------------------------------------------------
# Opção 4 - PIB na ótica da despesa
# ---------------------------------------------------------------------------
def despesa_e_ficheiros(dados):
    """Calcula a análise da despesa, grava PNG e CSV e devolve (despesa, pesos)."""
    despesa = an.analise_despesa(dados)
    pesos = an.pesos_pib(despesa)
    gr.grafico_despesa(despesa, "PIB na ótica da despesa - Portugal (trimestral)",
                       caminho_saida("despesa_componentes.png"))
    gr.grafico_pesos(pesos.mean(), "Peso médio de cada componente no PIB",
                     caminho_saida("despesa_pesos_medios.png"))
    an.exportar_csv(despesa, caminho_saida("despesa_trimestral.csv"))
    an.exportar_csv(pesos, caminho_saida("despesa_pesos.csv"))
    return despesa, pesos


def analise_despesa_interativa(dados):
    """Mostra a equação da despesa trimestre a trimestre e grava os resultados."""
    try:
        despesa, pesos = despesa_e_ficheiros(dados)
    except ValueError as erro:
        print(f"Não foi possível fazer a análise: {erro}\n")
        return
    print("\nPIB na ótica da despesa (milhões de euros, preços correntes):\n")
    print(an.texto_datas(despesa).round(2).to_string())
    print("\nPeso médio no PIB (%):")
    print(pesos.mean().round(1).to_string())
    print(f"\nFicheiros guardados em '{PASTA_SAIDA}': despesa_componentes.png, "
          "despesa_pesos_medios.png, despesa_trimestral.csv, despesa_pesos.csv\n")


# ---------------------------------------------------------------------------
# Opção 5 / modo automático - todos os resultados e página HTML
# ---------------------------------------------------------------------------
def gerar_tudo(dados):
    """
    Gera todos os PNG, CSV e a página HTML (saida/dashboard.html) a partir das
    séries carregadas. Cada bloco só é gerado se as séries necessárias existirem.
    """
    blocos = []
    disponiveis = set(dados["rotulo"])
    anual_corr = "PIB (anual, preços correntes)"
    anual_vol = "PIB (anual, volume encadeado)"

    # --- 1 e 2: PIB anual -------------------------------------------------
    if anual_corr in disponiveis and anual_vol in disponiveis:
        completa = an.selecionar(dados, [anual_corr, anual_vol])

        tabela = an.filtrar_periodo(completa, an.converter_data("2014"), an.converter_data("2025", True))
        gr.grafico_linhas(tabela, "Evolução do PIB anual - Portugal (2014-2025)",
                          "Milhões de euros", caminho_saida("pib_anual_2014_2025.png"))
        an.exportar_csv(tabela, caminho_saida("pib_anual_2014_2025.csv"))
        c0, c1 = tabela[anual_corr].iloc[0], tabela[anual_corr].iloc[-1]
        v0, v1 = tabela[anual_vol].iloc[0], tabela[anual_vol].iloc[-1]
        blocos.append({
            "titulo": "Evolução do PIB anual (2014-2025)",
            "texto": (f"Entre {tabela.index[0].year} e {tabela.index[-1].year}, o PIB a preços correntes "
                      f"passou de {fmt(c0)} para {fmt(c1)} milhões de euros ({(c1 / c0 - 1) * 100:+.1f}%), "
                      f"e o PIB em volume encadeado de {fmt(v0)} para {fmt(v1)} ({(v1 / v0 - 1) * 100:+.1f}%). "
                      "A diferença entre as duas curvas mostra o efeito dos preços: a curva a preços "
                      "correntes inclui a inflação. As duas séries só são comparáveis em crescimento, "
                      "não em nível, porque o volume encadeado é expresso a preços de um ano de referência."),
            "imagem": "pib_anual_2014_2025.png",
            "tabela": tabela,
        })

        var = an.filtrar_periodo(an.variacao_homologa(completa),
                                 an.converter_data("2000"), an.converter_data("2025", True))
        gr.grafico_barras(var, "Crescimento anual do PIB - Portugal (2000-2025)",
                          "Variação anual (%)", caminho_saida("pib_anual_variacao_2000_2025.png"), True)
        an.exportar_csv(var, caminho_saida("pib_anual_variacao_2000_2025.csv"))
        pior = var[anual_vol].idxmin()
        melhor = var[anual_vol].idxmax()
        blocos.append({
            "titulo": "Crescimento anual do PIB (2000-2025)",
            "texto": (f"Crescimento médio anual: {var[anual_corr].mean():.1f}% a preços correntes e "
                      f"{var[anual_vol].mean():.1f}% em volume. O PIB em volume teve a maior contração em "
                      f"{pior.year} ({var[anual_vol].min():.1f}%) e o maior crescimento em {melhor.year} "
                      f"({var[anual_vol].max():.1f}%)."),
            "imagem": "pib_anual_variacao_2000_2025.png",
        })

    # --- 3, 4 e 5: PIB na ótica da despesa -------------------------------
    try:
        despesa, pesos = despesa_e_ficheiros(dados)
        tem_ve = "VE" in despesa.columns
        primeiro, ultimo = despesa.index[0], despesa.index[-1]
        dif_d = despesa["PIB - D"]
        texto = (f"Trimestres analisados: {len(despesa)} ({dd.etiqueta_periodo(primeiro, 'trimestral')} a "
                 f"{dd.etiqueta_periodo(ultimo, 'trimestral')}). Somando só C + G + I + X - M, a diferença "
                 f"para o PIB oficial vai de {dif_d.min():.0f} a {dif_d.max():.0f} milhões de euros "
                 f"(em média {dif_d.abs().mean():.0f} em valor absoluto). ")
        if tem_ve:
            res = despesa["Resíduo (PIB - D - VE)"]
            texto = texto + (f"Acrescentando a variação de existências (VE), a soma fica muito mais próxima: "
                             f"o resíduo é no máximo {res.abs().max():.0f} milhões de euros "
                             f"({despesa['Resíduo (% PIB)'].abs().max():.2f}% do PIB). Esse resíduo, pequeno e "
                             "de evolução regular, não é explicado pelas séries carregadas (possivelmente outros "
                             "itens das contas nacionais, como as aquisições líquidas de cessões de objetos de valor).")
        blocos.append({
            "titulo": "PIB na ótica da despesa: D = C + I + G + X - M",
            "texto": texto,
            "imagem": "despesa_componentes.png",
            "tabela": despesa,
        })

        medias = pesos.mean()
        texto = (f"Peso médio no PIB: consumo privado {medias['C']:.1f}%, consumo público {medias['G']:.1f}%, "
                 f"investimento {medias['I']:.1f}%, exportações {medias['X']:.1f}% e importações {medias['M']:.1f}%. "
                 f"O saldo externo (X - M) pesou em média {medias['X'] - medias['M']:+.1f}% do PIB.")
        blocos.append({
            "titulo": "Peso de cada componente no PIB",
            "texto": texto,
            "imagem": "despesa_pesos_medios.png",
            "tabela": pesos,
        })

        # variação homóloga do PIB e das componentes
        rotulos = [an.PIB] + list(an.COMPONENTES.values())
        var_trim = an.filtrar_periodo(an.variacao_homologa(an.selecionar(dados, rotulos)),
                                      despesa.index[0], despesa.index[-1])
        gr.grafico_linhas(var_trim, "Variação homóloga do PIB e das componentes (trimestral)",
                          "Variação face ao mesmo trimestre do ano anterior (%)",
                          caminho_saida("despesa_variacao_homologa.png"), True)
        an.exportar_csv(var_trim, caminho_saida("despesa_variacao_homologa.csv"))
        blocos.append({
            "titulo": "Variação homóloga do PIB e das componentes",
            "texto": (f"A variação homóloga compara cada trimestre com o mesmo trimestre do ano anterior. "
                      f"O PIB a preços correntes cresceu em média {var_trim[an.PIB].mean():.1f}% nestes "
                      f"trimestres; o investimento cresceu em média {var_trim[an.COMPONENTES['I']].mean():.1f}% "
                      f"e as exportações {var_trim[an.COMPONENTES['X']].mean():.1f}%."),
            "imagem": "despesa_variacao_homologa.png",
            "tabela": var_trim,
        })
    except ValueError as erro:
        print(f"Análise da despesa não gerada: {erro}")

    # --- 6: estatísticas de todas as séries ------------------------------
    estat_linhas = []
    for rotulo, grupo in dados.groupby("rotulo"):
        serie = grupo.set_index("data")["valor"]
        descricao = serie.describe()
        descricao.name = rotulo
        estat_linhas.append(descricao)
    estat = pd.DataFrame(estat_linhas)
    estat.index.name = "Série"
    an.exportar_csv(estat, caminho_saida("estatisticas_series.csv"), False)
    blocos.append({
        "titulo": "Estatísticas descritivas das séries",
        "texto": "Contagem, média, desvio padrão, mínimo, quartis e máximo de cada série carregada.",
        "tabela_simples": estat,
    })

    ht.gerar_html("Economics Dashboard - Contas Nacionais de Portugal", blocos,
                  caminho_saida("dashboard.html"))
    print(f"Ficheiros gerados na pasta '{PASTA_SAIDA}':")
    for nome in sorted(os.listdir(PASTA_SAIDA)):
        print("  -", nome)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
dados = pd.DataFrame()

if len(sys.argv) > 1 and sys.argv[1] == "--auto":
    # Modo automático: os ficheiros vêm na linha de comandos
    if len(sys.argv) < 3:
        print("Uso: python dashboard.py --auto ficheiro1.csv [ficheiro2.csv ...]")
    else:
        for caminho in sys.argv[2:]:
            try:
                dados = dd.juntar(dados, dd.ler_ficheiro(caminho))
                print(f"Carregado: {caminho}")
            except (FileNotFoundError, ValueError) as erro:
                print(f"Erro ao carregar {caminho}: {erro}")
        if not dados.empty:
            gerar_tudo(dados)
else:
    print("=== ECONOMICS DASHBOARD - Banco de Portugal (BPstat) ===\n")
    while True:
        print("1 - Carregar ficheiro CSV")
        print("2 - Listar séries carregadas")
        print("3 - Criar gráfico (PNG) e CSV filtrado")
        print("4 - Análise do PIB pela ótica da despesa")
        print("5 - Gerar tudo (PNG, CSV e página HTML)")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            break
        elif opcao == "1":
            caminho = input("Caminho do ficheiro CSV: ").strip()
            try:
                novos = dd.ler_ficheiro(caminho)
                dados = dd.juntar(dados, novos)
                print(f"Ficheiro carregado: {novos['rotulo'].nunique()} série(s), "
                      f"{len(novos)} observações.\n")
            except FileNotFoundError:
                print("Ficheiro não encontrado!\n")
            except ValueError as erro:
                print(f"Erro: {erro}\n")
        elif opcao in ("2", "3", "4", "5"):
            if dados.empty:
                print("Ainda não há dados! Carregue primeiro um ficheiro (opção 1).\n")
            elif opcao == "2":
                mostrar_series(dados)
            elif opcao == "3":
                criar_grafico(dados)
            elif opcao == "4":
                analise_despesa_interativa(dados)
            else:
                gerar_tudo(dados)
                print()
        else:
            print("Opção inválida!\n")

    print("Até à próxima!")
