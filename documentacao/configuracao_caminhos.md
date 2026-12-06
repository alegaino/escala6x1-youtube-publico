# Configuracao de caminhos externos

Determinadas etapas historicas dependem de
arquivos externos ao repositorio, nao incluidos
na distribuicao publica.

As variaveis devem ser configuradas no ambiente
do processo antes da execucao dos notebooks.

| Notebook | Celula original | Variavel |
|---|---:|---|
| 07_inventario_corpora_2026.ipynb | 12 | `ESCALA6X1_NB07_CELL012_EXT01` |
| 12_auditoria_cobertura_videos.ipynb | 19 | `ESCALA6X1_NB12_CELL019_EXT01` |
| 12_auditoria_cobertura_videos.ipynb | 20 | `ESCALA6X1_NB12_CELL020_EXT01` |
| 12_auditoria_cobertura_videos.ipynb | 21 | `ESCALA6X1_NB12_CELL021_EXT01` |
| 12_auditoria_cobertura_videos.ipynb | 23 | `ESCALA6X1_NB12_CELL023_EXT01` |
| 12_auditoria_cobertura_videos.ipynb | 24 | `ESCALA6X1_NB12_CELL024_EXT01` |

A numeracao das celulas refere-se aos notebooks
originais, antes da insercao da celula auxiliar.

A ausencia dos arquivos externos, dos corpora
originais e dos checkpoints limita a reproducao
integral dos experimentos.

A adequacao de caminhos foi validada
sintaticamente, mas nao mediante reexecucao
integral dos notebooks.
