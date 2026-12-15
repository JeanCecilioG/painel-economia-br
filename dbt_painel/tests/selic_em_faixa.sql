select *
from {{ ref('stg_selic') }}
where selic_aa <= 0 or selic_aa > 0.5
