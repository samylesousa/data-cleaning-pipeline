import pandas as pd

def limpando_dados(dados: pd.DataFrame) -> pd.DataFrame:
    """Limpeza básica dos dados"""


    dados = dados.drop_duplicates()
    dados = dados.fillna("N/A")

    dados.columns = [
        coluna.strip().lower().replace(" ", "_") for coluna in dados.columns
    ]

    return dados

def normalizando_dados(dados: pd.DataFrame) -> pd.DataFrame:
    """Normalização de todos os dados"""

    for coluna in dados.select_dtypes(include="object").columns:
        dados[coluna] = dados[coluna].str.strip().str.lower()
    return dados