# Marca do Instituto Urupema

Guia da marca: https://urupema.github.io/marca/ (fonte em [`docs/`](docs/), publicada pelo GitHub Pages a partir da `main`).

| Pasta | O que tem |
|---|---|
| `docs/` | O guia (`index.html`, `livro.css`) e tudo que ele serve para baixar |
| `docs/logo/` | Masters em SVG, texto em contorno. Ajuste no próprio SVG |
| `docs/modelos/` | Modelos editáveis em HTML; os impressos saem no formato certo pelo navegador |
| `docs/cores/` | Variáveis de cor para CSS e JSON |
| `docs/llms.txt`, `docs/llms-full.txt` | As regras em texto para assistentes de IA: resumo e guia completo |
| `ferramentas/checar_llms.py` | Falha se versão, cores, palavras vetadas ou links desses dois arquivos divergirem do contrato, de `tokens.json` e do guia. Rode antes de publicar: `python3 ferramentas/checar_llms.py` |
| `contrato/brand-spec.json` | Decisões em vigor, para quem opera a marca. Muda junto com o guia |

As imagens `docs/aplicacoes/objeto-*.jpg` (vestuário e objetos) são geradas no FLUX com o logo como referência; nenhuma peça foi produzida.

As fotos em `docs/fotografia/` são provisórias. Para trocar, substitua o arquivo mantendo o nome.
