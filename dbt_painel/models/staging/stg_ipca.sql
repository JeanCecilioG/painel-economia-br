select
    strptime(data, '%d/%m/%Y')::date as data,
    cast(valor as double) / 100 as ipca_mes,
    carregado_em
from {{ source('raw', 'raw_sgs') }}
where codigo_serie = 433
