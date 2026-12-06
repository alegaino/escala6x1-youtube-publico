"""Carregamento da base supervisionada do notebook 18."""

from pathlib import Path
import hashlib
import json
import pickle


def calcular_sha256(caminho):

    digest = hashlib.sha256()

    with Path(caminho).open("rb") as arquivo:
        for bloco in iter(
            lambda: arquivo.read(1024 * 1024), b""
        ):
            digest.update(bloco)

    return digest.hexdigest()


def verificar_integridade(diretorio=None):

    raiz = (
        Path(diretorio).resolve()
        if diretorio is not None
        else Path(__file__).resolve().parent
    )

    manifesto = json.loads(
        (raiz / "manifesto.json").read_text(
            encoding="utf-8"
        )
    )

    for registro in manifesto["artefatos"]:

        caminho = (
            raiz / registro["arquivo"]
        ).resolve()

        if not caminho.is_relative_to(raiz):
            raise RuntimeError(
                "Caminho inválido no manifesto."
            )

        if not caminho.is_file():
            raise FileNotFoundError(caminho)

        if caminho.stat().st_size != registro["bytes"]:
            raise RuntimeError(
                f"Tamanho divergente: {caminho}"
            )

        if calcular_sha256(caminho) != registro["sha256"]:
            raise RuntimeError(
                f"Hash divergente: {caminho}"
            )

    return manifesto


def carregar_base_supervisionada(diretorio=None):

    # Utilizar exclusivamente com artefatos confiáveis
    # produzidos pelo próprio pipeline.

    raiz = (
        Path(diretorio).resolve()
        if diretorio is not None
        else Path(__file__).resolve().parent
    )

    verificar_integridade(raiz)

    with (
        raiz / "base_supervisionada.pkl"
    ).open("rb") as arquivo:

        return pickle.load(arquivo)


def carregar_arquivo_metodologico(diretorio=None):

    raiz = (
        Path(diretorio).resolve()
        if diretorio is not None
        else Path(__file__).resolve().parent
    )

    verificar_integridade(raiz)

    with (
        raiz / "arquivo_metodologico.pkl"
    ).open("rb") as arquivo:

        return pickle.load(arquivo)
