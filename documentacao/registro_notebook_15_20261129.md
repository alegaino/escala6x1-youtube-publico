# Registro metodológico — Notebook 15: integração e preparação dos corpora

**Projeto:** PLN aplicado aos comentários do YouTube sobre o fim da escala de trabalho 6×1 no Brasil  
**Instituição:** UTFPR — MBA/Especialização em Ciência de Dados  
**Data:** 29/11/2026  
**Referência metodológica:** desenho experimental consolidado v1.1  
**Situação:** etapas C e D concluídas, conforme saídas de execução fornecidas pelo pesquisador.

## 1. Integração e harmonização

Os três corpora consolidados foram carregados conservadoramente, com confirmação dos três hashes SHA-256 registrados no documento metodológico. As estruturas foram harmonizadas em 12 colunas, preservando IDs, ordem interna, texto decodificado dos CSVs, metadados e contagens. As datas foram convertidas para UTC. Os campos arquivo_origem e pagina, exclusivos de 2024, permaneceram ausentes nos registros de 2026. A equivalência semântica das contagens de respostas foi sustentada pela procedência comum no atributo totalReplyCount da API do YouTube. Algumas rotinas de 2024 usavam zero como padrão para ausência do atributo; não foi determinado se esse padrão foi efetivamente empregado.

A concatenação vertical produziu 20.305 comentários com IDs globalmente únicos, provenientes de 18 vídeos. Não houve exclusão de comentários, deduplicação textual ou alteração dos arquivos originais.

| Janela | Vídeos | Comentários | Textos originais distintos | Chaves distintas |
|---|---:|---:|---:|---:|
| Novembro/2024 | 6 | 11.439 | 11.248 | 11.243 |
| Maio/2026 | 6 | 6.692 | 5.357 | 5.350 |
| Outubro/2026 | 6 | 2.174 | 2.155 | 2.155 |
| Integral | 18 | 20.305 | 18.668 | 18.656 |

## 2. Preparação textual

O corpus preparado preserva as 12 colunas integradas e acrescenta quatro campos derivados, totalizando 16 colunas e 81.220 valores derivados.

| Campo | Regra | Finalidade |
|---|---|---|
| texto_original | Nenhuma transformação | Referência textual |
| texto_conservador | CRLF e CR convertidos em LF | Análise qualitativa e modelos de linguagem |
| chave_textual | `re.sub(r"\s+", " ", texto).strip()` | Equivalência por espaços, sensível à caixa |
| hash_textual | SHA-256 da chave codificada em UTF-8 | Agrupamento global |
| texto_lexical | Chave textual convertida com `lower()` | Preparação básica para análise lexical e temática |

Não foram realizadas remoção indiscriminada de stopwords, acentos, emojis ou pontuação, correção ortográfica, lematização, stemming ou vetorização. Transformações adicionais dependem da tarefa. A adequação científica das representações permanece sujeita à avaliação experimental.

## 3. Diagnósticos de repetição e equivalência

| Abrangência | Textos originais distintos | Ocorrências excedentes | Grupos repetidos | Membros de grupos repetidos | Membros (%) |
|---|---:|---:|---:|---:|---:|
| Novembro/2024 | 11.248 | 191 | 105 | 296 | 2,5876 |
| Maio/2026 | 5.357 | 1.335 | 162 | 1.497 | 22,3700 |
| Outubro/2026 | 2.155 | 19 | 14 | 33 | 1,5179 |
| Integral | 18.668 | 1.637 | 294 | 1.931 | 9,5100 |

O maior grupo de textos originais idênticos possui 519 comentários. A repetição não comprova automação ou coordenação. A soma das contagens de textos distintos por janela supera a contagem global em 92; essa diferença não corresponde necessariamente ao número de textos compartilhados.

A chave textual possui 18.656 valores distintos e o hash possui a mesma cardinalidade, com correspondência biunívoca observada. Foram confirmadas 88 chaves compartilhadas entre janelas, envolvendo 509 comentários. A representação lexical apresenta 18.574 valores distintos. A normalização dos espaços reduz a cardinalidade em 12 e a conversão para minúsculas em outros 82, sem eliminar registros. Esses números não equivalem à quantidade de comentários modificados.

Para modelagem supervisionada, utilizar agrupamento global por chave/hash e investigar equivalências adicionais introduzidas pelo pré-processamento dos modelos e quase duplicatas. Para análises lexicais e temáticas, preservar o corpus integral como referência e examinar sensibilidade a textos distintos por janela e peso igual por vídeo.

## 4. Validações computacionais

| Etapa | Testes aprovados |
|---|---:|
| C.2.2 | 45/45 |
| C.3 | 8/8 |
| C.4 | 34/34 |
| C.5 | 12/12 |
| D.2 | 33/33 |
| D.3 | 10/10 |
| D.4 | 16/16 |
| D.5 | 12/12 |
| Total | 170/170 |

Etapa C: 99/99; etapa D: 71/71. As seis comparações com referências anteriores foram aprovadas. A releitura dos corpora persistidos demonstrou equivalência integral com os DataFrames validados, incluindo tipos, valores e ordem. Os manifestos e hashes dos artefatos foram conferidos na execução local. Os testes são controles computacionais, parcialmente redundantes, e não evidências independentes de desempenho científico.

Tempos observados: D.3 = 0,9867 s; D.4 = 0,6439 s; D.5 = 1,2600 s. Esses tempos descrevem a execução local, não um benchmark generalizável.

## 5. Artefatos e versões de referência

Caminhos relativos à raiz do projeto. Os arquivos locais não foram inspecionados diretamente neste ambiente; os caminhos e resultados foram informados nas saídas de execução.

### Etapa C — 20261129T172445620572Z

Diretório: `dados/processados/integracao/20261129T172445620572Z/`

- `corpus_integrado_20261129T172445620572Z.csv`
- `corpus_integrado_manifesto_20261129T172445620572Z.json`
- Registro de validação da integração e diagnóstico de repetições exatas.

### Etapa D — 20261129T173906845582Z

Diretório: `dados/processados/preparacao_textual/20261129T173906845582Z/`

- `corpus_preparado_20261129T173906845582Z.csv`
- `corpus_preparado_manifesto_20261129T173906845582Z.json`
- `carregar_corpus_preparado.py`
- Registros de validação textual, diagnóstico de representações, efeitos das transformações, equivalências textuais e equivalências temporais.

Os hashes específicos dos novos arquivos devem ser recuperados dos manifestos locais, não presumidos. Utilizar a versão explícita acima nos próximos notebooks e verificar o hash do módulo antes de executá-lo, bem como o hash do corpus durante o carregamento. Não selecionar automaticamente versões mais recentes sem verificação.

**Nota de documentação:** a regra efetivamente implementada para a chave textual é `re.sub(r"\s+", " ", texto).strip()`. Caso a descrição textual no manifesto apresente barras invertidas adicionais após a desserialização JSON, tratar como imprecisão descritiva, sem modificar silenciosamente o manifesto validado. Registrar eventual correção em adendo versionado.

## 6. Continuidade operacional

Próximo notebook: `16_analise_lexical_comparativa.ipynb` (M1; PQ1; experimentos E1–E3). Carregar o corpus preparado a partir do disco, sem depender do estado do notebook 15. Priorizar frequências relativas e documentais, n-gramas, distinção e similaridade lexical, com análises de sensibilidade. Definir denominadores, tokenização e tratamento das notações de jornada explicitamente durante a implementação. Não aguardar a conclusão da anotação humana para iniciar M1 ou M2.

As etapas A, B, C e D estão encerradas conforme os resultados comunicados. Permanecem pendentes os módulos científicos M1–M6 e as decisões experimentais específicas de cada tarefa. A meta de consolidação computacional é 03/12/2026; reservar 04–07/12 para relatório, apresentação, vídeo e revisão.
