"""
Programa principal - usa a biblioteca MyMath e compara com a biblioteca math.
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 1.

Experiências realizadas:
    1. Raiz quadrada (Heron) vs math.sqrt
    2. sin, cos, tan, cot e exp (Taylor, N = 10) vs math
    3. Efeito do número de termos N na precisão (com gráfico PNG)
    4. Efeito de valores grandes de x, com e sem redução do ângulo
"""

import math
import matplotlib.pyplot as plt
import MyMath as mm


def casas_corretas(valor, referencia):
    """Número de casas decimais corretas (máximo 15) de valor face à referência."""
    erro = abs(valor - referencia)
    if erro == 0:
        return 15
    if erro >= 1:
        return 0
    return min(15, int(-math.log10(erro)))


def linha(rotulo, x, meu, ref):
    """Imprime uma linha da tabela de comparação."""
    erro = abs(meu - ref)
    print(f"{rotulo:<8}{x:>10.4f} {meu:>22.15f} {ref:>22.15f} "
          f"{erro:>10.2e} {casas_corretas(meu, ref):>6}")


def cabecalho():
    print(f"{'função':<8}{'x':>10} {'MyMath':>22} {'math':>22} "
          f"{'erro abs.':>10} {'casas':>6}")
    print("-" * 82)


# ---------------------------------------------------------------------------
# 1. Raiz quadrada
# ---------------------------------------------------------------------------
print("=" * 82)
print("1. RAIZ QUADRADA - Algoritmo de Heron vs math.sqrt")
print("=" * 82)
print(f"{'s':>14} {'Heron':>22} {'math.sqrt':>22} {'erro abs.':>10} {'passos':>7}")
print("-" * 82)
for s in [0, 0.25, 1, 2, 9, 10, 144, 12345.6789, 1000000, 1e10]:
    valor, passos = mm.raiz_quadrada_passos(s)
    ref = math.sqrt(s)
    print(f"{s:>14} {valor:>22.12f} {ref:>22.12f} {abs(valor - ref):>10.2e} {passos:>7}")

# ---------------------------------------------------------------------------
# 2. Funções trigonométricas e exponencial (N = 10 termos)
# ---------------------------------------------------------------------------
N = 10
print()
print("=" * 82)
print(f"2. SIN, COS, TAN, COT, EXP - Taylor com N = {N} termos vs math")
print("=" * 82)
cabecalho()
for x in [0.1, 0.5, 1.0, 1.5, 2.0, 3.0]:
    linha("sin", x, mm.seno(x, N), math.sin(x))
    linha("cos", x, mm.cosseno(x, N), math.cos(x))
    linha("tan", x, mm.tangente(x, N), math.tan(x))
    linha("cot", x, mm.cotangente(x, N), 1 / math.tan(x))
    linha("exp", x, mm.exponencial(x, N), math.exp(x))
    print()

# ---------------------------------------------------------------------------
# 3. Efeito do número de termos N (x = 1)
# ---------------------------------------------------------------------------
print("=" * 82)
print("3. EFEITO DO NÚMERO DE TERMOS N (x = 1.0) - erro absoluto")
print("=" * 82)
print(f"{'N':>3} {'sin':>12} {'cos':>12} {'exp':>12}")
print("-" * 82)
x = 1.0
lista_n = list(range(1, 13))
erros_sin = []
erros_cos = []
erros_exp = []
for n in lista_n:
    e_sin = abs(mm.seno(x, n) - math.sin(x))
    e_cos = abs(mm.cosseno(x, n) - math.cos(x))
    e_exp = abs(mm.exponencial(x, n) - math.exp(x))
    erros_sin.append(max(e_sin, 1e-17))    # evita log(0) no gráfico
    erros_cos.append(max(e_cos, 1e-17))
    erros_exp.append(max(e_exp, 1e-17))
    print(f"{n:>3} {e_sin:>12.2e} {e_cos:>12.2e} {e_exp:>12.2e}")

plt.figure(figsize=(8, 5))
plt.semilogy(lista_n, erros_sin, marker="o", label="sin(1)")
plt.semilogy(lista_n, erros_cos, marker="s", label="cos(1)")
plt.semilogy(lista_n, erros_exp, marker="^", label="exp(1)")
plt.title("Erro absoluto da série de Taylor em função de N (x = 1)")
plt.xlabel("Número de termos N")
plt.ylabel("Erro absoluto (escala logarítmica)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("grafico_erro_vs_N.png", dpi=150)
print("\nGráfico guardado em grafico_erro_vs_N.png")

# ---------------------------------------------------------------------------
# 4. Valores grandes de x - com e sem redução do ângulo (N = 10)
# ---------------------------------------------------------------------------
print()
print("=" * 82)
print(f"4. VALORES GRANDES DE x - sin(x) com N = {N}, sem e com redução do ângulo")
print("=" * 82)
print(f"{'x':>8} {'sem redução':>16} {'com redução':>16} {'math.sin':>16} "
      f"{'erro sem':>10} {'erro com':>10}")
print("-" * 82)
for x in [1, 3, 5, 8, 10, 20, 50]:
    sem = mm.seno(x, N)
    com = mm.seno(x, N, reduzir=True)
    ref = math.sin(x)
    print(f"{x:>8} {sem:>16.8f} {com:>16.8f} {ref:>16.8f} "
          f"{abs(sem - ref):>10.2e} {abs(com - ref):>10.2e}")
