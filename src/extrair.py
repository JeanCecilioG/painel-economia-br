import json
import requests
import time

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


def salvar_json(dados, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


series = {"selic": 432, "ipca": 433, "dolar": 1}

for nome, codigo in series.items():
    dados = buscar_serie(codigo, "01/01/2026", "12/12/2026")
    caminho = f"data/raw/{nome}.json"
    salvar_json(dados, caminho)
    print(f"{nome}: {len(dados)} registros salvos em {caminho}")
