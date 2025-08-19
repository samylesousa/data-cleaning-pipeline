import pandas as pd

#biblioteca para a manipulação de JSON
import json
from sqlalchemy import create_engine

def salvar_em_json(dados: pd.DataFrame, arquivo_path: str) -> None:
    """Salva o DataFrame em um JSON estruturado"""

    dados.to_json(arquivo_path, orient="records", indent=4)
    print(f"Dados salvos no JSON: {arquivo_path}")


def salvar_em_sqlite(dados: pd.DataFrame, banco_path: str, tabela: str) -> None:
    """Salva o DataFrame em banco SQLite"""

    
    engine = create_engine(f"sqlite:///{banco_path}")
    dados.to_sql(tabela, engine, if_exists="replace", index=False)
    print(f"Dados armazenados no banco de dados: {banco_path} na tabela: {tabela}")