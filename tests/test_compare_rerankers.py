import os
import subprocess
import sys
from pathlib import Path

import vaultpay_copilot
from vaultpay_copilot.evaluation.compare_rerankers import RERANKERS, auc, simulated_gates


def test_auc_separa_perfeitamente():
    assert auc([5.0, 6.0], [1.0, 2.0]) == 1.0


def test_auc_invertido_e_zero():
    assert auc([1.0, 2.0], [5.0, 6.0]) == 0.0


def test_auc_empate_vale_meio():
    assert auc([3.0], [3.0]) == 0.5


def test_trava_simulada_conta_barrados_e_perdidas_em_cada_corte():
    # 10 perguntas com base (notas 1 a 10); o erro "x" tem nota baixa e o "y", alta.
    with_ids = list("abcdefghij")
    scores = {i: float(n) for n, i in enumerate(with_ids, start=1)}
    # "z" tem nota igual ao primeiro corte: nota igual ao corte NÃO é barrada (é "menor que").
    scores |= {"x": 0.5, "y": 9.5, "z": 2.0}

    gates = simulated_gates(scores, with_ids, errors={"x", "y", "z"}, right={"a", "b", "c"})

    # Cortes nos percentis 10, 20 e 30: notas 2, 3 e 4.
    assert [g["corte"] for g in gates] == [2.0, 3.0, 4.0]
    assert [g["erros_barrados"] for g in gates] == [1, 2, 2]  # "x" sempre; "z" só depois
    assert [g["certas_perdidas"] for g in gates] == [1, 2, 3]


def test_versoes_dos_rerankers_estao_travadas():
    # Versão travada = hash de commit inteiro, não "main": o experimento tem de repetir igual.
    for repo, revision in RERANKERS.values():
        assert "/" in repo
        assert len(revision) == 40
        int(revision, 16)


def test_importar_o_modulo_nao_puxa_o_pytorch():
    # Num processo limpo: o CI não instala PyTorch, então só o main pode importá-lo.
    code = (
        "import sys; import vaultpay_copilot.evaluation.compare_rerankers; "
        "assert 'sentence_transformers' not in sys.modules and 'torch' not in sys.modules"
    )
    src = str(Path(vaultpay_copilot.__file__).parents[1])
    env = {**os.environ, "PYTHONPATH": src}
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env)
    assert result.returncode == 0, result.stderr
