"""
Módulo dash_html - geração de uma página HTML (parte opcional do exercício 4).
Laboratório de Programação (LP) - LIED - Trabalho Prático 3, exercício 4.

A página tem texto, tabelas e gráficos (ficheiros PNG referenciados pelo nome),
por isso deve ficar na mesma pasta que os PNG para ser aberta num browser.
"""

import dash_analises as an

ESTILO = """
body { font-family: Arial, Helvetica, sans-serif; max-width: 980px; margin: 30px auto;
       padding: 0 16px; color: #222; line-height: 1.5; }
h1 { border-bottom: 3px solid #1f5fa8; padding-bottom: 6px; }
h2 { color: #1f5fa8; margin-top: 36px; }
img { max-width: 100%; border: 1px solid #ccc; }
table { border-collapse: collapse; font-size: 13px; margin: 12px 0; }
th, td { border: 1px solid #ccc; padding: 4px 8px; text-align: right; }
th { background: #eef3fa; }
.tabela-larga { overflow-x: auto; }
.nota { color: #555; font-size: 13px; }
"""


def gerar_html(titulo, blocos, ficheiro):
    """
    Escreve a página HTML.
    'blocos' é uma lista de dicionários com as chaves:
        titulo  : título da secção
        texto   : parágrafo explicativo
        imagem  : nome do ficheiro PNG (opcional)
        tabela  : DataFrame com índice de datas (opcional)
        tabela_simples : DataFrame sem datas no índice (opcional)
    """
    partes = []
    partes.append("<!DOCTYPE html>")
    partes.append('<html lang="pt">')
    partes.append("<head>")
    partes.append('<meta charset="utf-8">')
    partes.append(f"<title>{titulo}</title>")
    partes.append(f"<style>{ESTILO}</style>")
    partes.append("</head>")
    partes.append("<body>")
    partes.append(f"<h1>{titulo}</h1>")
    partes.append('<p class="nota">Fonte dos dados: Banco de Portugal, BPstat '
                  '(https://bpstat.bportugal.pt). Valores em milhões de euros.</p>')

    for bloco in blocos:
        partes.append(f"<h2>{bloco['titulo']}</h2>")
        partes.append(f"<p>{bloco['texto']}</p>")
        if "imagem" in bloco:
            partes.append(f'<p><img src="{bloco["imagem"]}" alt="{bloco["titulo"]}"></p>')
        if "tabela" in bloco:
            tabela = an.texto_datas(bloco["tabela"]).round(2)
            partes.append('<div class="tabela-larga">' + tabela.to_html(border=0) + "</div>")
        if "tabela_simples" in bloco:
            tabela = bloco["tabela_simples"].round(2)
            partes.append('<div class="tabela-larga">' + tabela.to_html(border=0) + "</div>")

    partes.append("</body>")
    partes.append("</html>")

    with open(ficheiro, "w", encoding="utf-8") as f:
        f.write("\n".join(partes))
