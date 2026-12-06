# Dossiê científico — Notebook 21

Execução: 20261205T205739042943Z

## Pergunta central
Quais são as potencialidades e limitações das técnicas de Processamento de Linguagem Natural na caracterização, comparação temporal e classificação multidimensional dos comentários publicados no YouTube sobre o fim da escala de trabalho 6×1 no Brasil, considerando três períodos de maior interesse de busca pelo tema e utilizando a anotação humana como referência para a avaliação dos métodos de classificação?

## Objetivo geral
Investigar as potencialidades e limitações das técnicas de Processamento de Linguagem Natural na caracterização, comparação temporal e classificação multidimensional dos comentários publicados no YouTube sobre o fim da escala de trabalho 6×1 no Brasil, considerando três janelas temporais delimitadas a partir de períodos de maior interesse de busca identificados pelo Google Trends e utilizando a anotação humana como referência para a avaliação dos métodos de classificação.

## Resposta integrada
As técnicas de PLN permitiram caracterizar e comparar os recortes selecionados e reproduzir parcialmente as classificações humanas. A capacidade analítica depende da composição do corpus, da representação, da tarefa, das referências e da agregação. O contraste entre novembro de 2024 e outubro de 2026 preservou quatro regularidades de posicionamento em 30 especificações, mas a trajetória intermediária depende das escolhas analíticas. Os ganhos individuais do ensemble e da classificação seletiva não garantem recuperação agregada ou validade fora das avaliações examinadas. Os resultados são exploratórios, sem generalização populacional, inferência individual longitudinal ou causal.

## Questões específicas

### PQ1 — Quais padrões lexicais caracterizam os comentários nas três janelas temporais e quais diferenças podem ser identificadas entre elas?
Outubro apresentou maior diversidade lexical padronizada e atributos políticos, comunicacionais e setoriais distintivos. Novembro apresentou referências trabalhistas mais diretamente associadas à jornada; maio apresentou menor conjunto de atributos robustos e alta sensibilidade às repetições e à ponderação. Novembro e maio foram lexicalmente mais próximos na maioria das especificações.
Sínteses: S01; S02; S09

### PQ2 — Quais tópicos latentes podem ser identificados por técnicas não supervisionadas de PLN e como se distribuem nas três janelas temporais?
LDA k10 recuperou dez estruturas discursivas interpretáveis, com maior coerência e menor concentração que NMF nas configurações avaliadas, mas baixa estabilidade entre sementes. Os pesos sugerem redução relativa de tópicos de jornada e crescimento de avaliações de atores políticos entre os extremos; concordância discursiva em maio foi sensível à composição.
Sínteses: S01; S03; S09

### PQ3 — Qual é o grau de concordância entre os anotadores humanos nas diferentes dimensões analíticas e quais dificuldades interpretativas são observadas?
Nos 72 comentários compartilhados, a correspondência exata variou de 45,83% (enquadramentos) a 84,72% (avaliação); posicionamento alcançou 83,33% e kappa 0,7159. Medidas parciais evidenciaram sobreposição de rótulos. Referências individuais e reconciliadas, ambiguidades e diferentes unidades de análise precisam ser distinguidas.
Sínteses: S04

### PQ4 — Em que medida diferentes técnicas de PLN conseguem reproduzir as classificações humanas, considerando as dimensões analíticas e as janelas temporais investigadas?
Regressão logística liderou as cinco configurações originais e caracteres venceram 13/15 comparações. ME01 elevou F1-macro médio de 0,6102 para 0,6438 em G2-A, mas perdeu para M04 no experimento B. Neutralidade, alvos minoritários e relações permaneceram difíceis. Melhor desempenho individual não garante recuperação agregada; classificação seletiva troca cobertura por desempenho entre aceitos.
Sínteses: S05; S06; S07; S10

### PQ5 — Em que medida os classificadores avaliados podem contribuir para a caracterização automatizada do corpus integral e para a identificação de diferenças entre as três janelas temporais?
Nos 20.305 comentários, a redução das classificações favoráveis e contrárias e o aumento das não identificáveis entre os extremos foram preservados nas 30 especificações. A participação favorável entre posições identificadas caiu de 10,20 a 17,32 pontos percentuais em magnitude. Predominância e trajetória intermediária dependem das escolhas analíticas; alvos e enquadramentos são exploratórios e sensíveis aos limiares.
Sínteses: S01; S06; S07; S08; S09; S10

## Sínteses científicas

sintese_id: S01; eixo: Composição e sensibilidade do corpus; questoes: PQ1; PQ2; PQ5; descobertas: D01 D02 D05 D12 D35 D40; conclusao: A concentração e as repetições, especialmente em maio, coexistem com maior sensibilidade lexical, temática e supervisionada.; natureza: Observacional e metodológica; restricoes: Não atribuir causalidade; amostra intencional.

sintese_id: S02; eixo: Transformação lexical; questoes: PQ1; descobertas: D03 D04 D06; conclusao: Outubro apresenta maior diversidade lexical padronizada e vocabulário distintivo; novembro e maio são mais próximos na maioria das especificações.; natureza: Descritiva; restricoes: Diversidade lexical não equivale a diversidade de opiniões.

sintese_id: S03; eixo: Estruturas temáticas e limites; questoes: PQ2; descobertas: D07 D08 D09 D10 D11; conclusao: LDA caracteriza tópicos trabalhistas, econômicos e políticos, com mudanças de pesos; NMF e análise lexical complementam o diagnóstico de concordância em maio.; natureza: Exploratória e experimental; restricoes: Instabilidade LDA e concentração NMF; concordância não equivale a apoio à proposta.

sintese_id: S04; eixo: Referência humana multidimensional; questoes: PQ3; descobertas: D13 D14 D15 D16 D17 D18 D32; conclusao: Concordância, elegibilidade e suportes variam entre dimensões; ambiguidades e granularidade condicionam a referência.; natureza: Observacional e metodológica; restricoes: 72 compartilhados; referências majoritariamente individuais; revisão qualitativa formal pendente.

sintese_id: S05; eixo: Representações e desempenho preditivo; questoes: PQ4; descobertas: D19 D20 D21 D23 D26 D27 D28 D29; conclusao: Regressão logística e caracteres são competitivos; ensemble melhora G2-A, mas não todas as avaliações.; natureza: Experimental; restricoes: Seleção complementar pós-hoc; ausência de confirmação independente e teste prospectivo.

sintese_id: S06; eixo: Limites das tarefas complexas; questoes: PQ4; PQ5; descobertas: D22 D25 D32; conclusao: Neutralidade, múltiplos alvos e relações apresentam dificuldades persistentes; T3 exige alvo conhecido e T5 permanece experimental.; natureza: Experimental; restricoes: Não aplicar cascata T2-T3 nem T5 ao corpus integral.

sintese_id: S07; eixo: Desempenho individual versus agregado; questoes: PQ4; PQ5; descobertas: D24 D29 D36 D37; conclusao: Melhor F1 não garante melhor recuperação das frequências; concordância e cardinalidade não garantem correção individual.; natureza: Metodológica; restricoes: Erros OOF globais não garantem precisão por janela ou no corpus.

sintese_id: S08; eixo: Mudança dos posicionamentos classificados; questoes: PQ5; descobertas: D33 D34 D35 D40; conclusao: Entre extremos temporais, redução de favoráveis, contrários e da fração favorável condicionada, com aumento de não identificáveis.; natureza: Exploratória; restricoes: Sem inferência populacional, individual longitudinal ou causal.

sintese_id: S09; eixo: Mudanças nos objetos do debate; questoes: PQ1; PQ2; PQ5; descobertas: D04 D10 D11 D38; conclusao: Indícios convergentes de mudança relativa das questões diretamente trabalhistas para referências políticas, comunicacionais e avaliações do debate.; natureza: Exploratória; restricoes: Convergência entre técnicas sobre dados compartilhados; ponderação e solução temática condicionam resultados.

sintese_id: S10; eixo: Classificação seletiva; questoes: PQ4; PQ5; descobertas: D30 D31 D34 D39; conclusao: A seleção por escore melhora desempenho entre aceitos na avaliação OOF, mas reduz cobertura e altera composição das categorias.; natureza: Experimental e exploratória; restricoes: Escores não calibrados; desempenho no corpus integral desconhecido.

## Objetivos específicos

objetivo: OE1; avaliacao: Cumprido; evidencias: NB15, NB16 e Google Trends; restricao: Corpus intencional; documentação histórica parcial.; formulacao: Construir, validar e caracterizar o corpus.

objetivo: OE2; avaliacao: Cumprido; evidencias: NB16; restricao: Comparações descritivas.; formulacao: Comparar padrões lexicais entre janelas.

objetivo: OE3; avaliacao: Cumprido; evidencias: NB17; restricao: Solução exploratória, dependente da estabilidade.; formulacao: Explorar tópicos latentes e sua distribuição temporal.

objetivo: OE4; avaliacao: Cumprido; evidencias: NB18; restricao: Concordância em 72 comentários compartilhados.; formulacao: Desenvolver e avaliar o protocolo de anotação e a concordância humana.

objetivo: OE5; avaliacao: Cumprido; evidencias: NB19 e NB19B; restricao: Desempenho heterogêneo por tarefa e categoria.; formulacao: Comparar técnicas computacionais para identificar posicionamentos, enquadramentos, alvos e sentimentos associados.

objetivo: OE6; avaliacao: Cumprido no escopo investigado; evidencias: NB19 e NB19B; restricao: Diagnóstico temporal OOF; sem teste prospectivo.; formulacao: Investigar erros, limitações e desempenho temporal quando viável.

objetivo: OE7; avaliacao: Cumprido com restrições fundamentadas; evidencias: NB20; restricao: T3 com alvo conhecido; T5 exclusivamente experimental.; formulacao: Explorar condicionalmente a aplicação de classificadores ao corpus integral.

## Contribuições

id: CT1; natureza: Substantiva; contribuicao: Caracterização lexical, temática e multidimensional dos recortes selecionados.; sinteses: S02 S03 S08 S09

id: CT2; natureza: Metodológica; contribuicao: Integração de estratégias de ponderação, controle de repetições e sobreposição textual.; sinteses: S01 S08

id: CT3; natureza: Metodológica; contribuicao: Distinção entre coerência, estabilidade, concordância humana, desempenho individual e recuperação agregada.; sinteses: S03 S04 S07

id: CT4; natureza: Experimental; contribuicao: Comparação lexical-semântica e documentação dos compromissos da classificação seletiva.; sinteses: S05 S10

id: CT5; natureza: Metodológica; contribuicao: Delimitação explícita das tarefas com aplicação exploratória e das tarefas exclusivamente experimentais.; sinteses: S06 S07

## Limitações

id: L01; dimensao: Corpus; limitacao: Seleção intencional, 18 vídeos e três janelas descontínuas; audiências e composição distintas.; implicacao: Não generalizar para população nem inferir causalidade.

id: L02; dimensao: Google Trends; limitacao: Data de extração, categoria, granularidade e CSV originais não recuperados.; implicacao: Documentação histórica parcial; não reproduzir índices mediante consulta nova.

id: L03; dimensao: Temática; limitacao: Instabilidade LDA entre sementes, orçamento de iterações e concentração NMF.; implicacao: Resultados condicionados à solução selecionada.

id: L04; dimensao: Anotação; limitacao: 72 comentários compartilhados, suportes reduzidos, referências majoritariamente individuais e ambiguidades.; implicacao: Não tratar concordância como limite matemático nem referência como verdade absoluta.

id: L05; dimensao: Modelagem; limitacao: Seleção semântica pós-hoc; sem confirmação independente ou teste prospectivo.; implicacao: Ganhos condicionados às partições examinadas.

id: L06; dimensao: Aplicação; limitacao: Erros por classe e janela; frequências agregadas podem ocultar erros individuais.; implicacao: Não corrigir automaticamente frequências nem estimar precisão no corpus integral.

id: L07; dimensao: Multirrótulo; limitacao: Cardinalidade, limiares, conjuntos vazios e coexistência de rótulos não identificáveis com outros.; implicacao: Preservar saídas originais; não aplicar T3 em cascata nem T5.

id: L08; dimensao: Seletiva; limitacao: Escores não calibrados e retenção diferencial.; implicacao: Acurácia OOF entre aceitos não se transfere ao corpus.

id: L09; dimensao: Sensibilidade; limitacao: Cenários e técnicas compartilham corpus e referências; G2 não garante equivalência semântica.; implicacao: Amplitudes não são intervalos de confiança nem replicações independentes.

id: L10; dimensao: Documentação; limitacao: Ratificação formal da análise qualitativa e execução integral com kernel limpo não confirmadas.; implicacao: Distinguir recuperação aprovada de revisão formal e Run All.

## Trabalhos futuros
- Ampliar a diversidade de vídeos e períodos com desenho amostral explícito.
- Aumentar dupla anotação e suportes minoritários; investigar granularidade de aspectos e contexto.
- Avaliar transferência temporal prospectiva e validação independente de representações semânticas.
- Investigar calibração e estimação de prevalências com referências independentes.

## Ressalvas de encerramento
Ratificação formal da análise qualitativa pelo pesquisador e execução com kernel limpo não confirmadas. A recuperação documental do Google Trends é parcial. Nenhum novo experimento foi executado.