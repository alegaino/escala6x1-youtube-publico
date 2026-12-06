
import sys
import json
import time
import hashlib

from pathlib import Path
from datetime import datetime, timezone

import numpy as np
import torch
import transformers
import sentence_transformers

from sentence_transformers import SentenceTransformer
from huggingface_hub import HfApi

inicio = time.perf_counter()

arquivo_entrada = Path(sys.argv[1])
arquivo_saida = Path(sys.argv[2])
arquivo_metadados = Path(sys.argv[3])

dados = json.loads(
    arquivo_entrada.read_text(encoding="utf-8")
)

modelo_id = dados["modelo"]
registros = dados["registros"]

torch.set_num_threads(4)
torch.set_num_interop_threads(1)
torch.manual_seed(42)

np.random.seed(42)

assert torch.version.cuda is None

print("Dispositivo: CPU", flush=True)

# Recupera a revisão atual e carrega o modelo
# por seu identificador imutável de commit.
revisao = HfApi().model_info(modelo_id).sha

assert isinstance(revisao, str)
assert len(revisao) == 40

print(f"Modelo: {modelo_id}", flush=True)
print(f"Revisão: {revisao}", flush=True)

modelo = SentenceTransformer(
    modelo_id,
    revision=revisao,
    device="cpu",
    trust_remote_code=False
)

modelo.eval()

for parametro in modelo.parameters():
    parametro.requires_grad_(False)

assert not modelo.training

assert all(
    not parametro.requires_grad
    for parametro in modelo.parameters()
)

dimensao = modelo.get_sentence_embedding_dimension()

assert dimensao == 384

max_seq_length = int(modelo.max_seq_length)

print(f"Dimensão: {dimensao}", flush=True)

print(
    f"Comprimento máximo: {max_seq_length} tokens",
    flush=True
)

textos = [
    registro["texto"]
    for registro in registros
]

textos_distintos = list(dict.fromkeys(textos))

mapa_textos = {
    texto: indice
    for indice, texto in enumerate(textos_distintos)
}

indices_reconstrucao = np.asarray(
    [mapa_textos[texto] for texto in textos],
    dtype=np.int64
)

print(
    f"Textos distintos: {len(textos_distintos)}",
    flush=True
)

# Diagnóstico de truncamento.
# Não altera os textos de entrada.
tokenizador = modelo.tokenizer

comprimentos = []

for texto in textos:

    tokens = tokenizador(
        texto,
        add_special_tokens=True,
        truncation=False,
        verbose=False
    )["input_ids"]

    comprimentos.append(len(tokens))

comprimentos = np.asarray(
    comprimentos,
    dtype=np.int64
)

truncados = (
    comprimentos > max_seq_length
)

print(
    f"Comentários sujeitos a truncamento: "
    f"{int(truncados.sum())}",
    flush=True
)

# Codificação em lotes, com modelo congelado.
with torch.inference_mode():

    embeddings_distintos = modelo.encode(
        textos_distintos,
        batch_size=8,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

embeddings_distintos = np.asarray(
    embeddings_distintos,
    dtype=np.float32
)

embeddings = (
    embeddings_distintos[indices_reconstrucao]
)

assert embeddings.shape == (
    len(registros), dimensao
)

assert np.isfinite(embeddings).all()

normas = np.linalg.norm(
    embeddings,
    axis=1
)

assert np.allclose(
    normas,
    1.0,
    atol=1e-5,
    rtol=0
)

np.save(
    arquivo_saida,
    embeddings,
    allow_pickle=False
)

sha256_embeddings = hashlib.sha256(
    arquivo_saida.read_bytes()
).hexdigest()

sha256_entrada = hashlib.sha256(
    arquivo_entrada.read_bytes()
).hexdigest()

metadados = {
    "data_hora_utc": (
        datetime.now(timezone.utc).isoformat()
    ),
    "modelo": modelo_id,
    "revisao": revisao,
    "python": sys.version.split()[0],
    "torch": torch.__version__,
    "transformers": transformers.__version__,
    "sentence_transformers": (
        sentence_transformers.__version__
    ),
    "numpy": np.__version__,
    "dispositivo": "cpu",
    "threads": torch.get_num_threads(),
    "batch_size": 8,
    "dimensao": int(dimensao),
    "shape": list(embeddings.shape),
    "dtype": str(embeddings.dtype),
    "normalizacao": "L2",
    "modelo_congelado": True,
    "fine_tuning": False,
    "textos_total": len(textos),
    "textos_distintos": len(textos_distintos),
    "max_seq_length": max_seq_length,
    "tokens_min": int(comprimentos.min()),
    "tokens_mediana": float(
        np.median(comprimentos)
    ),
    "tokens_max": int(comprimentos.max()),
    "comentarios_truncados": int(truncados.sum()),
    "ids_com_truncamento": [
        registros[i]["unidade_id"]
        for i in np.flatnonzero(truncados)
    ],
    "norma_min": float(normas.min()),
    "norma_max": float(normas.max()),
    "sha256_entrada": sha256_entrada,
    "sha256_embeddings": sha256_embeddings,
    "unidades": [
        {
            "unidade_id": registro["unidade_id"],
            "sha256_texto": registro["sha256_texto"]
        }
        for registro in registros
    ],
    "tempo_segundos": (
        time.perf_counter() - inicio
    )
}

arquivo_metadados.write_text(
    json.dumps(
        metadados,
        ensure_ascii=False,
        indent=2
    ),
    encoding="utf-8"
)

print(
    f"Embeddings gerados: {embeddings.shape}",
    flush=True
)

print(
    f"Tempo: {metadados['tempo_segundos']:.2f} segundos",
    flush=True
)

print("[OK] Processamento semântico concluído.", flush=True)
