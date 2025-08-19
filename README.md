# Projeto ETL (Extract, transform, load)

### Ideia básica do trabalho

- Ler, transformar e salvar dados.

### O que é ETL?
É um sigla referente ao processo de extrair, transformar e carregar. Sendo a forma tradicionalmente aceita para que organizações combinem dados de vários sistemas em um único banco de dados. Logo, costuma ser utilizado para armazenar dados legados ou agregar dados para análise de decisões de negócios.

[Fonte](https://cloud.google.com/learn/what-is-etl)


### Pipeline ETL
1. Extract -> Significa que o código vai ler os dados do arquivo CSV/Excel
2. Transform -> Significa limpar/normalizar os dados, ou seja tratar os dados nulos e as duplicatas.
3. Load -> Significa que os dados serão salvos em um local, seja em um arquivo JSON ou em um banco de dados.

## Estrutura do projeto

```
etl-project/
│── data/                 # arquivos csvs/excels
│   ├── titanic.csv
│   ├── titanic.xlsx
│── etl/                
│   ├── extract.py        # implementação da leitura
│   ├── transform.py      # implementação da limpeza
│   ├── load.py           # salvando os dados 
│   ├── pipeline.py       # pipeline do etl
│── testes/               # testes
│   ├── test_extract.py
│   ├── test_load.py
│   ├── test_transform.py
│── .gitignore
│── etl_notebook.ipynb    # notebook apresentando a pipeline
│── main.py               # ponto principal do trabalho
│── README.md
│── requirements.txt
```

```
-etl/ : código principal
-data/ : arquivos de entrada/saída
-testes/ : testes unitários
-notebooks/ : notebooks de demonstração
```

## Stack técnica
* Python 3.10+ -> linguagem escolhida
* pandas -> utilizado para a manipulação dos dados
* sqlalchemy -> utilizado para o armazenamento dos dados no banco de dados
* pytest -> utilizado para os testes

## Como executar o programa
```
1.Criar um ambiente virtual
python -m venv env
2.Ativar o ambiente virtual
env/Scripts/Activate.ps1
3.Instalar as bibliotecas
pip install -r requirements.txt
4.Executar o arquivo principal
python main.py
```

## Exemplos disponíveis
O arquivo CSV adquirido para este exemplo foi disponibilizado pelo site [Stanford](https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv). Enquanto o arquivo Excel foi gerado através do arquivo csv.