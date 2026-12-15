select
    strptime(data, '%d/%m/%Y')::date as data,
    cast(valor as double) as dolar_venda,
    carregado_em
from {{ source('raw', 'raw_sgs') }}
where codigo_serie = 1
