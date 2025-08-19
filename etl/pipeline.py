from etl.extract import ler_csv
from etl.transform import limpando_dados, normalizando_dados
from etl.load import salvar_em_json, salvar_em_sqlite


def rotina_geral(arquivo: str, json_saida: str, banco_saida: str):
    dados = ler_csv(arquivo)
    dados = limpando_dados(dados)
    dados = normalizando_dados(dados)
    salvar_em_json(dados, json_saida)
    salvar_em_sqlite(dados, banco_saida, "dados_limpos")