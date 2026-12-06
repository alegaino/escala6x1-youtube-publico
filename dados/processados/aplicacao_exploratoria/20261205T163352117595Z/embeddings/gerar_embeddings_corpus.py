
import os
import sys
import json
import hashlib
import time
from pathlib import Path

# Preservação do ambiente local e do cache existente.
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["OMP_NUM_THREADS"] = "4"
os.environ["MKL_NUM_THREADS"] = "4"

import numpy as np
import torch
import transformers
import sentence_transformers

from sentence_transformers import SentenceTransformer


def sha256_arquivo(caminho):

    sha = hashlib.sha256()

    with caminho.open("rb") as arquivo:

        for bloco in iter(
            lambda: arquivo.read(1024 * 1024),
            b"",
        ):
            sha.update(bloco)

    return sha.hexdigest()


def salvar_json_atomico(objeto, caminho):

    temporario = caminho.with_suffix(".tmp")

    temporario.write_text(
        json.dumps(
            objeto,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    temporario.replace(caminho)


config = json.loads(
    Path(sys.argv[1]).read_text(encoding="utf-8")
)

entrada = Path(config["entrada"])

if sha256_arquivo(entrada) != config["sha256_entrada"]:
    raise RuntimeError("Hash da entrada divergente.")

registros = json.loads(
    entrada.read_text(encoding="utf-8")
)

diretorio = Path(config["diretorio_blocos"])

torch.set_num_threads(config["threads"])
torch.set_num_interop_threads(1)

print("=" * 70, flush=True)
print("SUBPROCESSO SEMÂNTICO INICIADO", flush=True)
print("=" * 70, flush=True)

print("Python:", sys.version.split()[0], flush=True)
print("Torch:", torch.__version__, flush=True)
print("Transformers:", transformers.__version__, flush=True)
print(
    "Sentence Transformers:",
    sentence_transformers.__version__,
    flush=True,
)
print("NumPy:", np.__version__, flush=True)
print("Threads:", torch.get_num_threads(), flush=True)

if torch.__version__ != "2.15.0+cpu":
    raise RuntimeError("Versão do PyTorch divergente.")

if transformers.__version__ != "5.26.0":
    raise RuntimeError("Versão Transformers divergente.")

if sentence_transformers.__version__ != "6.3.0":
    raise RuntimeError(
        "Versão Sentence Transformers divergente."
    )

if len(registros) != config["n_textos_novos"]:
    raise RuntimeError("Quantidade de entradas divergente.")


def caminhos_bloco(indice):

    nome = f"bloco_{indice:03d}"

    return (
        diretorio / f"{nome}.npy",
        diretorio / f"{nome}.json",
    )


def bloco_valido(indice, lote):

    arquivo_npy, arquivo_json = caminhos_bloco(indice)

    if not arquivo_npy.exists() or not arquivo_json.exists():
        return False

    try:

        meta = json.loads(
            arquivo_json.read_text(encoding="utf-8")
        )

        hashes = [
            item["sha256_texto"]
            for item in lote
        ]

        if meta["sha256_textos"] != hashes:
            return False

        if meta["sha256_entrada"] != config["sha256_entrada"]:
            return False

        if meta["revisao"] != config["revisao"]:
            return False

        if meta["modelo"] != config["modelo"]:
            return False

        if meta["sha256_matriz"] != sha256_arquivo(
            arquivo_npy
        ):
            return False

        matriz = np.load(
            arquivo_npy,
            allow_pickle=False,
        )

        return (
            matriz.shape
            == (len(lote), config["dimensao"])
            and matriz.dtype == np.float32
            and np.isfinite(matriz).all()
            and np.allclose(
                np.linalg.norm(matriz, axis=1),
                1.0,
                atol=1e-6,
                rtol=0,
            )
        )

    except Exception:
        return False


modelo = None

inicio_total = time.perf_counter()

n_processados = 0
n_reutilizados = 0

for indice in range(1, config["n_blocos"] + 1):

    inicio = (indice - 1) * config["tamanho_bloco"]

    fim = min(
        inicio + config["tamanho_bloco"],
        len(registros),
    )

    lote = registros[inicio:fim]

    if bloco_valido(indice, lote):

        n_reutilizados += len(lote)
        n_processados += len(lote)

        print(
            f"[RECUPERADO] Bloco {indice}/"
            f"{config['n_blocos']} | "
            f"{n_processados}/{len(registros)} textos",
            flush=True,
        )

        continue

    if modelo is None:

        print(
            "Carregando MiniLM do cache local...",
            flush=True,
        )

        modelo = SentenceTransformer(
            config["modelo"],
            revision=config["revisao"],
            device="cpu",
            local_files_only=True,
        )

        modelo.max_seq_length = config["max_seq_length"]

        modelo.eval()

        for parametro in modelo.parameters():
            parametro.requires_grad_(False)

        if (
            modelo.get_sentence_embedding_dimension()
            != config["dimensao"]
        ):
            raise RuntimeError("Dimensão semântica divergente.")

        print("[OK] Modelo semântico carregado.", flush=True)

    inicio_bloco = time.perf_counter()

    textos = [
        item["texto"]
        for item in lote
    ]

    hashes = [
        item["sha256_texto"]
        for item in lote
    ]

    for texto, sha in zip(textos, hashes):

        if hashlib.sha256(
            texto.encode("utf-8")
        ).hexdigest() != sha:

            raise RuntimeError("Hash textual divergente.")

    print(
        f"[PROCESSANDO] Bloco {indice}/"
        f"{config['n_blocos']} | "
        f"{len(textos)} textos",
        flush=True,
    )

    with torch.inference_mode():

        matriz = modelo.encode(
            textos,
            batch_size=config["batch_size"],
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
            device="cpu",
        )

    matriz = np.asarray(
        matriz,
        dtype=np.float32,
    )

    if matriz.shape != (
        len(textos),
        config["dimensao"],
    ):
        raise RuntimeError("Dimensão do bloco divergente.")

    if not np.isfinite(matriz).all():
        raise RuntimeError("Valores não finitos no bloco.")

    if not np.allclose(
        np.linalg.norm(matriz, axis=1),
        1.0,
        atol=1e-6,
        rtol=0,
    ):
        raise RuntimeError("Normalização L2 divergente.")

    arquivo_npy, arquivo_json = caminhos_bloco(indice)

    temporario = arquivo_npy.with_suffix(".tmp")

    with temporario.open("wb") as arquivo:

        np.save(
            arquivo,
            matriz,
            allow_pickle=False,
        )

    temporario.replace(arquivo_npy)

    tempo_bloco = time.perf_counter() - inicio_bloco

    metadados = {
        "bloco": indice,
        "inicio": inicio,
        "fim": fim,
        "n_textos": len(textos),
        "shape": list(matriz.shape),
        "dtype": str(matriz.dtype),
        "modelo": config["modelo"],
        "revisao": config["revisao"],
        "sha256_entrada": config["sha256_entrada"],
        "sha256_textos": hashes,
        "sha256_matriz": sha256_arquivo(arquivo_npy),
        "tempo_segundos": tempo_bloco,
    }

    salvar_json_atomico(
        metadados,
        arquivo_json,
    )

    if not bloco_valido(indice, lote):
        raise RuntimeError("Falha na releitura do bloco.")

    n_processados += len(lote)

    percentual = 100 * n_processados / len(registros)

    print(
        f"[OK] Bloco {indice}/{config['n_blocos']} | "
        f"{n_processados}/{len(registros)} textos | "
        f"{percentual:.2f}% | "
        f"{tempo_bloco:.1f} segundos",
        flush=True,
    )

print("=" * 70, flush=True)
print("PROCESSAMENTO SEMÂNTICO CONCLUÍDO", flush=True)
print("Textos reconciliados:", n_processados, flush=True)
print("Textos recuperados de blocos:", n_reutilizados, flush=True)
print(
    "Tempo total:",
    round(time.perf_counter() - inicio_total, 2),
    "segundos",
    flush=True,
)
print("=" * 70, flush=True)

if n_processados != len(registros):
    raise RuntimeError("Processamento incompleto.")
