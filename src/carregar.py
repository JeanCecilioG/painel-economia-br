import json
from datetime import datetime

import duckdb

series = {"selic": 432, "ipca": 433, "dolar": 1}

conexao = duckdb.connect("data/painel.duckdb")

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

for nome, codigo in series.items():
    with open(f"data/raw/{nome}.json", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    linhas = [(codigo, r["data"], r["valor"], agora) for r in dados]
    conexao.executemany(
        "INSERT OR REPLACE INTO raw_sgs VALUES (?, ?, ?, ?)",
        linhas,
    )
    print(f"{nome}: {len(linhas)} linhas carregadas")

contagem = conexao.execute("""
    SELECT codigo_serie, COUNT(*)
    FROM raw_sgs
    GROUP BY codigo_serie
    ORDER BY codigo_serie
""").fetchall()
print(contagem)

conexao.close()
