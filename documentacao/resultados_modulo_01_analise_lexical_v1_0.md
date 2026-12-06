# Módulo I — Análise lexical comparativa

**Registro científico consolidado — versão 1.0 | 30/11/2026**  
Projeto UTFPR — PLN aplicado a comentários do YouTube sobre o fim da escala 6×1.  
Notebook 16 — concluído científica e operacionalmente.

## Identificação e fontes internas

Fonte primária: `16_analise_lexical_comparativa(7).ipynb`, 43 células, incluindo G.1 e saídas de H.2; a versão de trabalho chama-se `16_analise_lexical_comparativa.ipynb`. Complemento: `resultados_modulo_01_E1_v1_0.md`. Este registro consolida as evidências internas do projeto; não é uma revisão bibliográfica. As referências teóricas externas deverão ser verificadas na redação do relatório.

## Síntese executiva

O corpus integral reúne 20.305 comentários de 18 vídeos. Os experimentos demonstram que recorrência, distintividade e proximidade lexical são dimensões complementares, fortemente condicionadas pela concentração por vídeo e pela repetição de textos, sobretudo em maio de 2026. Os resultados não permitem inferir prevalência populacional, coordenação de usuários ou causalidade temporal. A exploração temática e a classificação supervisionada são etapas posteriores, não resultados deste módulo.

## Metodologia operacional e localização das evidências

| Experimento | Operacionalização | Localização no notebook (índices de células, base zero) |
|---|---|---|
| E1 | Frequências por 10.000 unidades, prevalência documental, unigramas filtrados, n-gramas informativos, rarefação e estabilidade | 15, 17, 19; síntese 20 |
| E2 | Log-odds regularizado descritivo (λ principal 0,05; sensibilidades 0,01 e 0,10); TF-IDF binário médio, IDF fixo em S2; contraste de uma janela contra média igualitária das outras duas; suporte focal principal de cinco documentos distintos; sensibilidade 2 e 10; rankings top 20 | 22, 24, 26, 28, 30 |
| E3 | Jaccard, cosseno e distância Jensen-Shannon (base 2); universos integral e suporte 2, 5, 10; renormalização para Jensen-Shannon e registro de cobertura; decomposição da divergência JS e de 1 − cosseno | 32, 34, 36 |

S2 deduplica pela combinação janela/chave_textual; S3 calcula médias de taxas intravídeo, não transforma contagens em observações independentes. N-gramas respeitam segmentos e são informativos quando incluem ao menos um termo não classificado como stopword. Negações e notações de jornadas são preservadas conforme regras do notebook. E2 não é teste de significância: log-odds não é o escore de Monroe ponderado por variância. E3 compara distribuições lexicais, não significado semântico.

## Síntese integrada (G.1)

### 1. Delimitação da análise

O Módulo 1 investigou comparativamente as características
lexicais de 20.305 comentários publicados em 18 vídeos
do YouTube relacionados ao debate sobre o fim da escala
de trabalho 6×1 no Brasil.

O corpus contempla três janelas temporais:

- Novembro de 2024: 11.439 comentários;
- Maio de 2026: 6.692 comentários;
- Outubro de 2026: 2.174 comentários.

Cada janela é constituída por seis vídeos.

A análise foi desenvolvida mediante três experimentos
complementares:

- E1: frequências e diversidade lexical;
- E2: distinção lexical;
- E3: similaridade lexical.

Foram considerados três cenários analíticos:

- S1: corpus integral;
- S2: textos distintos por janela;
- S3: média igualitária das taxas por vídeo.

S1 constitui a referência descritiva do corpus coletado.
S2 e S3 constituem análises independentes de sensibilidade
à repetição textual e à concentração documental.

Esses cenários não representam correções de
representatividade populacional.

### 2. Caracterização estrutural do corpus

Os resultados demonstraram diferenças importantes
na dimensão dos corpora, na extensão dos comentários,
na concentração documental e na repetição textual.

A janela de maio de 2026 apresentou a maior
concentração documental, com 91,83% dos comentários
provenientes de um único vídeo.

Nessa janela, a deduplicação reduziu o número de
documentos em 20,05%, enquanto a redução do volume
de tokens completos foi de aproximadamente 4,14%.

A diferença evidencia a predominância de textos
relativamente curtos entre os comentários repetidos.

Outubro de 2026 apresentou menor concentração
documental e maior diversidade vocabular esperada
nas comparações por rarefação.

A diversidade vocabular não deve ser interpretada
automaticamente como diversidade temática, discursiva
ou de posicionamentos.

### 3. Caracterização lexical das janelas

#### 3.1. Novembro de 2024

Os resultados de frequência e distinção lexical
evidenciaram a centralidade de termos relacionados
à jornada de trabalho e às condições laborais.

Destacaram-se atributos como:

- escala;
- 6x1;
- 5x2;
- trabalho;
- trabalhar;
- salário.

As notações 4x3 e 3x4 apresentaram associação
lexical positiva com essa janela nos três cenários.

Expressões como "sou a favor", "tem que acabar"
e "escala 6x1" também contribuíram para sua
caracterização lexical.

Esses resultados são compatíveis com um momento
de discussão inicial da proposta e de mobilização
em torno das jornadas de trabalho.

A interpretação contextual demonstrou, entretanto,
que expressões de concordância ou apoio não
identificam necessariamente o objeto do posicionamento.

#### 3.2. Maio de 2026

A janela apresentou elevada frequência de
manifestações curtas de concordância e referências
a interlocutores políticos.

O termo "concordo" apresentou frequências
normalizadas por 10.000 tokens de:

- S1: 265,75;
- S2: 120,99;
- S3: 53,49.

Sua associação lexical com maio permaneceu positiva
nos três cenários, embora tenha apresentado redução
expressiva de magnitude.

A ponderação igualitária dos vídeos ampliou
a relevância relativa de termos e expressões
relacionados a questões econômicas e trabalhistas,
como:

- trabalhador;
- empresário;
- poder de compra;
- banco de horas;
- o trabalhador.

Em determinados atributos, a alteração do critério
de agregação modificou inclusive a direção da
associação lexical com a janela.

Esses resultados evidenciam que a caracterização
de maio depende substancialmente da composição
documental do corpus.

#### 3.3. Outubro de 2026

A janela apresentou maior diversidade vocabular
esperada e menor concentração documental.

Os resultados de distinção lexical destacaram
referências políticas, interlocutores e expressões
relacionadas a questões econômicas e trabalhistas.

A notação 7x0 apresentou associação positiva
com outubro nos três cenários.

Os atributos convergentes entre os rankings
principais dos dois métodos de distinção e dos
três cenários concentraram-se nessa janela.

Entre eles, encontram-se:

- arthur;
- o arthur;
- mei não;
- mei não emprega;
- faz o l;
- pagar essa conta;
- que o arthur.

A contextualização demonstrou que parte dessas
expressões está relacionada a argumentos e
interlocutores de vídeos específicos.

A presença de atributos convergentes não implica
a existência de fenômenos discursivos independentes,
pois diferentes n-gramas podem representar
fragmentos de uma mesma expressão.

### 4. Repetição textual e concentração documental

A integração dos três experimentos demonstra
que a repetição textual e a concentração por
vídeo influenciam diferentes dimensões da análise.

No E1, essas características modificaram as
frequências relativas e os rankings lexicais.

No E2, modificaram a intensidade e, em determinados
casos, a direção das associações lexicais.

No E3, modificaram a proximidade entre as
distribuições lexicais das janelas.

A influência das fórmulas de concordância em
maio constitui o exemplo mais evidente.

Na comparação entre novembro de 2024 e maio
de 2026, considerando os unigramas do universo
integral, o termo "concordo" respondeu por:

- 63,55% da dissimilaridade de cosseno em S1;
- 29,76% em S2;
- 6,58% em S3.

Considerando os bigramas informativos, a expressão
"eu concordo" respondeu por:

- 62,43% em S1;
- 39,65% em S2;
- 5,35% em S3.

As contribuições pertencem a representações
lexicais distintas e não devem ser somadas.

Essas evidências demonstram que a repetição de
determinadas expressões pode influenciar
substancialmente medidas agregadas de proximidade.

Não permitem, entretanto, determinar a origem
das repetições ou inferir comportamento coordenado.

### 5. Distintividade e abrangência documental

A comparação entre log-odds regularizado e
TF-IDF binário comparativo evidenciou que
distintividade relativa e abrangência documental
constituem propriedades analíticas diferentes.

O log-odds atribuiu escores elevados a atributos
exclusivos de determinadas janelas, incluindo
aqueles com baixo suporte documental.

O TF-IDF comparativo identificou atributos com
maior abrangência documental e apresentou
menor sensibilidade aos limiares de suporte,
especialmente para unigramas e bigramas.

Apesar das correlações positivas entre os escores,
a convergência entre os rankings de maior
distinção foi limitada.

Adota-se o TF-IDF comparativo como instrumento
principal para a apresentação da caracterização
lexical das janelas.

O log-odds permanece como instrumento complementar
para investigar associações relativas e
particularidades localizadas.

Essa decisão decorre dos resultados observados
neste corpus e não constitui demonstração de
superioridade universal de um método.

### 6. Similaridade lexical entre janelas

Novembro de 2024 e maio de 2026 apresentaram
maior sobreposição vocabular nas três
representações lexicais integrais.

Esse par também foi identificado como o mais
próximo na maior parte das configurações
experimentais de similaridade.

Das 108 ordenações realizadas:

- 89 identificaram novembro–maio como primeiro par;
- 19 identificaram novembro–outubro;
- nenhuma identificou maio–outubro.

Essas configurações não constituem observações
estatisticamente independentes.

A interpretação considera também as margens entre
os pares mais próximos, evitando atribuir
relevância substantiva a diferenças muito pequenas.

A deduplicação aumentou a proximidade lexical
de maio com as demais janelas segundo as
medidas de cosseno e Jensen-Shannon no
universo integral.

A ponderação igualitária dos vídeos apresentou
efeitos diferentes conforme a representação
e a medida utilizada.

A similaridade lexical não implica proximidade
temática, semântica, ideológica ou de
posicionamento sobre a proposta legislativa.

### 7. Complementaridade das medidas de similaridade

A similaridade de Jaccard permaneceu invariável
entre os três cenários, em razão da preservação
do suporte lexical observado.

A similaridade de cosseno apresentou maior
sensibilidade aos atributos de frequência
predominante.

A divergência de Jensen-Shannon apresentou
contribuições mais distribuídas pelo vocabulário.

Na comparação novembro–maio, em S1, os 20
principais unigramas responderam por:

- 86,62% da dissimilaridade de cosseno;
- 15,91% da divergência de Jensen-Shannon.

Para os bigramas, as participações foram:

- 76,83% da dissimilaridade de cosseno;
- 2,58% da divergência de Jensen-Shannon.

Essa diferença ajuda a explicar por que as
medidas podem indicar movimentos distintos
de proximidade quando a composição documental
é modificada.

As medidas são, portanto, complementares.

### 8. Esparsidade e seleção de atributos

Os três experimentos apresentaram evidências
convergentes sobre a esparsidade dos n-gramas.

No E1, observou-se elevada proporção de
trigramas presentes em apenas um documento.

No E2, os rankings de trigramas apresentaram
maior sensibilidade ao suporte documental.

No E3, a exclusão dos atributos menos recorrentes
modificou substancialmente as medidas de
similaridade para essa representação.

O suporte mínimo de cinco documentos preservou,
em S1:

- Entre 86% e 91% das ocorrências de unigramas;
- Entre 38% e 46% das ocorrências de bigramas;
- Entre 8% e 13% das ocorrências de trigramas.

As duas últimas faixas utilizam como denominador
o total de ocorrências da respectiva ordem de
n-grama, incluindo aquelas não informativas.

A maior similaridade de um subconjunto vocabular
não deve ser confundida com maior similaridade
do corpus integral.

Esses resultados fundamentam a priorização
experimental de unigramas e bigramas nos modelos
iniciais, mantendo os trigramas como alternativa
a ser avaliada empiricamente.

### 9. Limites da interpretação lexical

A análise contextual evidenciou que os mesmos
atributos podem desempenhar funções discursivas
diferentes.

Expressões de concordância podem dirigir-se
à proposta legislativa, ao interlocutor,
a argumentos específicos ou a outros objetos.

Referências políticas podem integrar manifestações
positivas, negativas ou irônicas.

Expressões econômicas podem ocorrer em argumentos
diretamente relacionados à jornada de trabalho
ou em críticas políticas mais abrangentes.

Essas evidências oferecem sustentação qualitativa
à necessidade de distinguir:

- Posicionamento;
- Alvo;
- Enquadramento;
- Avaliação;
- Evidência textual.

A caracterização lexical não substitui a
anotação humana nem a avaliação de modelos
capazes de incorporar informações contextuais.

### 10. Implicações para os próximos módulos

Os resultados do Módulo 1 fundamentam as
seguintes diretrizes experimentais:

1. Preservar negações e atributos relevantes
   para a interpretação de posicionamentos.

2. Avaliar unigramas e bigramas como
   representações iniciais.

3. Examinar a contribuição incremental
   dos trigramas.

4. Investigar diferentes critérios de
   suporte documental e regularização.

5. Avaliar o TF-IDF como representação
   textual nos modelos supervisionados.

6. Considerar referências políticas e
   interlocutores como possíveis fontes
   de atalhos preditivos.

7. Controlar a presença de textos repetidos
   nas partições de treinamento e avaliação.

8. Examinar a generalização entre vídeos
   e janelas temporais.

9. Complementar a análise lexical com
   exploração temática e análise contextual.

10. Preservar e documentar a separação entre
    os dados utilizados para ajuste dos
    modelos e aqueles destinados à avaliação.

Essas diretrizes constituem hipóteses e decisões
de planejamento experimental.

Não representam resultados de desempenho
de modelos ainda não desenvolvidos.

### 11. Limitações metodológicas

O corpus não constitui amostra probabilística
dos usuários do YouTube ou da população brasileira.

Os comentários estão condicionados à seleção
dos vídeos, à disponibilidade das manifestações,
às audiências e aos respectivos contextos.

A dimensão temporal está associada a mudanças
na composição dos vídeos e dos participantes,
não permitindo isolar efeitos causais do tempo.

A tokenização, a lista de stopwords e a
segmentação dos textos constituem escolhas
operacionais que influenciam os resultados.

As medidas de distintividade e similaridade
possuem finalidade descritiva.

Os exemplos contextuais são ilustrativos e não
permitem estimar prevalências discursivas.

### 12. Resposta integrada à PQ1

Os comentários sobre o fim da escala 6×1
apresentam simultaneamente um núcleo lexical
compartilhado e particularidades associadas
às três janelas temporais investigadas.

Novembro caracteriza-se pela centralidade
das jornadas e condições de trabalho.

Maio apresenta elevada incidência de fórmulas
de concordância e referências a interlocutores,
com forte sensibilidade à repetição textual
e à concentração documental.

Outubro apresenta maior diversidade vocabular
esperada e referências relacionadas a questões
políticas, econômicas e de implementação.

A análise integrada demonstra que a
caracterização lexical das janelas não depende
exclusivamente dos atributos observados,
mas também da composição do corpus, da
representação textual, da seleção vocabular
e das medidas analíticas adotadas.

A comparação entre cenários permite distinguir
associações relativamente estáveis daquelas
mais sensíveis à estrutura documental.

Os resultados justificam a utilização de
abordagens complementares de PLN e fundamentam
a continuidade da investigação temática,
contextual e supervisionada.

---


## Evidências para recuperação e apresentação

| Evidência | Arquivo relativo ao diretório da execução |
|---|---|
| Frequências de unigramas | `tabelas/E1/df_frequencias_d1.csv.gz` |
| Frequências de n-gramas | `tabelas/E1/df_frequencias_d2.csv.gz` |
| Rarefação | `tabelas/E1/df_rarefacao_d3.csv` |
| Log-odds principal | `tabelas/E2/df_ranking_principal_e2.csv` |
| TF-IDF principal | `tabelas/E2/df_ranking_principal_tfidf_e2.csv` |
| Robustez integrada | `tabelas/E2/df_resumo_robustez_e4.csv` |
| Exemplos contextuais (33; 11 atributos) | `tabelas/E2/df_contexto_e5.csv` |
| Similaridades e coberturas | `tabelas/E3/df_similaridades_f1.csv`, `tabelas/E3/df_cobertura_f1.csv` |
| Decomposições e concentração | `tabelas/E3/df_contribuicoes_f2.csv`, `tabelas/E3/df_concentracao_contribuicoes_f2.csv` |

### Figuras prioritárias (seleção editorial provisória)

Cada nome abaixo possui versões PNG e SVG. As demais figuras permanecem disponíveis; inspecionar legibilidade antes da publicação.

1. `figuras/E1/05_sensibilidade_concordo` — repetição e concentração.
2. `figuras/E1/01_rarefacao_janelas` — diversidade padronizada.
3. `figuras/E2/03_sensibilidade_cenarios` — estabilidade dos rankings.
4. `figuras/E2/04_associacoes_maio` — alterações de magnitude e direção.
5. `figuras/E3/03_contribuicoes_concordancia` — decomposição das diferenças.
6. `figuras/E3/04_concentracao_diferencas` — complementaridade das medidas.

## Encerramento operacional (H.1/H.2)

| Controle | Aprovados |
|---|---:|
| E1 | 50/50 |
| E2 | 77/77 |
| E3 | 56/56 |
| H.1 | 14/14 |
| H.2 testes | 9/9 |
| H.2 verificações | 18/18 |
| Total (experimentos e persistência) | 224/224 |

H.1: 81,4250 s. H.2: 99,2075 s. Foram validadas 80 tabelas, 4.505.521 linhas tabulares (não são comentários distintos), 34 arquivos de figuras (17 PNG e 17 SVG), 123 hashes de artefatos; 124 arquivos finais, incluindo manifesto. Volume protegido: 95,23 MB conforme unidade exibida no log (MiB). A validação tabular demonstra equivalência serializada, não identidade de tipos pandas; não houve campos JSON nas tabelas exportadas. A validação estrutural de figuras não substitui revisão editorial.

- Corpus preparado: versão `20261129T173906845582Z`, notebook 15, 20.305 linhas e 16 colunas.
- SHA-256 do corpus: `5fe625eba17526d7a3121cb99bae31fb203b577bf9e601e09f8979ae47887742`.
- Execução de persistência: `20261130T030714512641Z`.
- Diretório relativo: `dados/processados/analise_lexical_comparativa/20261130T030714512641Z/`.
- Manifesto: `manifesto.json` nesse diretório.
- SHA-256 do manifesto: `d97a3373646462fe26c32b79b4e3349bc5380659a5129a7aa7533294b2aeef4a`.

Os resultados de H.2 foram conferidos nas saídas salvas do notebook, não por acesso direto aos arquivos do Windows. A documentação presente complementa o manifesto sem modificá-lo.

## Continuidade

Notebook 17: exploração temática. Recuperar primeiro o desenho metodológico experimental original (`desenho_metodologico_experimental_PLN_20261129_v1_1.md`) e confirmar os experimentos e a pergunta de pesquisa antes de fixar modelos ou hiperparâmetros. Reutilizar a versão explícita do corpus do notebook 15, sem depender do kernel do notebook 16. Preservar identificação por vídeo/janela e os textos originais. Comparar temas exploratórios com evidências textuais, sem equipará-los automaticamente aos enquadramentos anotados. Priorizar procedimentos compatíveis com o prazo de 03/12 para resultados e 07/12 para entrega. Envio padrão: notebook completo salvo; exportador ZIP opcional.

**Estado: Módulo I encerrado. Nenhum experimento adicional necessário.**
