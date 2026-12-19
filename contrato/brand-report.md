# Instituto Urupema — relatório da marca

Estado em 19 dez 2026, contrato e guia 3.8.0. O site urupema.github.io/marca publica a 3.8.0 quando o ramo entrar na principal; até lá serve a 3.7.0. Reescrito inteiro a cada sessão.

## Estágio atual

PACKAGE na direção **Malha de estado**, ratificada pelo dono em 16 dez 2026. Fontes, quatro cores, símbolo e critérios estão como foram ratificados. O trabalho do estúdio está fechado; não falta verdade do dono; falta evidência (tabela abaixo).

A 3.8.0 fecha o que a auditoria da 3.7.0 achou. Cada decisão saiu da ideia da marca, não de preferência:

- **A peça decide o campo, não o aparelho de quem lê.** Só a documentação de produto segue o tema do sistema (`data-tema="sistema"`, agora entregue em `tokens.css`); toda outra leitura longa fica em Campo claro.
- **O Urucum é contado pelo que se vê de uma vez**: página ou tela. A barra de decisão deixou de dizer "na peça".
- **Sem prova, não é oficial.** Campo de registro sem dado leva o marcador, e a peça só sai como oficial sem marcador.
- **Um logo por peça de roupa**, como o contrato já dizia; saiu a frase que admitia dois lados.
- **Onde a cor não se reproduz, a marca não finge.** Em papel offset o Urucum vai só no miolo; peça em que ele decide sai em couché, até existir tinta especial.
- **Pergunta e exceção ficam registradas.** O guia aponta github.com/urupema/marca/issues como canal; o responsável é Ennio P. Lopes.

Entraram como arquivo: PDF de gráfica para papel offset, as duas fontes em TTF para instalar, o campo de formulário com erro em `componentes.css`, a mesa dos modelos em Superfície (era um cinza fora dos tokens). O contrato ganhou `book.readers`. Ficam sem mudança, por serem ratificadas ou públicas, a ideia "A malha vem antes do fluxo." e as variáveis `--papel-*`.

O `llms.txt` segue a especificação llmstxt.org 2.1 e é anunciado no `<head>` do guia e em 12.1. Seu bloco "Valores para gerar sem abrir o guia" foi fechado em três rodadas com agentes isolados que só tinham o arquivo; na terceira, os erros restantes vinham de informação ausente e foram corrigidos. O arquivo só é lido quando alguém passa o endereço ao assistente: nenhum robô de IA o procura sozinho.

| Estágio | Estado | Observação |
|---|---|---|
| GROUND | satisfeito | briefing mestre, contrato, guia e a aplicação no IdP |
| FRAME | satisfeito | quatro critérios pareados confirmados pelo dono |
| DIVERGE | satisfeito | três linhagens em prancha ao lado do piso |
| COMMIT DIRECTION | satisfeito | dono ratificou |
| BUILD SYSTEM | satisfeito | masters, contrato 3.8.0, arquivos de gráfica em CMYK para couché e offset |
| TEST IN USE | satisfeito | todas as peças declaradas renderizadas; vestuário e objetos como conceito |
| PACKAGE | provisório | sem bloqueio do dono; expressão julgada na 3.8.0; aberturas redesenhadas, julgadas e relidas |

## Critérios de direção em vigor

1. Computacional, mas não cyber.
2. Do futuro, mas não da moda.
3. De confiança, mas não cartorial nem editorial: prova como estado de sistema.
4. Brasileira pelo método, mas não artesanal: a malha é estrutura de dados.

Evitar a leitura de editora ou fundação cultural, de SaaS ou documentação de desenvolvedor genéricos, de empresa de cibersegurança.

## Quem julgou a edição em vigor

- **O guia inteiro**, na 3.5.0: avaliador isolado, ao lado dos guias públicos de IBM, GitHub e Nubank. "Aprovado com ressalvas"; a prova como estado de sistema supera as três referências; o que falta até o topo é de sistema (par tipográfico) e de ritmo. A 3.5.1 foi comparada às cegas com a 3.5.0 por dois pares de avaliadores em ordens trocadas; valeu só o que os dois disseram igual.
- **Transferência**, na 3.7.0: dois leitores isolados (designer com gráfica; programador com redator) fizeram oito tarefas só com o guia, sem valor errado, logo redesenhado ou dado inventado; as lacunas que relataram foram conferidas pelo autor no guia. Um juiz de texto isolado leu o texto extraído contra as regras de escrita. O método de ícone foi testado, na 3.4.0, por um leitor isolado que desenhou cinco ícones novos.
- **Diagramação e responsividade**: lidas por um revisor isolado em quatro larguras na 3.7.0. Na 3.8.0, medidas pelo estúdio em oito larguras (320 a 1440 px), sem rolagem lateral; a impressão tem 63 páginas. Os trechos alterados foram vistos pelo autor em mesa e celular.
- **`llms.txt`**, até a 3.7.0: três rodadas de agentes isolados geraram card, tela de entrada, componentes, texto e painel só com o arquivo; os erros foram conferidos pelo autor contra o guia.
- **Regras da 3.8.0**: um leitor isolado respondeu treze tarefas só com o texto extraído do guia. Onze tinham uma resposta só; as duas com duas respostas (salto de escala, canal para dúvida) e quatro contradições que ele achou no caminho (serigrafia, tema do fluxo curto, Urucum texto sobre escuro, responsável faltando no exemplo de registro) foram corrigidas pelo autor e não foram relidas.
- **Expressão ao lado das referências**, na 3.8.0: diretor de arte isolado, com capturas do guia e dos guias públicos de IBM, GitHub e Nubank. "Fica de pé, com ressalvas." Os quatro critérios aparecem nas peças; a malha com legenda que se pode contar, a cor como proporção, o CMYK por papel e a tabela de nomes superam a régua; nenhuma leitura de cibersegurança. Ressalva de sistema, resolvida na mesma edição: as aberturas liam como manifesto. 02 passou a mostrar a frase e os cinco princípios; 05, o par de fontes com seus papéis; 06, os quatro elementos com o registro deste guia; 12, os 49 arquivos em três grupos contados pela malha; todas ganharam o fio sob o título. Diretor de arte isolado, sobre a folha das doze aberturas: 02, 06 e 12 apontados e corrigidos; a repetição do molde em si é consistência justificada.
- **Releitura das aberturas**, na 3.8.0: revisor isolado, com o texto das aberturas e o guia inteiro, contando cada número no arquivo. Corrigidos: a Regra 3 contrariava a página dupla e o centro do símbolo; a legenda da barra de decisão negava o botão em Urucum; a tabela 12.1 não trazia 26 dos 75 arquivos e a divisão da figura estava errada (agora 47, 14 e 14, todos na tabela); a proporção de cores só existia na abertura (agora é referência em 04.2 e no texto para assistentes); a Regra 4 não pedia quantas barras estão acesas; termos e exemplos sem aviso (Edição, peça oficial, números ilustrativos). No corpo: a frase das 36 combinações em 04.5, a versão do selo em 10.1 e a ponta de seta a 45° da haste. Achados descartados após conferência: tela vazia no celular (captura no meio da rolagem suave), estados verde e âmbar no painel (definidos em 04.4), tipografia sem escala (está em 05.3), legenda da malha de 06 (traz os três termos). O marcador no certificado fica: sem domínio registrado, não há endereço verdadeiro para mostrar.
- **Releitura da 3.8.0**: segundo leitor isolado, onze tarefas; as respostas duplas que restavam (Urucum em página dupla, forma × texto em Urucum, serviços em 08.3, estampa de uma tinta, nome do serviço junto da assinatura, sigla × identificador, mínimo em uma tinta, Urucum fora do papel) foram corrigidas pelo autor. Descartados após conferência: contagem do contraste (36 está certo; o riscado não aparece no texto extraído) e os modos de parceria (estão na figura de 09.3).
- **Campo de formulário, tema do sistema e PDF de offset**: conferidos só pelo autor (render nos dois temas; valores de tinta lidos do PDF).
- Nada disso é evidência de público.

## Apontado e mantido, para decisão do dono

- **Leitura de época.** Grotesca com mono sobre quase-preto e um laranja é o idioma de tecnologia de 2021–25; o que envelhece bem é a malha com dado e o registro. Fontes e cores são direção ratificada.
- **Risco de leitura "documentação de desenvolvedor"** nas listas de regras em duas colunas, nas tabelas de variáveis e nos painéis. O remédio (uma peça grande ou uma figura por bloco de regras) é redesenho de seção.
- **Brasileira pelo método** aparece no nome, no Urucum, na vírgula decimal e no texto; nada visual carrega esse critério.
- **Carimbo circular** lê cartorial e leva a frase da marca em volta; só vale no papel.
- **Ícones de sistema**: barras truncadas; o do IdP lê como rosto; a regra de oito barras limita a casa a oito sistemas.
- **A frase "Refinar tecnologia em bem comum"** usa regência que não é a do português.
- **Nomes das variáveis** misturam inglês e português (`--color-*`, `--papel-*`).
- **Texto sobre Urucum** em Campo escuro (5,68 : 1) está no `llms.txt` por dedução da tabela de contraste; o guia não traz essa regra nem um botão em Urucum nos componentes.
- **O par "Não escreva / Escreva" da abertura de 08** se repete em 08.2; trocar exigiria um exemplo novo com dado real.
- **Diagramação, mantidos de propósito**: cartões de 03.5 em uma coluna no celular, o título da faixa com reticência ao lado de ÍNDICE no celular, o recorte do exemplo errado em 03.5, o favicon em tamanho real em 03.3.
- **Telas de produto, não aplicado**: no painel, nós de armazenamento e CPU sem barra e a barra apagada pouco visível no escuro; na Forja, "Revogar autorização" com o mesmo peso de "Ver código" e direção da trilha só pela numeração; o ícone de Origem pode ler "recuo" sem o rótulo.

## Maturidade por ponto de contato

| Ponto de contato | Maturidade | Nota |
|---|---|---|
| Guia da marca (tela, celular, impressão) | protótipo testado | publicado; aberturas resolvidas e relidas; final depende da mesclagem |
| `llms.txt` e `llms-full.txt` | protótipo testado | testado por agentes isolados; uso real depende de alguém passar o endereço |
| Símbolo e assinaturas | master final em SVG e em PDF CMYK | PDF para couché e para offset, sem perfil de saída embutido; INSTITUTO em K70 |
| Carimbo e relevo seco | master final em SVG | relevo físico não testado |
| Ícones de interface | master final em SVG | seis ícones; método testado por um leitor isolado |
| Site institucional (mesa e celular) | protótipo testado | números da malha são de exemplo |
| Proposta, relatório, apresentação, certificado | protótipo testado | conteúdo ilustrativo |
| Forja, evidência de execução | protótipo testado | |
| Infraestrutura, painel | protótipo testado | números de exemplo |
| Formação no celular | protótipo testado | foto provisória |
| Parceria, coassinatura | protótipo testado | marcas de parceiros são substitutas neutras |
| Selo de verificação | protótipo testado | |
| Card, crachá, assinatura de e-mail, favicon, avatar | protótipo testado | crachá não produzido como objeto; contatos da assinatura em marcador |
| Vestuário e objetos (doze peças de vestuário, três vistas de caderno, garrafa, caneca, sacola) | conceito | imagens geradas no FLUX com o arquivo do logo como referência; nenhuma peça produzida; regras de 11.4 ratificadas pelo dono |
| IdP (login, e-mail, documentação) | aplicado em produção | urupema/idp#63 mesclado; e2e e axe passaram |

## Pendências

Nada bloqueia a publicação como final por parte do dono.

Resolvidas nesta sessão:

- **Afirmações institucionais** (02.1, 05.3, 08.3): o dono confirmou as quatro (infraestrutura própria, plataformas de cooperação com dados, formação com conexão com trabalho, transferência de conhecimento) e corrigiu os serviços para "serviços tecnológicos de pesquisa e desenvolvimento (P&D)".
- **Responsável pela marca**: Ennio P. Lopes; o canal é github.com/urupema/marca/issues. Está em 12.3, no registro do guia, no `llms-full.txt` e no contrato.
- **Natureza jurídica**: o dono confirmou "ICT privada sem fins lucrativos"; a ressalva saiu. O guia expande a sigla como a lei a define (Instituição Científica, Tecnológica e de Inovação); o dono a escreveu como "Instituto de Ciências e Tecnologia".
- **Fotografia**: o dono mantém a foto gerada até ter fotos reais. A legenda já diz que ela mostra a direção e não entra em peça oficial.
- **Tinta especial do Urucum**: o dono não tem como decidir e a decisão é técnica; o estúdio fixou "peça em que o Urucum decide sai em couché" como regra. Escolher uma tinta especial vira melhoria opcional, que pede gráfica e leque físico.
- **Domínio**: o guia fica em urupema.github.io/marca. `institutourupema.org`, usado nos modelos, não está registrado (consulta RDAP em 19 dez 2026): um certificado que apontasse para ele poderia ser verificado por quem comprasse o domínio. Os endereços dos modelos viraram marcador, e as capturas do certificado e da assinatura de e-mail foram refeitas.
- **Dados de enchimento**: o telefone de enchimento virou marcador. Nomes de pessoa, programa e turma nos modelos ficam como exemplo, como o guia já declara.

Decisões do dono que não bloqueiam:

- **Números públicos reais** (aceleradores, nós, parceiros, execuções). Até lá, malha com número de exemplo não vai para peça pública.
- **Apresentação institucional em inglês.**
- **Domínio institucional das peças**: qual dos domínios do Instituto vai em e-mail, site e verificação de certificado. Até lá, o marcador.

Dependências de realidade e de capacidade:

- O mínimo de 12 mm para relevo, serigrafia e bordado é recomendação de estúdio; pede prova de produção. Nenhuma peça física foi produzida ou fotografada.
- As fontes em TTF são as mesmas da web: cobrem o português, não o conjunto completo das famílias. Para a gráfica falta o carimbo em PDF.
- A auditoria da 3.7.0 pediu e a 3.8.0 não traz: modelo de página de documentação, modelo de chamada pública, formato quadrado para rede social, código de linha para bordado, tom para aviso de manutenção, formato de hora e fuso. Cada um é peça ou regra nova, a fazer quando a primeira peça real pedir.
- O juiz de texto listou outras contradições possíveis que não foram conferidas uma a uma (avatar em 03.2 e 03.3, nomes das versões do logo, critério de nome em 09.1 e 09.2).
- Não há espécime de movimento nem arquivos-fonte de designer; o guia entrega SVG, PDF, PNG, CSS e modelos em HTML.
- Os produtos reais (IdP, Forja, Chat) e o site trocam ícones, tokens e fontes por conta de quem os mantém; este repositório não edita esses sistemas.
- O artefato é `docs/index.html` com `docs/livro.css`; a próxima edição parte desses dois arquivos e mantém `llms.txt` e `llms-full.txt` iguais ao guia (`ferramentas/checar_llms.py`). As referências e os resultados do FLUX estão na biblioteca do FLUX Studio do dono.
