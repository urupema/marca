# Instituto Urupema — relatório da marca

Estado em 16 dez 2026, contrato 3.4.0. Reescrito inteiro a cada sessão.

## Estágio atual

PACKAGE refeito na direção **Malha de estado** (ratificada pelo dono em 16 dez 2026). A direção não mudou nesta sessão: fontes, quatro cores, símbolo e critérios são os mesmos. Mudaram o guia, que foi redesenhado inteiro, e o contrato, que ganhou os dados de produção que faltavam (3.4.0). O ramo `ennio/cool-gauss-0s6ecq` leva a 3.4.0; o site publicado continua na 3.3.0 até um PR ser pedido e mesclado.

| Estágio | Estado | Observação |
|---|---|---|
| GROUND | satisfeito | briefing mestre, contrato, guia e a aplicação no IdP |
| FRAME | satisfeito | quatro critérios pareados confirmados pelo dono |
| DIVERGE | satisfeito | três linhagens em prancha ao lado do piso |
| COMMIT DIRECTION | satisfeito | dono ratificou |
| BUILD SYSTEM | satisfeito | masters, contrato 3.4.0, arquivos de gráfica em CMYK |
| TEST IN USE | satisfeito | todas as peças declaradas renderizadas; modelos recapturados |
| PACKAGE | satisfeito, com as pendências abaixo | guia julgado às cegas ao lado da barra em três rodadas; teste de transferência com quatro leitores |

## Critérios de direção em vigor

1. Computacional, mas não cyber.
2. Do futuro, mas não da moda.
3. De confiança, mas não cartorial nem editorial: prova como estado de sistema.
4. Brasileira pelo método, mas não artesanal: a malha é estrutura de dados.

Evitar a leitura de editora ou fundação cultural, de SaaS ou documentação de desenvolvedor genéricos, de empresa de cibersegurança.

## O que mudou na 3.4.0

- **Guia redesenhado.** Doze seções, cada uma com abertura de página inteira em Campo escuro e uma prancha própria, faixa de seção fixa, blocos numerados e registro no fecho. A malha conta coisas do próprio guia: as 12 seções na capa, as 40 combinações de contraste na abertura de Elementos (28 acesas, conferíveis na tabela 04.5), as oito barras de sistema em Produtos.
- **Edição impressa.** A3 deitado, 53 páginas, com cabeça e número de página, aberturas sangradas, um modelo por prancha de página inteira e a lista de arquivos com o caminho de cada um.
- **Dados de gráfica.** CMYK por papel (couché e offset, perfis FOGRA51 e FOGRA52), oito PDF vetoriais em CMYK e em preto, tamanhos mínimos por assinatura e por processo, respiro separado da célula de página.
- **Para quem programa.** As variáveis de papel (`--papel-*`), que trocam com o tema, passam a ser as documentadas; os valores fixos (`--color-*`) ficam como referência. Trecho de `head` com os arquivos do próprio sistema; foco de teclado nos componentes.
- **Formatos de escrita.** Nome, títulos, datas, números, identificadores, legenda de malha e o marcador de dado que falta.
- **Parceiros.** As três situações em leiaute vivo, cada regra ao lado da demonstração.
- `llms.txt` e `llms-full.txt` acompanham tudo isso; `ferramentas/checar_llms.py` confere.

## Quem julgou

- **Três julgamentos cegos em contexto isolado**, cada um por um avaliador que não viu o processo, com as capturas do guia em mesa (1440), celular (390) e impressão, ao lado da barra: os guias públicos de GitHub, IBM e Nubank. Sem notas.
  - Primeiro (versão intermediária): "sim, depois das correções; do jeito que está, não, porque o PDF não se entrega".
  - Segundo (duas leituras independentes da versão corrigida): as duas deram "sim, depois da lista de correções", com listas quase iguais. Ao lado da barra: acima do GitHub como documento próprio e igual em utilidade; abaixo da IBM em profundidade e obra real, igual em disciplina; acima do Nubank em ofício e utilidade, abaixo em calor. O que acharam de fato impressionante: a malha é dado conferível, do logo ao cronograma da proposta, à capacidade e à arquitetura de produtos.
  - Terceiro (versão atual): ver "Último julgamento".
- **Teste de transferência em contexto isolado**, com quatro leitores (gráfica, programador, designer, redator) trabalhando só com o guia. Redator: sim. Gráfica e designer: sim, com suposições. Programador: não. As lacunas apontadas foram fechadas na 3.4.0 (variáveis de papel, ícone por uso, tinta e papel, escala tipográfica única, ordem da malha). O teste não foi repetido depois das correções.
- Nada disso é evidência de público.

## Apontado e mantido, para decisão do dono

- **Leitura de época.** Grotesca com mono sobre quase-preto e um laranja é o idioma de tecnologia de 2021–25. Os três avaliadores disseram o mesmo: o que envelhece bem é a malha com dado e o registro, não a superfície. Fontes e cores são direção ratificada; não foram mexidas.
- **Risco residual de leitura "documentação de desenvolvedor"** nas listas de regras, nas tabelas de variáveis e nos painéis. Só a malha separa.
- **Brasileira pelo método** aparece no nome, no Urucum, na vírgula decimal e no texto; nada visual carrega esse critério.
- **Carimbo circular** lê cartorial e leva a frase da marca em volta. É ativo aprovado e só vale no papel.
- **Ícone do IdP** lê como rosto para um dos avaliadores. Redesenho é opção, não defeito.
- **Nomes das variáveis** misturam inglês e português (`--color-*`, `--papel-*`).
- **Aberturas só tipográficas** (Ideia, Tipografia, Texto, Arquivos): sugeriram uma malha contada por seção. Não foi feito porque não há ali um dado real para contar; malha sem dado é proibida pela própria marca.
- **Listas de regras** repetem o mesmo componente em doze seções; a monotonia foi apontada como terceira fraqueza.

## Maturidade por ponto de contato

| Ponto de contato | Maturidade | Nota |
|---|---|---|
| Guia da marca (tela, celular, impressão) | final | julgado às cegas ao lado da barra |
| Símbolo e assinaturas | master final em SVG e em PDF CMYK | PDF só para couché, sem perfil de saída embutido; INSTITUTO em K70 |
| Carimbo e relevo seco | master final em SVG | relevo físico não testado |
| Site institucional (mesa e celular) | protótipo testado | números da malha são de exemplo |
| Proposta, relatório, apresentação, certificado | protótipo testado | conteúdo ilustrativo |
| Forja, evidência de execução | protótipo testado | |
| Infraestrutura, painel | protótipo testado | números de exemplo |
| Formação no celular | protótipo testado | foto provisória |
| Parceria, coassinatura | protótipo testado | marcas de parceiros são substitutas neutras |
| Selo de verificação | protótipo testado | |
| Card, crachá, assinatura de e-mail, favicon, avatar | protótipo testado | crachá não produzido como objeto |
| IdP (login, e-mail, documentação) | aplicado em produção | urupema/idp#63 mesclado; e2e e axe passaram |

## Pendências

Verdades e autoridade que só o dono tem:

- **Tinta especial do Urucum.** Em papel offset o Urucum sai da gama do CMYK. A referência (Pantone ou equivalente) se escolhe com leque físico na mão; nenhuma está em vigor e nenhuma foi inventada.
- **Números públicos reais** (aceleradores, nós, parceiros, execuções, horas). Até lá, malha com número de exemplo não vai para peça pública.
- **Fotografia real.** As duas fotos do guia são provisórias e estão declaradas como tal.
- **Responsável pela marca**: nome e contato, que o guia cita sem identificar.
- **Apresentação institucional em inglês.**
- **Publicar a 3.4.0**: pede PR do ramo para a `main`.

Dependências de realidade e de capacidade:

- O mínimo de 12 mm para uma tinta em relevo, serigrafia e bordado é recomendação de estúdio; pede prova de produção.
- Não há espécime de movimento nem arquivos-fonte de designer (Figma ou equivalente); o guia entrega SVG, PDF, PNG, CSS e os modelos em HTML.
- Nenhuma aplicação em objeto físico foi produzida ou fotografada.
- O gerador do guia vive só no rascunho da sessão. O artefato é `docs/index.html` com `docs/livro.css`; a próxima edição parte desses dois arquivos.
- Quem mantém o site e os produtos reais troca tokens e fontes por conta própria; este repositório não edita esses sistemas.

## Último julgamento

Terceiro avaliador isolado, sobre a versão corrigida, em mesa, celular e todas as páginas impressas: **"sim, depois da lista de correções"**. Ao lado da barra: acima do GitHub como documento e igual em utilidade; abaixo da IBM em profundidade, igual em tipografia; acima do Nubank em rigor e utilidade, abaixo em calor. De fato impressionante, nas palavras dele: o guia obedece à própria regra do dado (a malha da abertura de Elementos codifica a tabela de contraste, contada linha a linha; a capa são as doze seções; os ícones de sistema ocupam barras reais do símbolo) e a lista de arquivos impressa traz o caminho de cada um.

A lista dele foi aplicada: títulos grandes sem palavra sozinha na última linha (capa, aberturas, painel), miolo dos modelos A4 em branco, paridade de parceiros no celular, e a paginação impressa (de 59 para 53 páginas, sem bloco solto). Essas últimas correções foram inspecionadas só pelo autor; nenhum avaliador isolado viu a versão final.

Mantido do terceiro julgamento, além do que já está em "Apontado e mantido": as telas de Forja e do painel, sem a malha, leem como painel administrativo qualquer; os seis ícones de interface são genéricos (sugestão: redesenhar a partir da barra); apresentação, card e assinatura de e-mail ocupam pouco da prancha impressa.
