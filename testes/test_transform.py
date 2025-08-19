import pandas as pd
from etl.transform import limpando_dados, normalizando_dados


def teste_limpeza_dados():
    dados = pd.DataFrame({
        "Nome": ["Samyle", "Thamyle", "Pessoa 3", "Samyle"],
        "Idade": [24, 22, None, 24]
    })

    limpeza = limpando_dados(dados)
    assert limpeza.shape[0] == 2
    assert "idade" in limpeza.columns

def teste_normalizacao():
    dados = pd.DataFrame({"nome": ["Samyle      ", "THAMYLE"]})
    normalizados = normalizando_dados(dados)
    assert normalizados["nome"].tolist() == ["samyle", "thamyle"]