"""
Carregamento do corpus preparado do projeto UTFPR.

Produzido no notebook 15 — Etapa D.5.

Preserva os textos originais, restaura os tipos de dados
e permite verificar a integridade do arquivo por SHA-256.

Não depende de variáveis mantidas em outro notebook.
"""

from pathlib import Path
import hashlib
import csv
import pandas as pd


COLUNAS_TEXTUAIS = [
    "janela",
    "video_id",
    "canal",
    "comentario_id",
    "texto_original",
    "arquivo_origem",
    "arquivo_corpus",
    "texto_conservador",
    "chave_textual",
    "hash_textual",
    "texto_lexical",
]

COLUNAS_TEMPORAIS = [
    "publicado_em_utc",
    "atualizado_em_utc",
]

COLUNAS_INTEIRAS = [
    "curtidas",
    "respostas",
    "pagina",
]

COLUNAS_ESPERADAS = [
    "janela",
    "video_id",
    "canal",
    "comentario_id",
    "texto_original",
    "publicado_em_utc",
    "atualizado_em_utc",
    "curtidas",
    "respostas",
    "arquivo_origem",
    "pagina",
    "arquivo_corpus",
    "texto_conservador",
    "chave_textual",
    "hash_textual",
    "texto_lexical",
]


def calcular_sha256(caminho):
    """Calcula o SHA-256 do arquivo informado."""

    caminho = Path(caminho)

    sha256 = hashlib.sha256()

    with caminho.open("rb") as arquivo:

        for bloco in iter(
            lambda: arquivo.read(1024 * 1024),
            b"",
        ):
            sha256.update(bloco)

    return sha256.hexdigest()


def carregar_corpus_preparado(
    caminho,
    sha256_esperado=None,
):
    """
    Carrega o corpus preparado, recuperando seus tipos.

    Parâmetros
    ----------
    caminho : str ou Path
        Caminho do corpus preparado em formato CSV.

    sha256_esperado : str, opcional
        Hash registrado no manifesto de rastreabilidade.

    Retorno
    -------
    pandas.DataFrame
        Corpus preparado com os tipos restaurados.
    """

    caminho = Path(caminho)

    if not caminho.is_file():

        raise FileNotFoundError(caminho)

    if sha256_esperado is not None:

        if calcular_sha256(caminho) != sha256_esperado:

            raise ValueError(
                "Hash divergente no corpus preparado."
            )

    with caminho.open(
        mode="r",
        encoding="utf-8-sig",
        newline="",
    ) as arquivo:

        df = pd.read_csv(
            arquivo,
            sep=",",
            dtype=str,
            keep_default_na=False,
            engine="python",
            quoting=csv.QUOTE_ALL,
            doublequote=True,
        )

    if list(df.columns) != COLUNAS_ESPERADAS:

        raise ValueError(
            "Esquema inesperado no corpus preparado."
        )

    # Restaurar somente as ausências estruturais previstas.
    for coluna in ["arquivo_origem", "pagina"]:

        df[coluna] = df[coluna].replace("", pd.NA)

    for coluna in COLUNAS_TEXTUAIS:

        df[coluna] = df[coluna].astype("string")

    for coluna in COLUNAS_TEMPORAIS:

        df[coluna] = pd.to_datetime(
            df[coluna],
            format="ISO8601",
            utc=True,
            errors="raise",
        )

    for coluna in COLUNAS_INTEIRAS:

        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="raise",
        ).astype("Int64")

    if df.shape != (20305, 16):

        raise ValueError(
            "Dimensões inesperadas no corpus preparado."
        )

    if (
        not df["comentario_id"].is_unique
        or not df["comentario_id"].notna().all()
        or not df["comentario_id"].str.strip().ne("").all()
    ):

        raise ValueError(
            "Identificadores ausentes ou duplicados."
        )

    campos_derivados = [
        "texto_conservador",
        "chave_textual",
        "hash_textual",
        "texto_lexical",
    ]

    if not df[campos_derivados].notna().all().all():

        raise ValueError(
            "Representações textuais ausentes."
        )

    if not df["hash_textual"].str.fullmatch(
        r"[0-9a-f]{64}"
    ).all():

        raise ValueError(
            "Hashes textuais inválidos."
        )

    return df
