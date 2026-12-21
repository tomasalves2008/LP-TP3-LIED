"""
Programa de testes - Centro Comercial (resultados experimentais).
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 3(b).

Cada teste compara o resultado do programa com o valor esperado, calculado à mão.
Se alguma verificação (assert) falhar, o programa pára com erro.
Gera ainda o gráfico grafico_ocupacao.png.
"""

import matplotlib.pyplot as plt
import cinema_dados as dados
import cinema_operacoes as op
import cinema_relatorios as rel

centro = dados.criar_centro(dados.CONFIGURACAO_INICIAL)

# ---------------------------------------------------------------------------
print("=" * 70)
print("TESTE 1 - Lotação e preço de cada sala (configuração das 5 salas)")
print("=" * 70)
esperado = {"Sala 1": 80, "Sala 2": 120, "Sala 3": 48, "Sala 4": 168, "Sala 5": 30}
for nome, sala in centro.items():
    cap = op.capacidade(sala)
    print(f"{nome}: {sala['filas']} x {sala['colunas']} = {cap} lugares, "
          f"{sala['preco']:.2f} euros")
    assert cap == esperado[nome]
assert op.capacidade_total_centro(centro) == 446 * 3
print("OK - lotações diferentes por sala e 3 sessões por sala "
      f"({op.capacidade_total_centro(centro)} lugares/dia no Centro)\n")

# ---------------------------------------------------------------------------
print("=" * 70)
print("TESTE 2 - Reservas (válidas e inválidas)")
print("=" * 70)
# (sala, sessão, fila, n, resultado esperado)
reservas = [
    ("Sala 1", "15h00", 1, 4, True),     # lugares A-D
    ("Sala 1", "15h00", 1, 6, True),     # lugares E-J (fila fica cheia)
    ("Sala 1", "15h00", 1, 1, False),    # fila 1 cheia -> sem lugares consecutivos
    ("Sala 1", "15h00", 2, 3, True),     # outra fila
    ("Sala 1", "18h00", 1, 5, True),     # outra sessão: fila 1 está livre
    ("Sala 2", "21h00", 5, 12, True),    # fila inteira (12 lugares)
    ("Sala 3", "15h00", 3, 9, False),    # 9 > 8 colunas desta sala
    ("Sala 3", "15h00", 7, 2, False),    # fila 7 não existe (sala com 6 filas)
    ("Sala 4", "18h00", 10, 14, True),   # fila inteira (14 lugares)
    ("Sala 5", "21h00", 1, 6, True),     # fila inteira (6 lugares)
    ("Sala 5", "21h00", 1, 1, False),    # fila 1 cheia
    ("Sala 5", "21h00", 2, 3, True),
]
for nome, hora, fila, n, esperado_ok in reservas:
    ok, resultado = op.reservar(centro[nome], hora, fila, n)
    if ok:
        texto = (f"reservado: lugares {dados.LETRAS[resultado]} a "
                 f"{dados.LETRAS[resultado + n - 1]}")
    else:
        texto = f"recusado: {resultado}"
    print(f"{nome}, {hora}, fila {fila}, {n} lugar(es) -> {texto}")
    assert ok == esperado_ok
print("OK - todas as reservas tiveram o resultado esperado\n")

# ---------------------------------------------------------------------------
print("=" * 70)
print("TESTE 3 - Mapas de lugares (sessões independentes na mesma sala)")
print("=" * 70)
rel.mostrar_mapa("Sala 1", centro["Sala 1"], "15h00")
rel.mostrar_mapa("Sala 1", centro["Sala 1"], "18h00")
assert op.lugares_ocupados(centro["Sala 1"], "21h00") == 0
print("OK - a sessão das 21h00 da Sala 1 continua vazia\n")

# ---------------------------------------------------------------------------
print("=" * 70)
print("TESTE 4 - Ocupação e valor acumulado por sala e para o Centro")
print("=" * 70)
for nome in centro:
    rel.relatorio_sala(nome, centro[nome])
rel.relatorio_centro(centro)

# Valores esperados, calculados à mão a partir das reservas do teste 2:
#   Sala 1: 4+6+3 (15h00) + 5 (18h00) = 18 lugares x 7.50 = 135.00
#   Sala 2: 12 x 8.50 = 102.00      Sala 3: 0
#   Sala 4: 14 x 9.50 = 133.00      Sala 5: (6+3) x 12.00 = 108.00
#   Centro: 53 lugares, 478.00 euros
assert op.ocupados_sala(centro["Sala 1"]) == 18
assert abs(op.receita_sala(centro["Sala 1"]) - 135.00) < 1e-9
assert abs(op.receita_sala(centro["Sala 2"]) - 102.00) < 1e-9
assert op.receita_sala(centro["Sala 3"]) == 0
assert abs(op.receita_sala(centro["Sala 4"]) - 133.00) < 1e-9
assert abs(op.receita_sala(centro["Sala 5"]) - 108.00) < 1e-9
assert op.ocupados_centro(centro) == 53
assert abs(op.receita_centro(centro) - 478.00) < 1e-9
print("OK - ocupação e receitas coincidem com os valores calculados à mão\n")

# ---------------------------------------------------------------------------
print("=" * 70)
print("TESTE 5 - Reconfiguração de salas")
print("=" * 70)
ok, msg = op.reconfigurar_sala(centro, "Sala 1", 9, 10, 8.00)
print(f"Sala 1 (já tem bilhetes vendidos): {msg}")
assert ok == False
ok, msg = op.reconfigurar_sala(centro, "Sala 3", 7, 9, 7.00)
print(f"Sala 3 (sem bilhetes vendidos)   : {msg}")
assert ok == True and op.capacidade(centro["Sala 3"]) == 63
ok, msg = op.reconfigurar_sala(centro, "Sala 3", 40, 9, 7.00)
print(f"Sala 3 com 40 filas              : {msg}")
assert ok == False
print("OK - a configuração só é alterada quando é seguro\n")

# ---------------------------------------------------------------------------
# Gráfico: lugares ocupados por sala e sessão (antes da reconfiguração: recalcular)
centro_g = dados.criar_centro(dados.CONFIGURACAO_INICIAL)
for nome, hora, fila, n, esperado_ok in reservas:
    op.reservar(centro_g[nome], hora, fila, n)

nomes = list(centro_g.keys())
largura = 0.25
plt.figure(figsize=(9, 5))
for k in range(len(dados.SESSOES)):
    hora = dados.SESSOES[k]
    valores = []
    for nome in nomes:
        valores.append(op.lugares_ocupados(centro_g[nome], hora))
    posicoes = [i + k * largura for i in range(len(nomes))]
    plt.bar(posicoes, valores, width=largura, label=hora)
plt.xticks([i + largura for i in range(len(nomes))], nomes)
plt.title("Lugares ocupados por sala e sessão")
plt.xlabel("Sala")
plt.ylabel("Lugares ocupados")
plt.legend(title="Sessão")
plt.grid(True, axis="y")
plt.tight_layout()
plt.savefig("grafico_ocupacao.png", dpi=150)
print("Gráfico guardado em grafico_ocupacao.png")
