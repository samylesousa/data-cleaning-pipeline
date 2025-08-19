from etl.pipeline import rotina_geral

if __name__ == "__main__":
    rotina_geral("data/input.csv", "data/output.json", "data/output.db")