# Registro de decisões metodológicas e desenho experimental aprovado

**Projeto:** Análise de comentários do YouTube sobre o fim da escala de trabalho 6×1 no Brasil  
**Instituição:** UTFPR — MBA/Especialização em Ciência de Dados  
**Data de referência:** 29/11/2026  
**Versão:** 1.1  
**Situação:** Etapas A e B concluídas; integração dos corpora (C) a iniciar.

## 1. Finalidade e status
Registro consolidado para execução, relatório técnico e continuidade. A arquitetura híbrida, as perguntas, a matriz experimental e as estratégias de avaliação foram aprovadas. Os resultados de auditoria e testes funcionais são observados; desempenho científico, configurações finais e aplicação integral permanecem pendentes. Preservar a versão 1.0 como histórico.

## 2. Contexto e delimitação empírica

O estudo investiga manifestações publicadas em vídeos selecionados do YouTube sobre o fim da escala 6×1, mediante técnicas de Processamento de Linguagem Natural (PLN) e um protocolo multidimensional de anotação humana.

| Janela temporal | Vídeos | Comentários | Textos distintos antes de nova normalização |
|---|---:|---:|---:|
| Novembro/2024 | 6 | 11.439 | 11.248 |
| Maio/2026 | 6 | 6.692 | 5.357 |
| Outubro/2026 | 6 | 2.174 | 2.155 |
| Total | 18 | 20.305 | Não calculado globalmente |

As janelas possuem 32 dias cada, em UTC. A identificação inicial dos vídeos envolveu pesquisa manual no YouTube pelo tema, em períodos de interesse identificados previamente com auxílio do Google Trends. A seleção é intencional, não probabilística; as verificações posteriores com API não a transformam em amostragem representativa ou busca exaustiva. O registro operacional anterior descreve os primeiros 20 resultados como regra de triagem; os inventários preservados não comprovam necessariamente 20 candidatos em cada janela.

A auditoria da cobertura dos vídeos caracterizou novembro/2024 pela discussão inicial, mobilização social e argumentos econômicos, jurídicos e políticos; maio/2026 pela tramitação legislativa, alternativas de jornada, implementação e disputas políticas; outubro/2026 pela regulamentação, alcance das mudanças, consequências econômicas e divergências sobre seus efeitos. Essas caracterizações dizem respeito aos vídeos selecionados, não à evolução representativa de todo o debate nacional.

Há forte desigualdade na contribuição dos vídeos. Em particular, o canal de Nikolas Ferreira responde por 69,46% dos comentários de novembro/2024 e 91,83% dos de maio/2026, conforme análises anteriores. Comparações temporais devem considerar a composição dos vídeos e a concentração de comentários, sem atribuir automaticamente diferenças ao efeito do tempo.

## 3. Decisão central aprovada: abordagem híbrida e modular

Adota-se uma abordagem híbrida, com predominância metodológica e computacional, articulando a caracterização empírica do corpus e a avaliação de técnicas de PLN contra anotações humanas. A aplicação de classificadores ao corpus integral é complementar e condicionada à qualidade demonstrada em cada tarefa.

| Eixo | Finalidade | Dependência |
|---|---|---|
| I — Caracterização empírica | Investigar padrões lexicais, temporais e temáticos dos 20.305 comentários | Não depende de rótulos humanos |
| II — Avaliação metodológica | Investigar concordância humana, desempenho e erros dos classificadores | Depende das anotações disponíveis |
| III — Aplicação experimental | Aplicar classificadores considerados adequados ao corpus integral | Depende de validação específica por tarefa |

A classificação integral de todas as dimensões não é compromisso obrigatório. Resultados insatisfatórios dos modelos também podem constituir evidência científica sobre limitações da automatização. A modularidade busca garantir entregas progressivas mesmo diante de atrasos; não elimina dependências técnicas nem garante, por si, atendimento a todos os requisitos institucionais.

## 4. Perguntas e objetivos aprovados (B.1)
**Pergunta central:** Quais são as potencialidades e limitações das técnicas de Processamento de Linguagem Natural na caracterização, comparação temporal e classificação multidimensional dos comentários publicados no YouTube sobre o fim da escala de trabalho 6×1 no Brasil, considerando três períodos de maior interesse de busca pelo tema e utilizando a anotação humana como referência para a avaliação dos métodos de classificação?

**Objetivo geral:** Investigar as potencialidades e limitações das técnicas de Processamento de Linguagem Natural na caracterização, comparação temporal e classificação multidimensional dos comentários publicados no YouTube sobre o fim da escala de trabalho 6×1 no Brasil, considerando três janelas temporais delimitadas a partir de períodos de maior interesse de busca identificados pelo Google Trends e utilizando a anotação humana como referência para a avaliação dos métodos de classificação.

Objetivos específicos:
1. Construir, validar e caracterizar o corpus.
2. Comparar padrões lexicais entre janelas.
3. Explorar tópicos latentes e sua distribuição temporal.
4. Desenvolver e avaliar o protocolo de anotação e a concordância humana.
5. Comparar técnicas computacionais para identificar posicionamentos, enquadramentos, alvos e sentimentos associados.
6. Investigar erros, limitações e desempenho temporal quando viável.
7. Explorar condicionalmente a aplicação de classificadores ao corpus integral.

| Pergunta | Evidência esperada |
|---|---|
| PQ1 — Quais padrões lexicais caracterizam os comentários nas três janelas temporais e quais diferenças podem ser identificadas entre elas? | Frequências, distinção e similaridade |
| PQ2 — Quais tópicos latentes podem ser identificados por técnicas não supervisionadas de PLN e como se distribuem nas três janelas temporais? | Tópicos e inspeção qualitativa |
| PQ3 — Qual é o grau de concordância entre os anotadores humanos nas diferentes dimensões analíticas e quais dificuldades interpretativas são observadas? | Concordância e divergências |
| PQ4 — Em que medida diferentes técnicas de PLN conseguem reproduzir as classificações humanas, considerando as dimensões analíticas e as janelas temporais investigadas? | Métricas, comparação e erros |
| PQ5 — Em que medida os classificadores avaliados podem contribuir para a caracterização automatizada do corpus integral e para a identificação de diferenças entre as três janelas temporais? | Aplicação condicionada à avaliação |

O pesquisador confirmou a aderência da proposta à finalidade computacional do curso. Recuperar futuramente os parâmetros originais do Google Trends (termo, região, intervalo e modalidade). A comparação é entre recortes de comentários, não acompanhamento longitudinal dos mesmos indivíduos. Métodos devem servir às perguntas e podem ser substituídos mediante justificativa.

## 5. Arquitetura modular e entregáveis

A infraestrutura comum alimenta os módulos independentes. Os módulos 1 e 2 não dependem das anotações nem um do outro. O módulo 3 alimenta os módulos 4 e 5; estes podem ser executados independentemente entre si. O módulo 6 depende de pelo menos um classificador adequadamente validado, e não da conclusão de todos os experimentos. O relatório incorpora os módulos efetivamente concluídos.

| Bloco | Entrada | Entregável mínimo | Prioridade |
|---|---|---|---|
| Infraestrutura comum | Três CSV consolidados | Corpus integrado, representações textuais, manifesto e verificações | Essencial |
| M1 — Análise lexical | Corpus integrado | Tabelas, gráficos e interpretação comparativa | Essencial |
| M2 — Exploração temática | Representação textual apropriada | Tópicos, exemplos e avaliação qualitativa | Alta; complementar à entrega principal |
| M3 — Anotação humana | Planilhas anotadas e protocolo | Base validada, distribuição de rótulos, concordância e divergências | Essencial, condicionado à disponibilidade |
| M4 — Modelos tradicionais | Referência humana e partições documentadas | Baseline, métricas comparativas e análise de erros | Essencial, condicionado à disponibilidade |
| M5 — Modelos de linguagem | Protocolo, referência e avaliação protegida | Comparação experimental documentada | Complementar |
| M6 — Aplicação integral | Corpus integrado e modelo validado | Predições rastreáveis e interpretação limitada ao domínio investigado | Condicional |

Cada módulo deve produzir arquivos persistentes, síntese metodológica em Markdown, parâmetros, limitações e verificações de conclusão. Não depender de variáveis mantidas em memória por outro notebook. Os nomes de arquivos, formatos finais e testes específicos serão definidos durante a implementação.

## 6. Anotação humana e referência de avaliação

O protocolo distingue posicionamento em relação ao fim da escala 6×1, sentimento, alvo da avaliação, enquadramento temático, evidências textuais e observações. Um comentário pode conter múltiplos pares Sentimento–Alvo. Não se deve confundir sentimento negativo dirigido a políticos ou empresários com posicionamento contrário à proposta de jornada.

A estrutura original dos rótulos deve ser preservada. A eventual consolidação de categorias raras para experimentos específicos deverá ser justificada, documentada e não alterar os registros humanos originais.

### 6.1. Disponibilidade e desenho amostral confirmados
A1: 360 IDs distintos, 180 de novembro/2024 revisados, 90 de maio/2026 em revisão parcial e 90 de outubro/2026 anotados, aguardando revisão. A2: 270 selecionados, dos quais 180 prioritários (72 compartilhados e 108 inéditos), 90 opcionais inéditos. Por janela: 24 compartilhados, 36 inéditos prioritários e 30 opcionais; por vídeo: 4, 6 e 5. A2 preenchido ainda não auditado. Cenários de avaliação: 360, 468 ou 558 IDs distintos, respectivamente, com 356, 464 ou 554 chaves textuais distintas. Calibração: 105 IDs separados, sem equivalentes textuais em A1 ou A2 segundo a chave adotada.

### 6.2. Contrato relacional
Versões: atualizado → anotado → revisado; nome não comprova revisão completa. Selecionar por manifesto explícito com versão, situação e SHA-256. `Anotacao` contém posicionamento, enquadramentos (separados por ponto e vírgula), evidência e observações; `Pares_Detalhes` é fonte primária de todos os pares, inclusive únicos; não concatenar com os resumos de sentimento/alvo. `Rastreabilidade` liga IDs a vídeo/canal. Entidades: comentários; anotações por ID+anotador; enquadramentos por anotação+rótulo; pares por anotação+numero_par; controle amostral. Não identificável é enquadramento exclusivo; campo ausente não é rótulo. Preservar descrições específicas e repetições de categoria referentes a entidades distintas.

### 6.3. Fontes atuais A1 (não congeladas)
Pasta `dados/anotacao/primeiro_anotador_2026_atualizado/`:

| Arquivo | Situação | Pares | SHA-256 |
|---|---|---:|---|
| avaliacao_2024_90_comentarios_VBA_v1_1_revisada.xlsm | Revisada | 129 | 174920257c6841714150bb14503c034d16f93110b3054238de6a07f378235000 |
| avaliacao_2024_complementar_90_VBA_v1_2_revisada.xlsm | Revisada | 118 | 55365586bcdaf46b685bc3403c8bd841f2aba48ec61d516761d25317773c6924 |
| avaliacao_2026_maio_90_comentarios_revisado.xlsm | Revisão parcial | 108 | 02f971eb9a93087395a75324a7584e0ca1576c76017386edf88cd7ffec72bfc2 |
| avaliacao_2026_outubro_90_comentarios_anotado.xlsm | Sem revisão | 101 | 9a78ae24f366a7b5c2259375ea06466a9216e626865cf291ad6932352517ac11 |

Controle A2: `dados/anotacao/segundo_anotador/20261125T030504782696Z/controle_pesquisador/controle_selecao_270.csv`. Os seis instrumentos originais em `planilhas_vba` não comprovam devolução das avaliações. Atualizar manifesto quando chegarem as versões finais.

### 6.4. Concordância e referência (aprovado)
Preservar avaliações independentes antes de conciliar. Kappa de Cohen e concordância observada/matriz de contingência para posicionamento; Jaccard médio, F1, correspondência exata e concordância por categoria para conjuntos de enquadramentos, alvos e pares. Sentimento em alvos correspondentes: documentar cobertura, ambiguidade e Kappa quando aplicável. Evidências/descrições: avaliação qualitativa. Resultados por janela (24 compartilhados) exploratórios. Não há limiar universal de Kappa. Preservar separadamente anotações independentes, conciliadas e exclusivas; investigar diferenças sistemáticas de A2 antes de combinar. Denominar referência humana anotada, não padrão-ouro indiscriminadamente.

## 7. Matriz experimental e avaliação aprovadas (B.2–B.3)
| Código | Experimento | PQ | Métodos candidatos | Prioridade |
|---|---|---|---|---|
| E0 | Integração | Transversal | Engenharia e validação | Essencial |
| E1 | Frequências | PQ1 | Frequências relativas/documentais e n-gramas | Essencial |
| E2 | Distinção lexical | PQ1 | Log-odds ponderado, TF-IDF | Alta |
| E3 | Similaridade | PQ1 | Cosseno e distância Jensen-Shannon | Alta |
| E4 | Tópicos | PQ2 | NMF, LDA ou alternativa justificada | Alta |
| E5 | Concordância | PQ3 | Kappa, Jaccard | Essencial |
| E6 | Supervisionado | PQ4 | Dummy, NB, logística, SVM linear | Essencial |
| E7 | Semântico | PQ4 | Embeddings/LLM | Complementar |
| E8 | Transferência temporal | PQ4 | Validação entre janelas | Complementar |
| E9 | Erros | PQ4 | Métricas e análise qualitativa | Essencial |
| E10 | Aplicação integral | PQ5 | Modelo validado por tarefa | Condicional |

### 7.1. Lexical e tópicos
Corpus integral como referência; sensibilidade a textos distintos dentro de cada janela e agregação com peso igual por vídeo. Cobertura, denominadores, consistência, interpretabilidade e robustez. Tópicos: modelo comum como candidato para comparação temporal; NMF (TF-IDF) e LDA (contagens); k=5,8,10,15 e min_df=2,5 como candidatos, não grade obrigatória. Três sementes fixas nos finalistas; alinhar tópicos entre execuções. Coerência NPMI ou equivalente, diversidade, estabilidade, inspeção de termos/documentos, cobertura. Não comparar perplexidade diretamente com erro de reconstrução. Documentos sem representação não recebem tópico automaticamente. Tópicos não equivalem a enquadramentos humanos. Comparação exploratória entre ambos é complementar.

### 7.2. Tarefas supervisionadas
Posicionamento essencial; enquadramentos e alvos multirrótulo e sentimento condicionado ao alvo de alta prioridade; pares conjuntos complementares; evidências opcionais. Preservar cinco classes originais; P1 cinco classes, P2 três predominantes (restrito, não aplicável integralmente), P3 identificável versus não identificável são alternativas ainda a selecionar. Pares: classificação direta multirrótulo ou em etapas (alvo e sentimento), sem obrigatoriedade de ambas. Alvo humano conhecido é uma tarefa separada da identificação conjunta; descrições humanas não são entrada disponível na aplicação automática.

### 7.3. Validação aprovada
Calibração fora do teste, inclusive equivalentes; pode servir a prompts, testes preliminares ou treinamento auxiliar compatível. Validação cruzada agrupada (3 ou 5 folds a definir), estratificada quando viável; auditar suporte em cada fold. Decidir antes do treinamento se os 72 compartilhados serão reservados para avaliação independente. Agrupar por ID e chave textual global; investigar quase duplicatas. Ajustar vetorizadores, seleção de atributos, rebalanceamento e hiperparâmetros apenas no treino/validação interna, ou fixar parâmetros previamente. Pipelines; mesmos conjuntos e métricas para comparar modelos; preservar predições out-of-fold, média e dispersão. Se houver seleção de modelo com base nos resultados OOF, não tratá-los como teste independente do modelo selecionado; usar avaliação externa ou aninhada quando viável. Para multirrótulo, verificar restrições de exclusividade e suporte; documentar convenções para rótulos ausentes.

Posicionamento: F1-macro principal, F1 ponderado, acurácia, balanced accuracy, precisão/recall/F1 por classe, suporte e confusão. Multirrótulo: F1-micro principal acompanhado de macro, F1-samples, Jaccard, exact match, Hamming loss e métricas por rótulo. Sentimento com alvo conhecido: métricas multiclasse se a unidade permitir rótulo único, documentando possíveis múltiplas polaridades na mesma categoria. Baselines triviais obrigatórios. Palavras, caracteres e combinação como representações candidatas. Não exigir busca extensa de hiperparâmetros.

E7: registrar modelo/versão, prompts, exemplos, parâmetros, respostas e falhas; verificar custo, privacidade e dependências; impedir exemplos de teste nos prompts. E8: treino em duas janelas e teste na terceira; expurgar equivalentes do treino; registrar classes ausentes. Treino 2024+maio/2026 → outubro/2026 é transferência para período posterior, não evidência causal de mudança discursiva.

E9: analisar predições fora da amostra e casos corretos; negação, ironia, implícitos, ambiguidade, dependência de contexto, múltiplos alvos/enquadramentos, informalidade, classes raras e divergência humana.

### 7.4. Aplicação integral e conclusão
Sem limiar universal de F1. Definir critérios específicos antes da avaliação final: desempenho frente a baseline, por classe, estabilidade, adequação temporal, cobertura, erros e diferenças entre proporções anotadas e previstas. A autorização é por dimensão. A amostra de avaliação não é representativa automaticamente da distribuição natural do corpus. Predições são estimativas, não medidas diretas de opinião pública. Para cada experimento, distinguir conclusão computacional, experimental e científica; apenas a última caracteriza resultado concluído para o relatório. Resultados negativos são informativos.

## 8. Integração, preparação textual e rastreabilidade

### 8.1. Esquema unificado proposto

| Coluna de destino | Origem 2024 | Origem 2026 |
|---|---|---|
| janela | Criar | Validar e padronizar |
| video_id | video_id | video_id |
| canal | canal | canal |
| comentario_id | comentario_id | comentario_id |
| texto_original | texto | texto |
| publicado_em_utc | publicado_em | publicado_em_utc |
| atualizado_em_utc | atualizado_em | atualizado_em_utc |
| curtidas | curtidas | curtidas |
| respostas | total_respostas | respostas |
| arquivo_origem | arquivo_origem | Ausente |
| pagina | pagina | Ausente |
| arquivo_corpus | Criar | Criar |

Confirmar a equivalência semântica das contagens de respostas e a referência temporal dos campos de 2024 antes da conversão. Não assumir UTC para datas ingênuas sem confirmação da procedência. Manter valores ausentes legítimos em metadados exclusivos de 2024. Preservar arquivos originais e o texto decodificado do CSV, sem correção ortográfica automática, e validar contagens, IDs globais, datas e hashes.

### 8.2. Representações textuais

Manter o texto original e criar representações derivadas conforme a tarefa: preparação conservadora (quebras de linha), chave de equivalência por espaços em branco, e representações lexicais específicas. Não remover indiscriminadamente negações, emojis, pontuação, acentos ou marcas coloquiais. Lematização e stopwords dependem da finalidade. A chave amostral existente usa `re.sub(r"\s+", " ", texto).strip()` e preserva caixa e conteúdo lexical.

As diferenças entre quantidade de comentários e textos distintos são 191, 1.335 e 19, respectivamente. São ocorrências excedentes, não o número de comentários pertencentes a grupos repetidos. A soma de textos distintos por janela não estabelece a unicidade global. Não excluir repetições automaticamente do corpus integral; construir análises de sensibilidade e chaves de agrupamento para avaliação supervisionada.

## 9. Estado computacional auditado

A Etapa A recuperou 15 implementações (14 nomes distintos), carregou os três corpora e confirmou os 20.305 registros esperados. Não houve valores ausentes detectados pelo método de leitura empregado; IDs são únicos dentro de cada corpus. A unicidade global foi confirmada na B.2.1.1. Cinco colunas possuem nomes comuns e tipos inferidos compatíveis.

Foram auditados 14 notebooks anteriores (00–13), com 288 células de código, quatro saídas de erro históricas e uma célula não analisável por AST. A inspeção foi estática e não comprova validade funcional de todas as rotinas. Não é necessário repetir integralmente as auditorias anteriores. O erro inicial de leitura do próprio notebook 14 não foi reavaliado pela A.2, que o excluiu deliberadamente; confirmar seu salvamento.

**Ambiente local:** Windows 11; Python 3.14.10; projeto `<RAIZ_DO_PROJETO>`; ambiente virtual `.venv`; VS Code/Jupyter via ipykernel. Versões observadas: pandas 3.1.0, numpy 2.5.4, openpyxl 3.1.5, matplotlib 3.11.2, seaborn 0.13.2, ipykernel 7.4.0. Na A.1, scikit-learn, scipy e joblib estavam ausentes; foram instalados e testados na B.4. Dependências de modelos de linguagem permanecem condicionais.

**Diretórios existentes:** `dados/brutos/`, `dados/processados/`, `dados/selecao/`, `dados/anotacao/`, `documentacao/`, `notebooks/`, `referencias/`, `resultados/`, `src/`.

### 9.1. Arquivos de referência

- `dados/processados/corpus_2024_seis_videos_20261114T174117335367Z.csv`
- `dados/processados/corpus_2026_maio_20261119T150527813495Z_consolidado.csv`
- `dados/processados/corpus_2026_outubro_20261119T150527813495Z_consolidado.csv`
- `dados/selecao/matriz_qualitativa_18_videos_20261124T165710332474Z.csv`
- `dados/selecao/matriz_qualitativa_18_videos_20261124T165710332474Z_manifesto.json`
- `documentacao/auditoria_selecao_18_videos_conclusoes_20261124T170016639059Z.md`
- `documentacao/protocolo_anotacao_v1_1.md` (conferir adendos e versão efetivamente aplicada nas planilhas)
- `documentacao/registro_projeto_parte-1.md` e `documentacao/registro_projeto_parte-2.md`

### 9.2. Notebooks e rotinas reutilizáveis

| Notebook | Função |
|---|---|
| 00–08 | Ambiente, coleta, validação e exploração piloto |
| `09_analise_exploratoria_2026.ipynb` | Análise exploratória de 2026 e `calcular_sha256()` |
| `10_analise_exploratoria_2024_seis_videos.ipynb` | Análise exploratória definitiva de 2024 |
| `11_consolidacao_metodologica_amostragem.ipynb` | Consolidação, calibração e funções de normalização |
| Notebook 12 (nome exato a conferir) | Auditoria de cobertura concluída |
| `13_amostras_segundo_anotador.ipynb` | Seleção amostral, integridade e instrumentos VBA |
| `14_inventario_infraestrutura_computacional.ipynb` | Etapa A e desenho experimental B |

Funções candidatas à reutilização do notebook 13: `preparar_id()`, `preparar_texto()`, `normalizar_quebras()`, `chave_textual_selecao()`, `hash_texto()`, `ler_aba()`, `exportar_csv()`, `descrever_caracteres()` e `exibir_frequencias()` (depende de `valores_preenchidos()`). Consolidar funções redundantes de hash e quebras de linha; validar dependências antes de reutilizar. Não converter valores faltantes em strings inadvertidamente.

### 9.3. Organização proposta dos próximos notebooks

| Notebook (proposta) | Bloco |
|---|---|
| `15_integracao_preparacao_corpora.ipynb` | Infraestrutura comum |
| `16_analise_lexical_comparativa.ipynb` | M1 |
| `17_exploracao_tematica.ipynb` | M2 |
| `18_integracao_anotacoes_concordancia.ipynb` | M3 |
| `19_modelagem_supervisionada.ipynb` | M4 |
| `20_avaliacao_modelos_linguagem.ipynb` | M5 |
| `21_aplicacao_corpus_integral.ipynb` | M6 |

A numeração é proposta e deve ser conferida antes da criação; a execução pode ocorrer fora da ordem numérica.

## 10. Gerenciamento do escopo e cronograma

**Prazo final: 07/12/2026.** Preservar 04–07/12 para relatório, apresentação, vídeo e revisão. O marco de consolidação computacional é 03/12. O planejamento é uma meta, não confirmação de execução.

| Data | Prioridade | Complemento, se houver condições |
|---|---|---|
| 29/11 | Fechar desenho, integrar e preparar corpora | Iniciar análise lexical |
| 30/11 | Análise lexical comparativa | Exploração temática |
| 01/12 | Consolidar anotações disponíveis e concordância | Preparar experimentos |
| 02/12 | Modelos tradicionais | Comparar LLM |
| 03/12 | Avaliação, erros e consolidação | Aplicar modelos validados |
| 04–07/12 | Relatório, apresentação, vídeo | Revisão final |

### Níveis de entrega acordados como estratégia de contingência

1. **Contingência:** auditoria, caracterização, protocolo e análise lexical. Não cumpre integralmente a contribuição metodológica pretendida.
2. **Meta científica principal:** nível 1 + concordância humana, modelagem supervisionada tradicional e análise de erros.
3. **Ampliação:** exploração temática e comparação com modelos de linguagem.
4. **Aplicação integral condicionada:** caracterização automatizada das dimensões suficientemente validadas no corpus integral.

Os níveis não são pré-requisitos rígidos entre módulos: M2 pode ser concluído antes de M4, e M6 pode usar um modelo tradicional validado sem esperar M5. Se houver atraso, reduzir primeiro os experimentos complementares e proteger a documentação dos resultados já obtidos. Se os rótulos não chegarem a tempo, registrar a limitação e restringir as conclusões; verificar a adequação da entrega de contingência aos requisitos institucionais.

## 11. Resultados das auditorias B.2.1 e B.4
### Corpora
9/9 testes; 20.305 IDs únicos, 18 vídeos; campos críticos sem falhas; datas de publicação com fuso explícito. Hashes das fontes na ordem novembro/2024, maio/2026, outubro/2026: `7ccad2a2e5652c39c62cfff346f3b24a06c3b26fdefde9386140e1f674e4214c`, `3468b311be88a7269b7d503cc2a3b0166e0e5b3e19ae43b6b8bb1c751fad2143`, `8e451271ecdfd33de5aadece1cedd521a3b3924a5927a92aa3a9d3ae8cb170ab`.

| Indicador diagnóstico | Nov/24 | Mai/26 | Out/26 |
|---|---:|---:|---:|
| Tokens | 355377 | 113723 | 48813 |
| Vocabulário | 18076 | 9823 | 6712 |
| Mediana tokens | 18 | 7 | 13 |
| Sem tokens | 157 | 217 | 25 |
| Até 5 tokens (%) | 14,77 | 43,41 | 19,92 |
| Chaves distintas por janela | 11243 | 5350 | 2155 |
| Membros de grupos repetidos | 303 | 1505 | 33 |
| Maior grupo repetido | 20 | 521 | 4 |

Vocabulário global 22.703; min_df=5 mantém 5.511 termos e 19.788 comentários representáveis (sem stopwords removidas); min_df=20 mantém 2.032 termos. 399 comentários sem tokens diagnósticos, não vazios. 18.656 chaves textuais globais; 88 compartilhadas entre janelas, envolvendo 509 comentários. 3.724 termos comuns às três janelas (min_df local 1), 997 com min_df local 5. Não confundir interseção de vocabulários com similaridade. Menor vídeo: 66 comentários. Não inferir coordenação a partir de repetição.

### Anotações
Inventário: 70 arquivos, 35 Excel/35 CSV, 136 abas, zero falhas. Auditoria relacional: 40/40 testes, 360 IDs distintos, 358 textos idênticos, dois equivalentes por espaços/quebras, zero divergências substantivas, vídeo/canal ou pares órfãos. 456 pares preenchidos; 360 posicionamentos e 359 enquadramentos preenchidos. 82 comentários têm múltiplos pares; 175 têm múltiplos enquadramentos. **Pendência:** ID `[identificador individual reservado]`, outubro, enquadramento ausente (não imputar). Nenhuma violação de exclusividade ou repetição de enquadramentos. Uma chave repetida em cinco comentários A1, mesmo posicionamento e mesma amostra; manter juntos nas divisões. A2: 270 chaves distintas, inéditos sem equivalentes A1; 72 IDs compartilhados confirmados.

| Dimensão | Rótulos observados | >=20 comentários | Presentes em 3 janelas | >=5 por janela |
|---|---:|---:|---:|---:|
| Posicionamento | 5 | 3 | 4 | 3 |
| Enquadramento | 9 | 8 | 8 | 7 |
| Alvo | 11 | 8 | 11 | 5 |
| Sentimento | 4 | 2 | 3 | 2 |
| Par | 31 | 7 | 16 | 5 |

Posicionamento A1 provisório: 175 sem posicionamento identificável, 118 favorável, 58 contrário, 5 condicional, 4 ambivalente. Sentimentos por par: 309 negativo, 121 positivo, 19 neutro, 7 não avaliável. Enquadramentos por comentário: político e ideológico 127, emprego e organização do trabalho 98, econômico 97, formulação e viabilidade 85, qualidade da informação e do debate 60, direitos e exploração do trabalho 58, saúde/bem-estar/tempo 41, não identificável 21, religioso 5. Categorias raras não excluídas automaticamente. Nenhum impedimento estrutural identificado; verificação semântica completa dos resumos versus pares e revisão humana ainda não concluídas.

### Ambiente validado B.4
Windows 11 AMD64, Python 3.14.10, `.venv`. Compatibilidade 4/4; instalação 7/7; funcionalidade 19/19 sem avisos, 36,66 s em 21 textos sintéticos; documentação 7/7. Total 37/37. 72 pacotes preservados, seis adicionados: scipy 1.18.1, scikit-learn 1.9.1, joblib 1.6.0, threadpoolctl 3.8.0, cloudpickle 3.1.3, narwhals 2.29.0. pip check sem conflitos. NMF/LDA, classificadores tradicionais, multirrótulo, validação agrupada e persistência operacionais em teste sintético; não demonstram desempenho científico ou escala real.

| Arquivo produzido localmente | SHA-256 informado |
|---|---|
| requirements.txt | a9a11d0761e9094cc2794281ae29ac4e4ac26987989f28d20b8b5715253b0c47 |
| requirements-lock.txt | 27c2c6705fb5b69580f7dfb35577182cfe51cf006649b491ddb8d308483cb2d8 |
| documentacao/infraestrutura/auditoria_testes_funcionais.csv | 4a7ec5e81a6cb49afc87d8c74a6d72ddf95a661a016c8c3026a3f33b5411f9d0 |
| documentacao/infraestrutura/registro_instalacao_dependencias.csv | 5819d955dc275b1ccd0c7f39b5eb04ced9a631a618f34a86689a13de379431d8 |
| documentacao/infraestrutura/manifesto_ambiente_computacional.json | e0e01cf9378ac0ca69fccf59355de4d5a04b071f6a69ac9b5b3ec2f1852daa14 |

### Decisões pendentes
A e B encerradas. C/D: esquema final, equivalência semântica de metadados, integração persistente e pré-processamento. F: revisão de maio/outubro, A2, conciliação, folds, eventual teste reservado, configurações e critérios quantitativos por tarefa. E7: infraestrutura/custos. GitHub: excluir credenciais e .venv; verificar condições de redistribuição e privacidade dos dados antes da publicação. Não assumir que referências de caminhos históricos ainda não conferidos são definitivas.

## 12. Continuidade operacional
Próxima ação: salvar notebook 14 com registros finais, criar `15_integracao_preparacao_corpora.ipynb` no ambiente validado, executar C (integração) e D (preparação textual). Começar pela leitura conservadora das três fontes e conferência de hashes/esquemas; persistir corpus unificado somente depois de validar. Uma célula por vez; interpretar saída real antes de avançar. Não repetir auditorias já concluídas, salvo controles de integridade nas novas transformações. Não aguardar A2 para módulos independentes. Meta de consolidação computacional 03/12; reservar 04–07/12 para entrega.

Fontes internas: versão 1.0 deste documento, decisões B.1–B.3, saídas B.2.1.1–B.2.1.2c e B.4.1–B.4.4 fornecidas em conversa. Caminhos e hashes locais são relatados pelo pesquisador, não verificados diretamente neste ambiente. Registro não substitui fundamentação bibliográfica nem comprova execução dos experimentos reais.
