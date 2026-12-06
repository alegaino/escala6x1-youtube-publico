"""Representação lexical reutilizável do experimento E4."""

from pathlib import Path
import json
import re
import unicodedata
import joblib
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

_DIR = Path(__file__).resolve().parent

STOPWORDS_E4 = frozenset(
    (_DIR / 'stopwords_lexicais.txt')
    .read_text(encoding='utf-8').splitlines()
)

TERMOS_PROTEGIDOS_E4 = frozenset(
    (_DIR / 'termos_protegidos.txt')
    .read_text(encoding='utf-8').splitlines()
)

ESCALAS_COM_POR_E4 = frozenset(
['0x7', '12x36', '1x6', '1x7', '24x48', '24x72', '2x2', '2x5', '3x1', '3x3', '3x4', '4x1', '4x2', '4x3', '4x4', '5x1', '5x2', '5x3', '6x1', '6x2', '7x0', '7x1']
)

PADRAO_NOTACOES_X_E4 = re.compile('(?<![\\w])(\\d{1,3})\\s*[x×]\\s*(\\d{1,3})(?![\\w])', flags=34)
PADRAO_NOTACOES_POR_E4 = re.compile('(?<![\\w])(\\d{1,3})\\s+por\\s+(\\d{1,3})(?![\\w])', flags=34)
PADRAO_TOKENS_E4 = re.compile('\\d+(?:[.,]\\d+)+|[^\\W_]+', flags=32)
PADRAO_FRONTEIRAS_E4 = re.compile('[!?;…\\r\\n]+|(?<!\\d)\\.|\\.(?!\\d)', flags=32)

def normalizar_notacoes_e4(texto):
    """
    Reproduz a normalização refinada do Módulo I.
    """

    if not isinstance(texto, str):
        raise TypeError("A entrada deve ser uma string.")

    texto = unicodedata.normalize("NFC", texto)

    texto = PADRAO_NOTACOES_X_E4.sub(
        lambda m: f"{m.group(1)}x{m.group(2)}",
        texto
    )

    def substituir_por(ocorrencia):

        notacao = (
            f"{ocorrencia.group(1)}x"
            f"{ocorrencia.group(2)}"
        )

        if notacao in ESCALAS_COM_POR_E4:
            return notacao

        return ocorrencia.group()

    return PADRAO_NOTACOES_POR_E4.sub(
        substituir_por,
        texto
    )


def segmentar_tokens_e4(texto):
    """
    Preserva as fronteiras lexicais do Módulo I.
    Não remove stopwords nesta etapa.
    """

    texto_normalizado = (
        normalizar_notacoes_e4(texto).lower()
    )

    segmentos = PADRAO_FRONTEIRAS_E4.split(
        texto_normalizado
    )

    segmentos_tokens = []

    for segmento in segmentos:

        tokens = PADRAO_TOKENS_E4.findall(segmento)

        if tokens:
            segmentos_tokens.append(tokens)

    return segmentos_tokens


def construir_atributos_e4(segmentos):
    """
    Produz unigramas filtrados e bigramas informativos.
    Preserva a multiplicidade das ocorrências.
    """

    atributos = []

    for segmento in segmentos:

        # Unigramas filtrados.

        atributos.extend(
            token
            for token in segmento
            if token not in STOPWORDS_E4
        )

        # Bigramas construídos nas sequências originais.

        for primeiro, segundo in zip(
            segmento[:-1],
            segmento[1:]
        ):

            informativo = (
                primeiro not in STOPWORDS_E4
                or segundo not in STOPWORDS_E4
            )

            if informativo:

                atributos.append(
                    f"{primeiro} {segundo}"
                )

    return atributos


def analisador_lexical_e4(texto):
    """
    Interface do analisador lexical personalizado.
    """

    return construir_atributos_e4(
        segmentar_tokens_e4(texto)
    )


def analisador_precomputado_e4(atributos):
    """
    Entrega ao vetorizador os atributos previamente
    construídos, sem nova tokenização.
    """

    return atributos


def carregar_representacao():
    vocabulario = json.loads(
        (_DIR / 'vocabulario_vetorizador.json')
        .read_text(encoding='utf-8')
    )

    vetorizador = CountVectorizer(
        analyzer=analisador_lexical_e4,
        vocabulary=vocabulario,
        dtype=np.int32
    )

    tfidf = joblib.load(
        _DIR.parent / 'modelos' /
        'transformador_tfidf.joblib'
    )

    return vetorizador, tfidf

def transformar_textos(textos):
    vetorizador, tfidf = carregar_representacao()
    contagens = vetorizador.transform(textos).tocsr()
    pesos = tfidf.transform(contagens).tocsr()
    return contagens, pesos
