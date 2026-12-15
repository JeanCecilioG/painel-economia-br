import pandas as pd

for nome in ["selic", "ipca", "dolar"]:
    tabela = pd.read_json(f"data/raw/{nome}.json")
    print(nome)
    print(tabela.head(3))
    print(tabela.dtypes)
    print()
