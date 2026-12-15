import json
import requests

series = {
    "selic": 432,
    "ipca": 433,
    "dolar": 1,
}

parametros = {
    "formato": "json",
    "dataInicial": "01/01/2026",
    "dataFinal": "12/12/2026",
}

for nome, codigo in series.items():
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
    resposta = requests.get(url, params=parametros, timeout=30)

    if resposta.status_code == 200:
        dados = resposta.json()
        caminho = f"data/raw/{nome}.json"
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)
        print(f"{nome}: {len(dados)} registros salvos em {caminho}")
    else:
        print(f"{nome}: a API respondeu com erro {resposta.status_code}")
