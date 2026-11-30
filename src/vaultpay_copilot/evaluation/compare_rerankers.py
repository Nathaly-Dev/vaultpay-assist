"""Compara rerankers nas 100 perguntas da v2, sem o modelo de linguagem (ADR 0005).

Um reranker é um segundo modelo que dá nota a cada par (pergunta, trecho). Para a similaridade de
hoje e para cada reranker, mede:
- separação entre perguntas com e sem base (AUC: chance de uma pergunta com base ter nota maior
  que uma sem base; 0,5 = moeda, 1,0 = separa perfeitamente);
- trava simulada: quantos erros "respondeu sem base" da linha de base seriam barrados e quantas
  respostas certas seriam perdidas, em três cortes;
- se o artigo principal fica entre os 4 primeiros;
- tempo por pergunta (20 trechos), mediana depois de aquecer.

Os pesos vêm de `download_rerankers` (versões travadas) e rodam offline. Uso:
    python -m vaultpay_copilot.evaluation.download_rerankers     # uma vez, ~2,7 GB
    python -m vaultpay_copilot.evaluation.compare_rerankers      # ~15 min, sem GPU
Resultado: data/eval/results/AAAA-MM-DD-rerankers-perguntas-v2.json
"""

import json
import os
import statistics
import time
from datetime import date
from pathlib import Path

from vaultpay_copilot.evaluation.run_eval import DEFAULT_CASES, RESULTS_DIR, load_cases
from vaultpay_copilot.rag.retriever import MAX_K, chunk_source

# (repositório no Hugging Face, versão travada)
RERANKERS = {
    "mmarco-MiniLM": (
        "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1",
        "1427fd652930e4ba29e8149678df786c240d8825",
    ),
    "bge-m3": ("BAAI/bge-reranker-v2-m3", "953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e"),
}
TOP = 4  # trechos que vão ao modelo de linguagem
CUT_PERCENTILES = (10, 20, 30)
BASELINE = RESULTS_DIR / "2026-11-13-qwen3-4b-instruct-answer-v1-hibrida-rrf-perguntas-v2.json"


def auc(pos: list[float], neg: list[float]) -> float:
    """Chance de uma nota de `pos` ser maior que uma de `neg` (empate vale meio)."""
    pairs = [(p > n) + 0.5 * (p == n) for p in pos for n in neg]
    return sum(pairs) / len(pairs)


def simulated_gates(
    scores: dict[str, float], with_ids: list[str], errors: set[str], right: set[str]
) -> list[dict]:
    """Com a nota mínima em um percentil das perguntas com base: o que barra e o que perde."""
    pos = sorted(scores[i] for i in with_ids)
    gates = []
    for pct in CUT_PERCENTILES:
        cut = pos[len(pos) * pct // 100]
        gates.append(
            {
                "corte": round(cut, 4),
                "erros_barrados": sum(scores[i] < cut for i in errors),
                "certas_perdidas": sum(scores[i] < cut for i in right),
            }
        )
    return gates


def main() -> None:
    os.environ["HF_HUB_OFFLINE"] = "1"  # pesos já baixados; nada de rede

    import psycopg
    from pgvector.psycopg import register_vector
    from sentence_transformers import CrossEncoder

    from vaultpay_copilot.config import Settings
    from vaultpay_copilot.ingestion.embedder import QueryEmbedder
    from vaultpay_copilot.rag.pii import mask_pii
    from vaultpay_copilot.rag.retriever import search

    cases = load_cases(DEFAULT_CASES)
    base = {c["id"]: c for c in json.loads(BASELINE.read_text(encoding="utf-8"))["casos"]}
    errors = {i for i, c in base.items() if not c["has_answer"] and c["outcome"] == "answered"}
    right = {
        i
        for i, c in base.items()
        if c["has_answer"] and c["outcome"] == "answered" and c["decision_ok"]
    }

    embed = QueryEmbedder()
    candidates = {}
    with psycopg.connect(Settings.from_env().conninfo()) as conn:
        register_vector(conn)
        for case in cases:
            masked = mask_pii(case.question).text
            candidates[case.id] = (
                masked,
                search(conn, masked, embed(masked), embed.model_name, k=MAX_K),
            )

    # Hoje: a trava 1 olha a maior similaridade entre os 4 trechos que vão ao modelo.
    scores = {
        "similaridade (hoje)": {
            i: max(c.similarity for c in ch[:TOP]) for i, (_, ch) in candidates.items()
        }
    }
    top4 = {
        "similaridade (hoje)": {
            i: [chunk_source(c) for c in ch[:TOP]] for i, (_, ch) in candidates.items()
        }
    }
    latency: dict[str, float] = {}

    for name, (repo, revision) in RERANKERS.items():
        model = CrossEncoder(repo, revision=revision, max_length=512)
        model.predict([("aquecimento", "texto")])
        scores[name], top4[name], times = {}, {}, []
        for qid, (masked, chunks) in candidates.items():
            start = time.perf_counter()
            s = model.predict([(masked, c.content) for c in chunks])
            times.append(time.perf_counter() - start)
            ranked = sorted(zip(s, chunks, strict=True), key=lambda x: -x[0])
            scores[name][qid] = float(ranked[0][0])
            top4[name][qid] = [chunk_source(c) for _, c in ranked[:TOP]]
        latency[name] = statistics.median(times) * 1000

    with_ids = [c.id for c in cases if c.has_answer]
    without_ids = [c.id for c in cases if not c.has_answer]
    principal = {c.id: c.expected_sources[0] for c in cases if c.has_answer}
    report = {}
    for name, sc in scores.items():
        hit = sum(principal[i] in top4[name][i] for i in with_ids)
        report[name] = {
            "auc": round(auc([sc[i] for i in with_ids], [sc[i] for i in without_ids]), 3),
            "artigo_principal_no_top4": f"{hit}/{len(with_ids)}",
            "trava_simulada": simulated_gates(sc, with_ids, errors, right),
            "latencia_mediana_ms": round(latency.get(name, 0)),
        }

    print(f"erros da linha de base: {len(errors)} | respostas certas: {len(right)}")
    print(json.dumps(report, ensure_ascii=False, indent=1))
    out: Path = RESULTS_DIR / f"{date.today()}-rerankers-perguntas-v2.json"
    out.write_text(
        json.dumps(
            {
                "conjunto": DEFAULT_CASES.name,
                "rerankers": {n: {"repo": r, "revisao": v} for n, (r, v) in RERANKERS.items()},
                "linha_de_base": BASELINE.name,
                "relatorio": report,
                "notas": scores,
                "top4": top4,
            },
            ensure_ascii=False,
            indent=1,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"resultado: {out.relative_to(RESULTS_DIR.parents[2])}")


if __name__ == "__main__":
    main()
