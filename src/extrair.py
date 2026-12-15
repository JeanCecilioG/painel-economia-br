import json
import logging
import time
from datetime import date

import requests

logger = logging.getLogger(__name__)


def buscar_serie(codigo, data_inicial, data_final, tentativas=3):
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
    parametros = {
        "formato": "json",
        "dataInicial": data_inicial,
        "dataFinal": data_final,
    }
    for tentativa in range(1, tentativas + 1):
        try:
            resposta = requests.get(url, params=parametros, timeout=30)
            resposta.raise_for_status()
            return resposta.json()
        except requests.RequestException as erro:
            logger.warning("Série %s, tentativa %s falhou: %s", codigo, tentativa, erro)
            if tentativa == tentativas:
                raise
            time.sleep(5)


def gerar_janelas(inicio, fim, anos=5):
    janelas = []
    ano = inicio.year
    while ano <= fim.year:
        comeco = max(inicio, date(ano, 1, 1))
        final = min(fim, date(ano + anos - 1, 12, 31))
        janelas.append((comeco, final))
        ano = ano + anos
    return janelas


def buscar_historico(codigo, inicio, fim):
    todos = []
    for comeco, final in gerar_janelas(inicio, fim):
        dados = buscar_serie(
            codigo,
            comeco.strftime("%d/%m/%Y"),
            final.strftime("%d/%m/%Y"),
        )
        logger.info("Série %s, %s a %s: %s registros", codigo, comeco, final, len(dados))
        todos.extend(dados)
    return todos


def contar_repetidas(dados):
    datas = [registro["data"] for registro in dados]
    return len(datas) - len(set(datas))


def salvar_json(dados, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    series = {"selic": 432, "ipca": 433, "dolar": 1}
    inicio = date(2015, 1, 1)
    hoje = date.today()

    for nome, codigo in series.items():
        dados = buscar_historico(codigo, inicio, hoje)
        repetidas = contar_repetidas(dados)
        if repetidas > 0:
            logger.error("%s: %s datas repetidas", nome, repetidas)
        caminho = f"data/raw/{nome}.json"
        salvar_json(dados, caminho)
        logger.info("%s: %s registros salvos em %s", nome, len(dados), caminho)


if __name__ == "__main__":
    main()
