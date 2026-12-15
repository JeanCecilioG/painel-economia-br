import requests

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
    print(dados[0])
else:
    print(f"A API respondeu com erro {resposta.status_code}. Tente mais tarde.")
