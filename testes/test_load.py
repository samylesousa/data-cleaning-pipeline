import pandas as pd
import json
import sqlite3
from etl.load import salvar_em_json, salvar_em_sqlite

def teste_salvar_json(tmp_path):
    dados = pd.DataFrame({"nome": ["Samyle", "Thamyle"], "idade": [24, 22]})
    arquivo = tmp_path / "saida.json"
    salvar_em_json(dados, arquivo)

    assert arquivo.exists()
    with open(arquivo, "r") as a:
        dados_json = json.load(a)
    assert dados_json[0]["nome"] == "Samyle"

def teste_salvar_sqlite(tmp_path):
    dados = pd.DataFrame({"nome": ["Samyle", "Thamyle"], "idade": [24, 22]})
    banco_arquivo = tmp_path / "saida.db"
    salvar_em_sqlite(dados, banco_arquivo, "pessoas")

    conn = sqlite3.connect(banco_arquivo)
    cursor = conn.cursor()
    cursor.execute("SELECT nome, idade FROM pessoas")
    rows = cursor.fetchall()
    conn.close()

    assert ("Samyle, 24") in rows
    assert len(rows) == 2