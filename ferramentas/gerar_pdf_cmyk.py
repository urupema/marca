#!/usr/bin/env python3
"""Gera os PDF vetoriais em CMYK do logo, para gráfica.

Lê os SVG de docs/logo e grava docs/logo/impressao/*.pdf trocando cada cor
sRGB pelo CMYK do guia, uma vez para papel couché e outra para papel offset
(sufixo -offset; só o Urucum muda). Campo escuro sai em preto puro (K100)
para não borrar no registro; Campo claro sai como branco do papel.

Uso: python3 ferramentas/gerar_pdf_cmyk.py   (pede svglib, reportlab e pikepdf)
"""
import pathlib

import pikepdf
from reportlab.graphics import renderPDF
from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen.canvas import Canvas
from svglib.svglib import svg2rlg

RAIZ = pathlib.Path(__file__).resolve().parent.parent / "docs" / "logo"
CMYK = {
    "0b0c0e": CMYKColor(0, 0, 0, 1),        # Campo escuro: preto puro
    "f2551c": CMYKColor(0, 0.76, 0.91, 0),  # Urucum, couché
    "f2f3f4": CMYKColor(0, 0, 0, 0),        # Campo claro: branco do papel
    "5a616a": CMYKColor(0, 0, 0, 0.7),      # Texto reduzido: retícula de preto, uma tinta só
}
ARQUIVOS = {
    "assinatura-horizontal": "assinatura-horizontal-cmyk",
    "assinatura-horizontal-negativa": "assinatura-horizontal-negativa-cmyk",
    "assinatura-vertical": "assinatura-vertical-cmyk",
    "assinatura-vertical-negativa": "assinatura-vertical-negativa-cmyk",
    "simbolo": "simbolo-cmyk",
    "simbolo-negativa": "simbolo-negativa-cmyk",
    "assinatura-horizontal-mono": "assinatura-horizontal-preto",
    "simbolo-mono": "simbolo-preto",
}


URUCUM_OFFSET = CMYKColor(0, 0.75, 1, 0)


def troca(no, cmyk=CMYK):
    for attr in ("fillColor", "strokeColor"):
        cor = getattr(no, attr, None)
        if cor is not None and hasattr(cor, "hexval"):
            chave = cor.hexval()[2:].lower()
            if chave not in cmyk:
                raise SystemExit(f"cor sem CMYK definido: #{chave}")
            setattr(no, attr, cmyk[chave])
    for filho in getattr(no, "contents", []) or []:
        troca(filho, cmyk)


def limpa(arq):
    """Tira do PDF o que o desenho não usa: o preto RGB do estado inicial e as fontes."""
    with pikepdf.open(arq, allow_overwriting_input=True) as pdf:
        pagina = pdf.pages[0]
        ops = []
        for operandos, operador in pikepdf.parse_content_stream(pagina):
            nome = str(operador)
            if nome in ("BT", "ET", "Tf", "TL", "rg", "RG"):
                continue
            ops.append((operandos, operador))
        pagina.Contents = pdf.make_stream(pikepdf.unparse_content_stream(ops))
        if "/Font" in pagina.Resources:
            del pagina.Resources["/Font"]
        pdf.remove_unreferenced_resources()
        pdf.save(arq)


def main():
    saida = RAIZ / "impressao"
    saida.mkdir(exist_ok=True)
    offset = {**CMYK, "f2551c": URUCUM_OFFSET}
    pares = [(o, d, CMYK) for o, d in ARQUIVOS.items()]
    pares += [(o, f"{d}-offset", offset) for o, d in ARQUIVOS.items() if d.endswith("-cmyk")]
    for origem, destino, cmyk in pares:
        desenho = svg2rlg(str(RAIZ / f"{origem}.svg"))
        troca(desenho, cmyk)
        tela = Canvas(str(saida / f"{destino}.pdf"), pagesize=(desenho.width, desenho.height), pageCompression=0)
        tela._preamble = "1 0 0 1 0 0 cm"
        tela.setTitle(f"Instituto Urupema, {destino}")
        tela.setAuthor("Instituto Urupema")
        renderPDF.draw(desenho, tela, 0, 0)
        tela.save()
        limpa(saida / f"{destino}.pdf")
        print("ok", destino)


if __name__ == "__main__":
    main()
