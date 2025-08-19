import pandas as pd
from etl.extract import lendo_arquivo, ler_csv, ler_excel
import pytest
from pathlib import Path


def teste_ler_arquivos_inexistentes():
    with pytest.raises(FileNotFoundError):
        lendo_arquivo("aquivo_inexistente.csv")

def teste_ler_dados_outros_formatos(tmp_path):
    #tmp_path é um recurso do pytest que cria uma pasta temporária de teste
    arquivo = tmp_path / "test.txt"
    arquivo.write_text("conteudo para verificar")
    with pytest.raises(ValueError):
        lendo_arquivo(arquivo)


def teste_lendo_csv(tmp_path):
    arquivo = tmp_path / "teste.csv"
    arquivo.write_text("nome, idade\nSamyle, 24\nThamyle,22")
    dados = ler_csv(arquivo)

    assert isinstance(dados, pd.DataFrame)
    assert dados.shape == (2,2)

def teste_lendo_excel(tmp_path):
    arquivo = tmp_path / "teste.xlsx"
    dados = pd.DataFrame({"nome": ["Samyle", "Thamyle"], "idade": [24, 22]})
    dados.to_excel(arquivo, index=False)
    resultado = ler_excel(arquivo)

    assert isinstance(resultado, pd.DataFrame)
    assert resultado.shape == (2,2)
    assert "nome" in resultado.columns