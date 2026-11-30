"""Baixa só pesos, configuração e tokenizador dos rerankers, em versões travadas (~2,7 GB).

Uso: python -m vaultpay_copilot.evaluation.download_rerankers
O download vem do Hugging Face; depois disso o `compare_rerankers` roda sem rede.
"""

from vaultpay_copilot.evaluation.compare_rerankers import RERANKERS

# Sem .py (nada de código do autor) e sem pytorch_model.bin nem openvino (pesos repetidos).
ALLOW = ["*.json", "model.safetensors", "*.model", "*.txt", "tokenizer*"]


def main() -> None:
    from huggingface_hub import snapshot_download

    for repo, revision in RERANKERS.values():
        path = snapshot_download(repo, revision=revision, allow_patterns=ALLOW)
        print(repo, "->", path)


if __name__ == "__main__":
    main()
