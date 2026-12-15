import json
from datetime import datetime

import duckdb

SERIES = {"selic": 432, "ipca": 433, "dolar": 1}


def carregar(caminho_banco="data/painel.duckdb"):
    conexao = duckdb.connect(caminho_banco)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS raw_sgs (
            codigo_serie INTEGER,
            data VARCHAR,
            valor VARCHAR,
            carregado_em TIMESTAMP,
            PRIMARY KEY (codigo_serie, data)
        )
    """)
    agora = datetime.now()
    for nome, codigo in SERIES.items():
        with open(f"data/raw/{nome}.json", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        linhas = [(codigo, r["data"], r["valor"], agora) for r in dados]
        conexao.executemany(
            "INSERT OR REPLACE INTO raw_sgs VALUES (?, ?, ?, ?)",
            linhas,
        )
        print(f"{nome}: {len(linhas)} linhas carregadas")
    conexao.close()


if __name__ == "__main__":
    carregar()
