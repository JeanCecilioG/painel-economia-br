with selic_mensal as (
    select
        date_trunc('month', data)::date as mes,
        arg_max(selic_aa, data) as selic_aa
    from {{ ref('stg_selic') }}
    group by mes
),

dolar_mensal as (
    select
        date_trunc('month', data)::date as mes,
        avg(dolar_venda) as dolar_medio
    from {{ ref('stg_dolar') }}
    group by mes
),

ipca_12m as (
    select
        data as mes,
        ipca_mes,
        case
            when count(*) over janela = 12
            then exp(sum(ln(1 + ipca_mes)) over janela) - 1
        end as ipca_12m
    from {{ ref('stg_ipca') }}
    window janela as (order by data rows between 11 preceding and current row)
)

select
    i.mes,
    s.selic_aa,
    i.ipca_mes,
    i.ipca_12m,
    (1 + s.selic_aa) / (1 + i.ipca_12m) - 1 as juro_real,
    d.dolar_medio
from ipca_12m as i
left join selic_mensal as s on s.mes = i.mes
left join dolar_mensal as d on d.mes = i.mes
order by i.mes
