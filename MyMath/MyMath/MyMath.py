"""
MyMath - Biblioteca de funções matemáticas
Laboratório de Programação (LP) - LIED - ISEL/ISCAL - Trabalho Prático 3

Funcionalidades:
    - raiz_quadrada(s)      : raiz quadrada pelo algoritmo de Heron (método da Babilónia)
    - seno(x, n)            : sin(x) por série de Taylor com n termos
    - cosseno(x, n)         : cos(x) por série de Taylor com n termos
    - tangente(x, n)        : tan(x) = sin(x) / cos(x)
    - cotangente(x, n)      : cot(x) = cos(x) / sin(x)
    - exponencial(x, n)     : exp(x) por série de Taylor com n termos

Os ângulos são sempre em radianos.
Este módulo não usa a biblioteca math: a biblioteca math só é usada
no programa principal, para comparar resultados.
"""

# Valor de pi (usado apenas na redução de ângulos)
PI = 3.141592653589793


# ---------------------------------------------------------------------------
# Funções auxiliares
# ---------------------------------------------------------------------------
def _validar_termos(n):
    """Verifica que o número de termos n é um inteiro maior ou igual a 1."""
    if not isinstance(n, int) or n < 1:
        raise ValueError("O número de termos n tem de ser um inteiro >= 1.")


def reduzir_angulo(x):
    """
    Reduz um ângulo (radianos) ao intervalo [-pi, pi], sem alterar o
    valor de sin(x) e cos(x). Serve para melhorar a precisão da série
    de Taylor quando |x| é grande.
    """
    x = x % (2 * PI)          # fica em [0, 2*pi)
    if x > PI:
        x = x - 2 * PI        # passa para (-pi, pi]
    return x


# ---------------------------------------------------------------------------
# Raiz quadrada - algoritmo de Heron
# ---------------------------------------------------------------------------
def raiz_quadrada_passos(s, tol=1e-15, max_iter=100):
    """
    Calcula a raiz quadrada de s (s >= 0) pelo método de Heron.

    A cada passo, a estimativa x é substituída pela média entre x e s/x:
        x_novo = (x + s / x) / 2
    O ciclo pára quando duas estimativas consecutivas são praticamente
    iguais (diferença relativa <= tol) ou ao fim de max_iter passos.

    Retorna: (valor, número de iterações realizadas)
    """
    if s < 0:
        raise ValueError("A raiz quadrada só está definida para s >= 0.")
    if s == 0:
        return 0.0, 0

    x = (s + 1) / 2           # estimativa inicial (sempre >= raiz de s)
    passos = 0
    while passos < max_iter:
        x_novo = (x + s / x) / 2
        passos += 1
        if abs(x_novo - x) <= tol * x_novo:
            x = x_novo
            break
        x = x_novo
    return x, passos


def raiz_quadrada(s, tol=1e-15, max_iter=100):
    """Raiz quadrada de s pelo método de Heron (devolve só o valor)."""
    valor, _ = raiz_quadrada_passos(s, tol, max_iter)
    return valor


# ---------------------------------------------------------------------------
# Séries de Taylor (em torno de 0, ou seja, séries de Maclaurin)
# Cada termo é obtido a partir do anterior, o que evita calcular
# factoriais e potências grandes.
# ---------------------------------------------------------------------------
def seno(x, n=10, reduzir=False):
    """
    sin(x) = x - x^3/3! + x^5/5! - ...   (soma dos primeiros n termos)
    Se reduzir=True, x é primeiro reduzido ao intervalo [-pi, pi].
    """
    _validar_termos(n)
    if reduzir:
        x = reduzir_angulo(x)
    termo = x                 # primeiro termo: x^1 / 1!
    soma = 0.0
    for k in range(n):
        soma = soma + termo
        # termo(k+1) = termo(k) * (-x^2) / ((2k+2) * (2k+3))
        termo = termo * (-x * x) / ((2 * k + 2) * (2 * k + 3))
    return soma


def cosseno(x, n=10, reduzir=False):
    """
    cos(x) = 1 - x^2/2! + x^4/4! - ...   (soma dos primeiros n termos)
    Se reduzir=True, x é primeiro reduzido ao intervalo [-pi, pi].
    """
    _validar_termos(n)
    if reduzir:
        x = reduzir_angulo(x)
    termo = 1.0               # primeiro termo: x^0 / 0!
    soma = 0.0
    for k in range(n):
        soma = soma + termo
        # termo(k+1) = termo(k) * (-x^2) / ((2k+1) * (2k+2))
        termo = termo * (-x * x) / ((2 * k + 1) * (2 * k + 2))
    return soma


def tangente(x, n=10, reduzir=False):
    """tan(x) = sin(x) / cos(x), com sin e cos calculados com n termos."""
    c = cosseno(x, n, reduzir)
    if c == 0:
        raise ZeroDivisionError("tan(x) não está definida: cos(x) = 0.")
    return seno(x, n, reduzir) / c


def cotangente(x, n=10, reduzir=False):
    """cot(x) = cos(x) / sin(x), com sin e cos calculados com n termos."""
    s = seno(x, n, reduzir)
    if s == 0:
        raise ZeroDivisionError("cot(x) não está definida: sin(x) = 0.")
    return cosseno(x, n, reduzir) / s


def exponencial(x, n=10):
    """exp(x) = 1 + x + x^2/2! + x^3/3! + ...   (soma dos primeiros n termos)"""
    _validar_termos(n)
    termo = 1.0               # primeiro termo: x^0 / 0!
    soma = 0.0
    for k in range(n):
        soma = soma + termo
        # termo(k+1) = termo(k) * x / (k+1)
        termo = termo * x / (k + 1)
    return soma
