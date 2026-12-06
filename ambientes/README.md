# Ambientes computacionais

## Configuração original

- Sistema operacional: Windows.
- Versão Python: 3.14.10.
- Ambiente original: 78 pacotes registrados.
- Ambiente semântico: 49 pacotes registrados.

## Inventários de dependências

- [Ambiente original](requirements_original.txt)
- [Ambiente semântico](requirements_semantico.txt)

Os arquivos documentam os pacotes e versões
observados durante a preparação da publicação.

Não foram realizados testes de instalação a partir
desses inventários em ambientes independentes.

## Ambiente semântico

O experimento semântico utilizou o modelo
`paraphrase-multilingual-MiniLM-L12-v2`,
com representações de 384 dimensões,
sem ajuste fino.

O ambiente utilizou uma distribuição de PyTorch
para CPU. A obtenção dessa distribuição pode
exigir um índice de pacotes específico.

O modelo pré-treinado e seus arquivos de cache
não integram o repositório.

## Orientações

Recomenda-se criar ambientes virtuais separados,
consultar a compatibilidade das versões e
instalar as dependências pertinentes ao módulo
que se pretende investigar.

Os inventários não devem ser interpretados como
scripts de instalação integral previamente testados.

A execução dos notebooks também depende dos
dados e artefatos experimentais mencionados
em suas respectivas etapas.
