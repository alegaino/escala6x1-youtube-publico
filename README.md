# Potencialidades e limitações do Processamento de Linguagem Natural na análise do debate sobre o fim da escala 6×1 no YouTube

**Autor:** Alexandre Augusto Pereira Gaino

**Instituição:** Universidade Tecnológica Federal do
Paraná (UTFPR)

**Curso:** Especialização em Ciência de Dados

**Natureza:** Projeto Integrador

**Ano:** 2026

## 1. Apresentação

Este repositório reúne os códigos, procedimentos
metodológicos, documentação e resultados científicos
de uma investigação sobre o emprego de técnicas de
Processamento de Linguagem Natural (PLN) na análise
de comentários publicados no YouTube a respeito do
fim da escala de trabalho 6×1 no Brasil.

A pesquisa possui caráter exploratório, descritivo
e experimental, com predominância metodológica e
computacional.

O estudo distingue a caracterização dos discursos
observados da capacidade dos modelos de reproduzir
classificações humanas e recuperar distribuições
agregadas.

Não se pretende estimar a opinião pública brasileira
nem avaliar causalmente os efeitos econômicos ou
sociais da extinção da escala 6×1.

## 2. Problema de pesquisa

Quais são as potencialidades e limitações das
técnicas de Processamento de Linguagem Natural na
caracterização, comparação temporal e classificação
multidimensional dos comentários publicados no YouTube
sobre o fim da escala de trabalho 6×1 no Brasil,
considerando três períodos de maior interesse de
busca pelo tema e utilizando a anotação humana como
referência para a avaliação dos métodos de classificação?

## 3. Objetivo geral

Investigar as potencialidades e limitações das
técnicas de PLN na caracterização, comparação temporal
e classificação multidimensional dos comentários,
considerando três janelas temporais delimitadas
a partir dos indicadores de interesse de busca
do Google Trends.

### Perguntas específicas

- **PQ1:** Quais padrões lexicais caracterizam os
  comentários nas três janelas temporais e quais
  diferenças podem ser identificadas entre elas?
- **PQ2:** Quais tópicos latentes podem ser
  identificados por técnicas não supervisionadas
  de PLN e como se distribuem nas três janelas?
- **PQ3:** Qual é o grau de concordância entre os
  anotadores nas diferentes dimensões analíticas
  e quais dificuldades interpretativas são observadas?
- **PQ4:** Em que medida diferentes técnicas de PLN
  conseguem reproduzir as classificações humanas?
- **PQ5:** Em que medida os classificadores avaliados
  contribuem para a caracterização automatizada
  do corpus e para a identificação de diferenças
  entre as janelas temporais?

## 4. Corpus da investigação

| Janela temporal | Vídeos | Comentários |
|---|---:|---:|
| Novembro de 2024 | 6 | 11.439 |
| Maio de 2026 | 6 | 6.692 |
| Outubro de 2026 | 6 | 2.174 |
| **Total** | **18** | **20.305** |

A referência anotada compreende:

- 630 avaliações realizadas por dois anotadores;
- 558 comentários distintos;
- 72 comentários compartilhados entre os anotadores;
- 711 pares alvo–avaliação;
- 897 atribuições de enquadramento.

As versões definitivas das anotações envolveram
revisão assistida por inteligência artificial.
Consequentemente, as medidas de concordância não
representam concordância humana estritamente
independente.

## 5. Arquitetura metodológica

A investigação foi organizada em seis módulos:

1. Constituição e auditoria dos corpora.
2. Preparação textual e análise lexical comparativa.
3. Exploração temática não supervisionada.
4. Anotação multidimensional e avaliação da concordância.
5. Modelagem supervisionada lexical e semântica.
6. Aplicação exploratória e síntese científica integrada.

### Principais técnicas

- Frequências lexicais e documentais normalizadas.
- Rarefação analítica da diversidade vocabular.
- Log-odds regularizado e TF-IDF.
- Similaridade de Jaccard e do cosseno.
- Divergência de Jensen-Shannon.
- Latent Dirichlet Allocation (LDA).
- Non-negative Matrix Factorization (NMF).
- Multinomial Naive Bayes.
- Regressão logística regularizada.
- Máquinas de vetores de suporte lineares.
- Representações semânticas multilíngues.
- Classificação multiclasse e multirrótulo.
- Validação cruzada agrupada.
- Classificação seletiva e análises de sensibilidade.

## 6. Principais resultados científicos

### Caracterização lexical

A última janela temporal apresentou maior diversidade
lexical padronizada. Novembro de 2024 e maio de 2026
constituíram o par lexicalmente mais próximo em
89 das 108 especificações examinadas.

### Modelagem temática

A solução exploratória LDA com dez tópicos apresentou
estruturas discursivas interpretáveis. Entretanto,
os diagnósticos evidenciaram limitações de estabilidade
e sensibilidade à composição dos corpora.

### Concordância entre anotadores

A concordância exata para posicionamentos atingiu
83,33%, com kappa de aproximadamente 0,716.

Nas demais dimensões, especialmente nos
enquadramentos e nas relações alvo–avaliação,
foram observadas dificuldades adicionais de
classificação e concordância.

### Modelagem supervisionada

O ensemble lexical-semântico ME01 atingiu F1-macro
médio de 0,6438 na validação cruzada agrupada,
contra 0,6102 do modelo lexical M04.

A superioridade semântica não foi generalizada:
em outra avaliação interna, o modelo lexical
apresentou melhor desempenho.

### Aplicação exploratória

As 30 especificações examinadas evidenciaram
regularidades entre novembro de 2024 e outubro
de 2026, incluindo:

- Redução relativa das classificações favoráveis.
- Redução relativa das classificações contrárias.
- Aumento da categoria sem posicionamento identificável.

Entre os posicionamentos identificados, a participação
favorável diminuiu entre 10,20 e 17,32 pontos
percentuais, conforme a especificação analítica.

Esses valores não constituem estimativas da opinião
pública, intervalos de confiança ou medidas de
mudança individual de posicionamento.

### Classificação seletiva

Na avaliação out-of-fold, o F1-macro do ensemble
passou de 0,6415 para 0,7833 entre as classificações
aceitas, com cobertura de 53,00%.

No corpus integral, a cobertura foi de 62,65%,
com retenção diferencial entre as categorias e
sem verificação de acurácia no conjunto integral.

## 7. Organização do repositório

| Diretório ou arquivo | Conteúdo |
|---|---|
| [notebooks](notebooks/) | 23 notebooks científicos |
| [ambientes](ambientes/) | Inventários das dependências |
| [documentacao](documentacao/) | Documentação metodológica |
| [dados](dados/) | Restrições e módulos Python selecionados |
| [resultados/notebook21](resultados/notebook21/) | Produtos científicos definitivos |
| [CITATION.cff](CITATION.cff) | Metadados para citação |
| [.env.example](.env.example) | Exemplo de configuração da API |

## 8. Roteiro de consulta

Recomenda-se iniciar pela documentação metodológica,
seguida dos notebooks correspondentes aos módulos
de interesse.

Para consultar os resultados científicos sem
executar código, acessar diretamente:

- [Tabelas principais](resultados/notebook21/tabelas/)
- [Tabelas complementares](resultados/notebook21/complementos/)
- [Figuras científicas](resultados/notebook21/figuras/)
- [Dossiê científico](resultados/notebook21/documentacao/dossie_cientifico.md)

A execução definitiva de referência do Notebook 21
possui o identificador `20261205T205739042943Z`.

Os identificadores históricos das execuções foram
preservados nos códigos e na documentação.

## 9. Ambientes computacionais

Os experimentos foram desenvolvidos em Windows,
utilizando Python 3.14.10.

Foram empregados dois ambientes virtuais separados:

- Ambiente original de preparação, análise lexical,
  modelagem temática e classificação supervisionada.
- Ambiente complementar de experimentação semântica.

Os inventários de pacotes e versões estão disponíveis
no diretório [ambientes](ambientes/).

Esses inventários documentam as configurações
efetivamente observadas, mas não constituem garantia
de instalação bem-sucedida em outros sistemas.

## 10. Configuração da API e dos caminhos

Para etapas de coleta que dependam da API do YouTube,
é necessário obter uma credencial própria e configurar
a variável `YOUTUBE_API_KEY`.

O arquivo `.env.example` apresenta a estrutura
esperada, sem qualquer credencial verdadeira.

A raiz do repositório é localizada dinamicamente
nos notebooks adaptados. Também pode ser indicada
pela variável `ESCALA6X1_PROJECT_ROOT`.

Determinadas etapas históricas dependem de arquivos
externos não distribuídos. Consultar:

[Configuração de caminhos](documentacao/configuracao_caminhos.md).

## 11. Disponibilidade dos dados

Esta versão não inclui os comentários originais,
as planilhas individuais de anotação, as credenciais
de acesso ou os checkpoints binários.

São disponibilizados resultados científicos agregados,
procedimentos metodológicos e códigos selecionados.

A disponibilização de dados adicionais está
condicionada à avaliação de privacidade, aos direitos
de terceiros e às condições de redistribuição
aplicáveis aos dados da plataforma.

## 12. Reprodutibilidade e limitações computacionais

Os notebooks constituem registros computacionais
da investigação, organizados em etapas experimentais.

Foram preservados os algoritmos, os parâmetros,
os controles experimentais e a documentação científica.

A repetição de importações e de procedimentos
auxiliares decorre da organização modular das
etapas. Não foi realizada uma refatoração integral
após o encerramento experimental.

As saídas foram removidas das cópias dos notebooks
por razões de segurança e privacidade.

Foram realizadas adequações localizadas nos caminhos,
com validação sintática das células modificadas.

Os notebooks sanitizados não foram integralmente
reexecutados em ambiente independente. A ausência
dos corpora originais, de determinados arquivos
intermediários e dos checkpoints limita sua execução.

Portanto, este repositório oferece transparência
metodológica, documentação dos experimentos e
possibilidade de inspeção dos resultados agregados,
mas não constitui um pacote integralmente
reproduzível de forma autônoma.

## 13. Limitações científicas

- Seleção intencional e não probabilística dos vídeos.
- Três janelas temporais descontínuas.
- Concentração desigual de comentários por vídeo.
- Repetições textuais e sensibilidade às ponderações.
- Documentação histórica parcial do Google Trends.
- Instabilidade de determinadas soluções temáticas.
- Dimensão reduzida da base anotada.
- Predominância de anotações individuais.
- Revisão das anotações assistida por IA.
- Ausência de validação externa independente.
- Dificuldades de classificação multirrótulo.
- Ausência de calibração dos escores de confiança.

## 14. Ética e privacidade

A investigação utilizou comentários publicamente
acessíveis, considerando seu conteúdo textual
como unidade de análise.

A divulgação prioriza resultados agregados,
sem finalidade de identificação individual dos
participantes.

As credenciais de acesso, os ambientes virtuais,
os dados brutos e os arquivos pessoais não integram
a seleção destinada à publicação.

## 15. Como citar

Alexandre Augusto Pereira Gaino. (2026).
*Potencialidades e limitações do Processamento de Linguagem Natural na análise do debate sobre o fim da escala 6×1 no YouTube*.
Projeto Integrador, Especialização em Ciência de Dados,
Universidade Tecnológica Federal do Paraná (UTFPR).

Os metadados para citação encontram-se no arquivo
[CITATION.cff](CITATION.cff).

## 16. Direitos e licença

A disponibilidade pública do repositório não
implica automaticamente uma licença ampla para
reutilização dos materiais.

Até a definição de uma licença específica,
permanecem aplicáveis os direitos de autoria
e as condições pertinentes aos materiais de terceiros.

## Sanitização complementar de privacidade

A revisão direta da versão de divulgação identificou registros individualizados incorporados às fontes dos notebooks. Foram reservados blocos de código e Markdown dos Notebooks 18 e 19, preservando a numeração das células. O código dessas células foi substituído por uma interrupção explícita; não são exemplos simulados nem etapas executáveis sem os materiais privados. No Notebook 08, a verificação histórica de duplicação requer a variável de ambiente `ESCALA6X1_NB08_COMMENT_ID`. Referências individuais no Notebook 14 e no desenho metodológico foram generalizadas. Os originais e os 51 produtos científicos definitivos do Notebook 21 foram preservados. A versão pública não permite reprodução integral das etapas reservadas; nenhum experimento foi reexecutado.
