import json
import time
from datetime import date

import requests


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
            print(f"Tentativa {tentativa} falhou: {erro}")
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
        print(f"  {comeco} a {final}: {len(dados)} registros")
        todos.extend(dados)
    return todos


def contar_repetidas(dados):
    datas = [registro["data"] for registro in dados]
    return len(datas) - len(set(datas))


def salvar_json(dados, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)

def main():
    series = {"selic": 432, "ipca": 433, "dolar": 1}
    inicio = date(2015, 1, 1)
    hoje = date.today()

    for nome, codigo in series.items():
        print(f"{nome}:")
        dados = buscar_historico(codigo, inicio, hoje)
        repetidas = contar_repetidas(dados)
        caminho = f"data/raw/{nome}.json"
        salvar_json(dados, caminho)
        print(f"{nome}: {len(dados)} registros, {repetidas} datas repetidas, salvo em {caminho}")
        print()


if __name__ == "__main__":
    main()
