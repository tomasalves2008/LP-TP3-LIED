# LP - Trabalho Prático 3 (Inverno 2026/2027)

Licenciatura em Informática e Economia dos Dados (LIED) - ISEL / ISCAL
Unidade curricular: Laboratório de Programação (LP)

**Grupo:15**
- Diogo Silva - nº 55322
- Tomás Alves - nº 55326

**IDE utilizado:** Spyder
**Linguagem:** Python 3

## Estrutura do repositório

| Pasta | Exercício | Descrição |
|---|---|---|
| `MyMath/` | 1 | Biblioteca de funções matemáticas: raiz quadrada (algoritmo de Heron) e sin, cos, tan, cot e exp (série de Taylor), com comparação face à biblioteca `math` |
| `Galo/` | 2 | Jogo do Galo 2.0: humano contra computador, computador contra computador, e estratégia ganhadora (minimax) |
| `Cinema/` | 3 | Gestão de reservas em 5 salas de cinema de um centro comercial, com 3 sessões por sala |
| `Dashboard/` | 4 | Painel de dados económicos do Banco de Portugal (BPstat): leitura de CSV, gráficos PNG, CSV filtrados e página HTML |

Cada pasta inclui os ficheiros `resultados_*.txt` com os resultados experimentais das execuções.

## Como executar

Requer Python 3. As bibliotecas externas necessárias são:

| Programa | Bibliotecas |
|---|---|
| `MyMath/programa_principal.py` | `matplotlib` |
| `Galo/` (todos os ficheiros) | nenhuma (só a biblioteca padrão) |
| `Cinema/cinema.py` | nenhuma (só a biblioteca padrão) |
| `Cinema/cinema_testes.py` | `matplotlib` |
| `Dashboard/` | `pandas` e `matplotlib` |

```
pip install pandas matplotlib
```

Os programas devem ser executados **a partir da própria pasta** do exercício (por exemplo, `cd Galo`).
No Spyder, basta abrir o ficheiro e executá-lo (F5); por defeito, o Spyder usa a pasta do ficheiro como pasta de trabalho.

**Exercício 1 - MyMath**
```
cd MyMath
python programa_principal.py
```

**Exercício 2 - Jogo do Galo 2.0**
```
cd Galo
python galo.py          # jogar (menu com os 3 modos)
python galo_testes.py   # experiências e provas do computador
```

**Exercício 3 - Cinema**
```
cd Cinema
python cinema.py         # programa interativo
python cinema_testes.py  # testes com verificação dos valores
```

**Exercício 4 - Dashboard**
```
cd Dashboard
python dashboard.py                                    # menu interativo
python dashboard.py --auto dados/obs-20261221114533.csv dados/obs-20261221113133.csv dados/obs-20261221115306.csv
```
O modo `--auto` gera todos os PNG, CSV e a página `saida/dashboard.html`.
No modo interativo, a opção 1 pede o caminho do ficheiro CSV, por exemplo `dados/obs-20261221113133.csv`.

Os dados da pasta `Dashboard/dados/` foram descarregados do BPstat (https://bpstat.bportugal.pt/dominios/11):
PIB anual (preços correntes e volume encadeado) e PIB trimestral na ótica da despesa
(consumo privado, consumo público, FBCF, exportações, importações e variação de existências).

## Notas

- A parte opcional do exercício 4 que consiste em **ler os ficheiros CSV diretamente a partir de endereços URL não foi implementada**.
  A geração de páginas HTML (`Dashboard/saida/dashboard.html`) foi implementada.
- As 5 salas do exercício 3 (dimensões e preços) foram escolhidas pelo grupo, porque o enunciado não as define;
  podem ser alteradas em `CONFIGURACAO_INICIAL`, no ficheiro `Cinema/cinema_dados.py`.
