#!/usr/bin/env python3
"""Confere docs/llms.txt e docs/llms-full.txt contra as fontes da marca.

Falha quando os arquivos para assistentes de IA divergem do que está em vigor:
- versão diferente da do contrato;
- cor com nome e hex que não batem com docs/cores/tokens.json;
- hex que não existe em tokens.json;
- palavras vetadas diferentes das do guia (docs/index.html);
- link para urupema.github.io/marca/ que não existe em docs/.

Uso: python3 ferramentas/checar_llms.py   (sai com código 1 se algo falhar)
"""
import html, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"
BASE = "https://urupema.github.io/marca/"
ARQUIVOS = ["llms.txt", "llms-full.txt"]


def cores_do_token():
    dados = json.loads((DOCS / "cores/tokens.json").read_text())
    por_nome, valores = {}, set()

    def andar(no):
        for v in no.values():
            if isinstance(v, dict) and "$value" in v:
                hexa = v["$value"].upper()
                if hexa.startswith("#"):
                    valores.add(hexa)
                    if v.get("name"):
                        por_nome.setdefault(v["name"], hexa)
            elif isinstance(v, dict):
                andar(v)

    andar(dados.get("color", {}))
    return por_nome, valores


def vetadas_do_guia():
    guia = (DOCS / "index.html").read_text()
    bloco = re.search(r'<ul class="vocab nao-usar">(.*?)</ul>', guia, re.S)
    if not bloco:
        return None
    return [html.unescape(x).strip() for x in re.findall(r"<li>(.*?)</li>", bloco.group(1))]


def checar(nome, texto, versao, por_nome, valores, vetadas):
    falhas = []
    if f"Versão {versao}" not in texto:
        falhas.append(f"{nome}: não declara 'Versão {versao}' (versão do contrato)")

    # "Nome (#HEX)" ou "| Nome | #HEX |"
    pares = re.findall(r"([A-ZÀ-Ú][\wÀ-ú ]+?) \((#[0-9A-Fa-f]{6})\)", texto)
    pares += re.findall(r"\|\s*([A-ZÀ-Ú][\wÀ-ú ]+?)\s*\|\s*`?(#[0-9A-Fa-f]{6})`?\s*\|", texto)
    for cor, hexa in pares:
        cor, hexa = cor.strip(), hexa.upper()
        if cor in por_nome and por_nome[cor] != hexa:
            falhas.append(f"{nome}: {cor} {hexa}, mas tokens.json diz {por_nome[cor]}")
    for hexa in set(h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", texto)):
        if hexa not in valores:
            falhas.append(f"{nome}: {hexa} não existe em tokens.json")

    linha = re.search(r"^- Palavras que não usamos: (.+?)\.?$", texto, re.M)
    if vetadas is None:
        falhas.append("guia: lista de palavras que não usamos não encontrada")
    elif not linha:
        if nome == "llms-full.txt":
            falhas.append(f"{nome}: falta a linha '- Palavras que não usamos: ...'")
    else:
        nossas = [x.strip() for x in linha.group(1).split(";")]
        if nossas != vetadas:
            falhas.append(f"{nome}: palavras vetadas {nossas} diferem do guia {vetadas}")

    for alvo in re.findall(re.escape(BASE) + r"([^)\s>`'\"]*)", texto):
        alvo = alvo.split("#")[0]
        if alvo and not (DOCS / alvo).is_file():
            falhas.append(f"{nome}: link para {alvo}, que não existe em docs/")
    return falhas


def main():
    versao = json.loads((RAIZ / "contrato/brand-spec.json").read_text())["meta"]["version"]
    por_nome, valores = cores_do_token()
    vetadas = vetadas_do_guia()
    falhas = []
    for nome in ARQUIVOS:
        caminho = DOCS / nome
        if not caminho.is_file():
            falhas.append(f"{nome}: arquivo ausente")
            continue
        falhas += checar(nome, caminho.read_text(), versao, por_nome, valores, vetadas)
    for f in falhas:
        print("FALHA", f)
    if not falhas:
        print(f"ok: {', '.join(ARQUIVOS)} batem com o contrato {versao}, tokens.json e o guia")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
