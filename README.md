# Painel da economia brasileira

Pipeline de dados que busca Selic, IPCA e dólar na API do Banco Central todos os dias, transforma e testa os dados com dbt e publica um painel com o juro real da economia.

**Painel ao vivo:** LINK_DO_PAINEL

## Arquitetura

```mermaid
flowchart LR
    A[API SGS do Banco Central] -->|Python, janelas de 5 anos, 3 tentativas| B[JSON bruto]
    B -->|carga idempotente| C[(DuckDB: raw_sgs)]
    C -->|dbt staging| D[stg_selic, stg_ipca, stg_dolar]
    D -->|dbt marts| E[fct_indicadores_mensais]
    E -->|CSV| F[Painel Streamlit]
    G[GitHub Actions, todo dia] -.-> A
```

## O que o painel mostra

- **Selic:** a meta definida pelo Copom, no último dia de cada mês.
- **IPCA 12 meses:** a inflação acumulada, calculada de forma composta a partir do IPCA mensal.
- **Juro real:** a Selic descontada da inflação, pela equação de Fisher.
- **Dólar:** a média mensal da cotação de venda.

## Stack

Python, requests, DuckDB, dbt, pytest, Streamlit e GitHub Actions.

## Qualidade dos dados

- Chave primária por série e data, com `INSERT OR REPLACE`: a carga pode rodar várias vezes sem duplicar linhas.
- Testes do dbt em todas as camadas: valores não vazios, uma linha por data e faixa válida para a Selic.
- Freshness da fonte: o dbt avisa se os dados pararem de chegar.
- Testes com pytest para a divisão do período em janelas, sem buracos nem sobreposição.
- O pipeline para no primeiro erro e não publica dados que falharam nos testes.

## Decisões de projeto

- **ELT:** os dados entram como vieram, em texto, e a conversão acontece no dbt. Assim o dado original fica sempre preservado.
- **DuckDB:** banco analítico em um arquivo só, sem servidor, adequado ao volume do projeto.
- **Janelas de 5 anos:** a API limita cada consulta a 10 anos, então o histórico é buscado em partes.
- **Novas tentativas:** a API do Banco Central às vezes fica fora do ar, então cada consulta tenta até 3 vezes antes de falhar.

## Como rodar

```bash
pip install -r requirements.txt
mkdir -p data/raw
python -m src.pipeline
streamlit run app.py
```

Para rodar os testes do código:

```bash
python -m pytest
```

## Próximos passos

- Carga incremental, buscando só os dados novos desde a última execução.
- Fixar as versões das bibliotecas no `requirements.txt`.
- Versão do README em inglês.

## Fonte dos dados

Banco Central do Brasil, Sistema Gerenciador de Séries Temporais (SGS): séries 432 (meta Selic), 433 (IPCA) e 1 (dólar, venda).
