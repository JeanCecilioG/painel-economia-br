import requests
import json

url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados"
parametros = {
    "formato": "json",
    "dataInicial": "01/12/2026",
    "dataFinal": "12/12/2026",
}

resposta = requests.get(url, params=parametros, timeout=30)

if resposta.status_code == 200:
    dados = resposta.json()
    print(f"Recebi {len(dados)} registros.")

    caminho = "data/raw/selic.json"
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)
    print(f"Salvei em {caminho}.")
