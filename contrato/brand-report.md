# Instituto Urupema — relatório da marca

Estado em 16 dez 2026, contrato 3.3.0. Reescrito inteiro a cada sessão.

## Estágio atual

PACKAGE entregue na direção **Malha de estado**, ratificada pelo dono em 16 dez 2026 junto com os nomes de função das cores neutras. A mudança de famílias tipográficas e de paleta base é de primeiro número e, pela governança do contrato, pede aprovação da direção do Instituto antes de ir para a `main`.

| Estágio | Estado | Observação |
|---|---|---|
| GROUND | satisfeito | briefing mestre, contrato e guia |
| FRAME | satisfeito | quatro critérios pareados confirmados pelo dono |
| DIVERGE | satisfeito | três linhagens em prancha ao lado do piso |
| COMMIT DIRECTION | satisfeito | dono ratificou; vocabulário de registro (voz mono, rodapé assinado, tabela de estado) absorvido |
| BUILD SYSTEM | satisfeito | tipografia, neutros, malha de estado, carimbo e ícones refeitos; símbolo, regra da decisão, registro, arquitetura e voz preservados |
| TEST IN USE | satisfeito | todas as peças declaradas renderizadas e julgadas às cegas |
| PACKAGE | provisório | guia e contrato refeitos e checados; falta dado real nas peças públicas e a barra de mercado |

## Critérios de direção em vigor

1. Computacional, mas não cyber.
2. Do futuro, mas não da moda.
3. De confiança, mas não cartorial nem editorial: prova como estado de sistema.
4. Brasileira pelo método, mas não artesanal: a malha é estrutura de dados.

Evitar a leitura de editora ou fundação cultural, de SaaS ou fintech genérico, de empresa de cibersegurança.

## O que mudou

- Títulos em Space Grotesk; a serifa (Newsreader) e o itálico saíram. JetBrains Mono entra como voz de registro: rótulo, identificador, dado, data, legenda de malha.
- Neutros frios e nomeados pela função: Campo claro, Superfície, Campo escuro. Urucum mantém o nome e ficou mais vivo (#F2551C). Dois campos: o escuro abre, o claro lê.
- Malha de estado no lugar do símbolo ampliado e das pílulas de fundo: cada barra é uma unidade real, com legenda contável; sem dado, sem malha. O símbolo passa a aparecer sempre inteiro.
- Carimbo redesenhado com a letra nova e restrito ao papel (decisão do dono): saiu da proposta e do certificado; em peça digital a autoria é o registro e o selo de verificação. `simbolo-campo*.svg` e as fontes Newsreader foram retirados.
- Para assistentes de IA: `docs/llms.txt` (resumo e índice) e `docs/llms-full.txt` (guia completo em texto, com variáveis CSS, construção da malha, exemplos de texto e lista de conferência). `ferramentas/checar_llms.py` falha quando divergem do contrato, de `tokens.json` ou do guia. Testado com um assistente isolado gerando um card só a partir do `llms-full.txt`: saiu na marca, sem número inventado; as lacunas que ele apontou foram fechadas.
- 3.3.0, a partir da aplicação no IdP: o rótulo de campo de formulário é texto (Space Grotesk, caixa normal), a mono fica no metadado da tela; tema por tipo de tela (operação em Campo escuro, documentação com os dois temas, fluxo curto de decisão num campo só); assinatura do sistema onde ela cabe e ícone onde só cabe ícone, com o arquivo de ícone por uso; substitutas Arial e Courier New também em e-mail. Regra de tema é proposta do estúdio derivada de "o escuro abre, o claro lê", à espera de ratificação do dono.
- As malhas são SVG estático nas páginas (o guia não leva script); `docs/modelos/malha-estado.svg` é o exemplo editável.

## Quem julgou

Dois contextos isolados, às cegas, par a par contra a identidade anterior nas mesmas 17 peças, em ordens invertidas. Os dois deram vitória clara ao sistema novo: lido como laboratório de IA e computação, empresa de infraestrutura para desenvolvedores, instituto técnico de pesquisa; o anterior, como fundação cultural, editora, consultoria. Não é evidência de público. As correções feitas depois desse julgamento foram inspecionadas só pelo autor.

Defeitos apontados e corrigidos: cronograma da capa da proposta em desacordo com a tabela; malha sem estado variável na tela da Forja (removida); conta de horas do certificado; legenda do crachá; malha cortada no site no celular; semana do alerta divergente entre capa e miolo do relatório; rótulo do gráfico sobre a linha.

Apontado e mantido, para decisão do dono:

- Risco moderado de leitura "ferramenta de desenvolvedor" nas telas de produto: grotesca com mono sobre escuro é o uniforme atual do setor. O que segura a diferença é a malha com dado real e o registro.
- Formação no celular e Forja: um avaliador preferiu a versão anterior nessas duas, por margem pequena (mais calor para o público de formação; Forja mais limpa).
- Assinatura de e-mail em Arial: limite do meio.

## Maturidade por ponto de contato

| Ponto de contato | Maturidade | Nota |
|---|---|---|
| Site institucional (mesa e celular) | protótipo testado | números da malha são de exemplo |
| Proposta, edital e convênio | protótipo testado | |
| Relatório técnico | protótipo testado | |
| Forja, evidência de execução | protótipo testado | sem malha: a tela não tem estado contável além da linhagem |
| Infraestrutura, painel | protótipo testado | números de exemplo |
| Formação e certificado | protótipo testado | foto provisória |
| Parceria, coassinatura | protótipo testado | marcas de parceiros são substitutas neutras |
| Selo de verificação | protótipo testado | |
| Carimbo e relevo seco | master final em SVG | relevo físico não testado |
| Apresentação | protótipo testado | |
| Favicon, avatar, assinatura de e-mail, card, crachá, fundo escuro | protótipo testado | crachá em cena é composição sobre foto, não objeto produzido |
| Símbolo e assinaturas | master final em SVG | geometria inalterada; só cor |
| IdP (login, e-mail, documentação) | aplicado em produção (branch) | tema Keycloak, e-mail e site em urupema/idp; suíte e2e e axe WCAG 2.1 AA passaram |

## Pendências

- Dono: quais números reais o Instituto pode mostrar em público (aceleradores, nós, parceiros, execuções, horas). Até lá, nenhuma malha com número de exemplo vai para peça pública; a peça sai tipográfica.
- Direção do Instituto: aprovar a mudança de fontes e paleta base (3.0.0 em diante) (fontes e paleta base) antes da publicação na `main`.
- Barra de referência do mercado brasileiro ainda não inspecionada; a comparação foi contra a identidade anterior, o piso e os critérios.
- Fotografia em `docs/fotografia/` segue provisória.
- Dono: ratificar a regra de tema em produto (3.3.0).
- Contrato e guia divergem nos tamanhos de Monumental, Exibição, Título e Rótulo; o guia é o que os leitores usam. Alinhar o contrato ao guia na próxima revisão.
- Quem mantém o site e os produtos reais: trocar tokens (`docs/cores/tokens.css`) e fontes (`docs/fontes/`) e remover a serifa; este repositório não edita esses sistemas.
