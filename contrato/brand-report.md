# Instituto Urupema — relatório da marca

Estado em 19 dez 2026, contrato 3.7.0, guia publicado em urupema.github.io/marca. Reescrito inteiro a cada sessão.

## Estágio atual

PACKAGE na direção **Malha de estado** (ratificada pelo dono em 16 dez 2026). Fontes, quatro cores, símbolo e critérios não mudaram desde a ratificação. A 3.6.0 acrescentou vestuário e objetos (11.4) e a revisão de diagramação e responsividade. A 3.7.0 resolveu, com aprovação do dono, oito pares de regras que se contradiziam: as seis regras básicas são as mesmas no guia e no `llms.txt`; o algarismo nunca é Urucum, o valor que importa ganha a barra; estado nunca é Urucum; "uma vez" vale para o que se vê de uma vez (página, tela, objeto); o logo fica em cor; produto endossado usa o próprio ícone, sem o símbolo do Instituto; a tabela de contraste mostra todos os pares e proíbe só por regra da marca ou abaixo de 3 : 1 (36 permitidos, eram 28); o tamanho mínimo diz também a largura do arquivo, que traz o respiro. Na mesma edição, o texto do guia e do `llms` foi enxugado: aberturas que descreviam a marca viraram instrução; metáforas, adjetivos de qualidade e regras repetidas entre seções saíram (Urucum uma vez fica só em 04.2); "papel" passou a significar só papel impresso (função nas tabelas) e "fonte de registro" virou JetBrains Mono, pelo nome. O `llms.txt` segue a especificação llmstxt.org 2.1 (sem a seção Optional), o guia o anuncia no `<head>` (rel describedby e alternate) e em 12.1, e ganhou um bloco de valores para gerar, escrito a partir de dois testes com agentes isolados que só tinham o arquivo: no primeiro faltavam cores de estado, nomes de variáveis, tema de tela e escopo do registro; no segundo, só detalhes, já fechados. As variáveis `--papel-*` e a ideia ratificada ("A malha vem antes do fluxo.") não mudaram. O trabalho do estúdio está fechado: o que falta são verdades e decisões do dono, listadas em Pendências.

| Estágio | Estado | Observação |
|---|---|---|
| GROUND | satisfeito | briefing mestre, contrato, guia e a aplicação no IdP |
| FRAME | satisfeito | quatro critérios pareados confirmados pelo dono |
| DIVERGE | satisfeito | três linhagens em prancha ao lado do piso |
| COMMIT DIRECTION | satisfeito | dono ratificou |
| BUILD SYSTEM | satisfeito | masters, contrato 3.7.0, arquivos de gráfica em CMYK |
| TEST IN USE | satisfeito | todas as peças declaradas renderizadas; vestuário e objetos como conceito |
| PACKAGE | provisório | o guia não é final enquanto durarem os bloqueios do dono (Pendências, 1 a 7) |

## Critérios de direção em vigor

1. Computacional, mas não cyber.
2. Do futuro, mas não da moda.
3. De confiança, mas não cartorial nem editorial: prova como estado de sistema.
4. Brasileira pelo método, mas não artesanal: a malha é estrutura de dados.

Evitar a leitura de editora ou fundação cultural, de SaaS ou documentação de desenvolvedor genéricos, de empresa de cibersegurança.

## Quem julgou a edição em vigor

- **O guia inteiro**, na 3.5.0: avaliador isolado, ao lado dos guias públicos de IBM, GitHub e Nubank. "Aprovado com ressalvas"; a prova como estado de sistema supera as três referências; o que falta até o topo é de sistema (par tipográfico) e de ritmo. A 3.5.1 foi comparada às cegas com a 3.5.0 por dois pares de avaliadores em ordens trocadas; valeu só o que os dois disseram igual, e o que disseram ser piora foi corrigido. Essas correções foram inspecionadas só pelo autor.
- **Transferência**: quatro leitores isolados (gráfica, programador, designer, redator) trabalharam só com o guia; as lacunas foram fechadas na 3.4.0 e o teste não foi repetido. O método de ícone foi testado por um leitor isolado que desenhou cinco ícones novos na família.
- **Diagramação e responsividade da 3.6.0**: medida pelo estúdio em dez larguras (320 a 1440 px) e na impressão em A3, depois lida por um revisor isolado sobre capturas em 1440, 1024, 768 e 390. Dos vinte apontamentos, dezoito entraram; os dois mantidos estão abaixo. Sem rolagem lateral em nenhuma largura; a impressão tem 61 páginas sem página órfã.
- **Vestuário e objetos (11.4)**: cada imagem conferida ampliada contra o master pelo autor; não julgado por avaliador isolado.
- **3.7.0**: só texto e quatro modelos com o logo de volta em cor; conferida pelo autor nas capturas, nas verificações do pacote e no PDF, que mantém a paginação. A revisão de escrita foi julgada pelo autor, sem avaliador isolado, contra as regras de escrita do guia.
- Nada disso é evidência de público.

## Apontado e mantido, para decisão do dono

- **Leitura de época.** Grotesca com mono sobre quase-preto e um laranja é o idioma de tecnologia de 2021–25; o que envelhece bem é a malha com dado e o registro. Fontes e cores são direção ratificada.
- **Risco de leitura "documentação de desenvolvedor"** nas listas de regras em duas colunas, que se repetem em doze seções, nas tabelas de variáveis e nos painéis. O remédio (uma peça grande ou uma figura por bloco de regras) é redesenho de seção.
- **Brasileira pelo método** aparece no nome, no Urucum, na vírgula decimal e no texto; nada visual carrega esse critério.
- **Carimbo circular** lê cartorial e leva a frase da marca em volta; só vale no papel.
- **Ícones de sistema**: barras truncadas; o do IdP lê como rosto; a regra de oito barras limita a casa a oito sistemas.
- **A frase "Refinar tecnologia em bem comum"** usa regência que não é a do português.
- **Nomes das variáveis** misturam inglês e português (`--color-*`, `--papel-*`).
- **Duas formas de subseção** ficam: título à esquerda para texto, em largura total para tabela ou prancha; a unificação piorava a página.
- **Da revisão de diagramação, mantidos**: cartões de 03.5 em uma coluna no celular (em duas, o símbolo fica pequeno demais para ver o erro) e o título da faixa com reticência ao lado de ÍNDICE no celular. Ficam de propósito o recorte do exemplo de uso errado em 03.5, o favicon em tamanho real em 03.3 e o alvo de toque dos links dentro do texto.
- **Das telas de produto, não aplicado**: no painel, nós de armazenamento e CPU sem barra e a barra apagada pouco visível no escuro; na Forja, "Revogar autorização" com o mesmo peso de "Ver código" e direção da trilha só pela numeração; o ícone de Origem pode ler "recuo" sem o rótulo.

## Maturidade por ponto de contato

| Ponto de contato | Maturidade | Nota |
|---|---|---|
| Guia da marca (tela, celular, impressão) | protótipo testado | publicado; não é final enquanto durarem os bloqueios do dono |
| Símbolo e assinaturas | master final em SVG e em PDF CMYK | PDF só para couché, sem perfil de saída embutido; INSTITUTO em K70 |
| Carimbo e relevo seco | master final em SVG | relevo físico não testado |
| Ícones de interface | master final em SVG | seis ícones; método testado por um leitor isolado |
| Site institucional (mesa e celular) | protótipo testado | números da malha são de exemplo |
| Proposta, relatório, apresentação, certificado | protótipo testado | conteúdo ilustrativo |
| Forja, evidência de execução | protótipo testado | |
| Infraestrutura, painel | protótipo testado | números de exemplo |
| Formação no celular | protótipo testado | foto provisória |
| Parceria, coassinatura | protótipo testado | marcas de parceiros são substitutas neutras |
| Selo de verificação | protótipo testado | |
| Card, crachá, assinatura de e-mail, favicon, avatar | protótipo testado | crachá não produzido como objeto; telefone da assinatura é de enchimento |
| Vestuário e objetos (doze peças de vestuário, três vistas de caderno, garrafa, caneca, sacola) | conceito | imagens geradas no FLUX com o arquivo do logo como referência; nenhuma peça produzida; as seis regras de 11.4 ratificadas pelo dono em 18 dez 2026 |
| IdP (login, e-mail, documentação) | aplicado em produção | urupema/idp#63 mesclado; e2e e axe passaram |

## Pendências

Bloqueiam a publicação como final; só o dono resolve:

1. **Fotografia.** A única foto do guia e a do modelo de formação não são registro do Instituto. Trocar por registro real ou publicar 07.1 só com as regras.
2. **Natureza jurídica.** 08.6 e o `llms-full.txt` dizem que "ICT privada sem fins lucrativos" depende do estatuto. Confirmar e retirar a ressalva, ou tirar a expressão.
3. **Afirmações institucionais prontas para copiar** (02.1, 05.3, 08.3): infraestrutura própria, plataformas, transferência de conhecimento, formação com encaminhamento a trabalho. Cada uma precisa ser verdadeira hoje.
4. **Responsável pela marca**: nome e canal, citado em 04.1, 09.2 e 12.3 como saída para toda dúvida.
5. **Tinta especial do Urucum**: em offset o Urucum sai da gama do CMYK; a referência se escolhe com leque físico na mão.
6. **Domínio**: o guia diz urupema.github.io/marca; as peças usam institutourupema.org.
7. **Dados de enchimento**: telefone "+55 11 0000-0000"; "Trilha de engenharia de dados" e "registro de execuções da Forja" aparecem como reais.

Decisões do dono que não bloqueiam:

- **Números públicos reais** (aceleradores, nós, parceiros, execuções). Até lá, malha com número de exemplo não vai para peça pública.
- **Apresentação institucional em inglês.**

Dependências de realidade e de capacidade:

- O mínimo de 12 mm para relevo, serigrafia e bordado é recomendação de estúdio; pede prova de produção. Nenhuma peça física foi produzida ou fotografada.
- Para a gráfica faltam o PDF com os valores de offset, as fontes fora de WOFF2 e um arquivo de carimbo.
- Não há espécime de movimento nem arquivos-fonte de designer; o guia entrega SVG, PDF, PNG, CSS e modelos em HTML.
- Os produtos reais (IdP, Forja, Chat) e o site trocam ícones, tokens e fontes por conta de quem os mantém; este repositório não edita esses sistemas.
- O artefato é `docs/index.html` com `docs/livro.css`; a próxima edição parte desses dois arquivos. As referências e os resultados do FLUX estão na biblioteca do FLUX Studio do dono.
