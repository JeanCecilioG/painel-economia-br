import logging
import subprocess
from pathlib import Path

import duckdb

from src.carregar import carregar
from src.extrair import main as extrair

logger = logging.getLogger(__name__)


def rodar_dbt(*argumentos):
    comando = ["dbt", *argumentos]
    logger.info("Rodando: %s", " ".join(comando))
    subprocess.run(comando, cwd="dbt_painel", check=True)


def exportar_csv():
    Path("data/marts").mkdir(parents=True, exist_ok=True)
    conexao = duckdb.connect("data/painel.duckdb", read_only=True)
    conexao.execute(
        "copy (select * from fct_indicadores_mensais order by mes) "
        "to 'data/marts/indicadores_mensais.csv' (header, delimiter ',')"
    )
    conexao.close()
    logger.info("CSV salvo em data/marts/indicadores_mensais.csv")


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    logger.info("1/4 Extraindo do Banco Central")
    extrair()
    logger.info("2/4 Carregando no DuckDB")
    carregar()
    logger.info("3/4 Transformando e testando com dbt")
    rodar_dbt("source", "freshness")
    rodar_dbt("build")
    logger.info("4/4 Exportando a tabela final")
    exportar_csv()
    logger.info("Pipeline concluído")


if __name__ == "__main__":
    main()
