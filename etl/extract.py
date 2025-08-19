import pandas as pd

#módulo para auxiliar durante a manipulação de arquivos
from pathlib import Path  

def ler_csv(arquivo_path: str) -> pd.DataFrame:
    """Lê um arquivo CSV e retorna um DataFrame"""
    
    
    path = Path(arquivo_path)
    if not path.exists():
        raise FileNotFoundError(f"O arquivo não foi encontrado")
    return pd.read_csv(path)

def ler_excel(arquivo_path: str) -> pd.DataFrame:
    """Lê um arquivo Excel e retorna um DataFrame"""
    
    
    path = Path(arquivo_path)
    if not path.exists():
        raise FileNotFoundError(f"O arquivo não foi encontrado")
    return pd.read_excel(path)

def lendo_arquivo(arquivo_path: str) -> pd.DataFrame:
    """Verifica automaticamente qual é o tipo de arquivo"""


    extensao = Path(arquivo_path).suffix.lower()
    if extensao == ".csv":
        return ler_csv(arquivo_path)
    elif extensao in [".xlsx", ".xls"]:
        return ler_excel(arquivo_path)
    else:
        raise ValueError("Formato desconhecido. Apenas CSV e Excel são aceitos.")