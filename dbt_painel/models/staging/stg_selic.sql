select
    strptime(data, '%d/%m/%Y')::date as data,
    cast(valor as double) / 100 as selic_aa,
    carregado_em
from {{ source('raw', 'raw_sgs') }}
where codigo_serie = 432
