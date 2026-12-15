# Fonte dos dados

Banco Central do Brasil

## De onde vêm

De uma API do BCB que retorna os dados da SELIC e IPCA

## Séries usadas (código, frequência, unidade)

É utilizada tempo (em formato String), números (em formato String) e os dados são mensais ou diários

## Formato da URL

https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json&dataInicial=dd/mm/aaaa&dataFinal=dd/mm/aaaa

api.bcb.gov.br: o servidor do Banco Central.
bcdata.sgs.1: a série pedida. O 1 é o código do dólar.
Depois do ?: os parâmetros, separados por &. Aqui são o formato (json) e as duas datas, no padrão dia/mês/ano.

## Formato da resposta

Os colchetes [ ] são uma lista.
Cada { } é um objeto, ou seja, um registro com campos.
Cada objeto tem dois campos, data e valor, no formato "campo": "conteúdo".

## Cuidados (o que precisa de tratamento)

Campos Data e Float como String, dados faltantes aos fins de semana, dados faltantes por atraso no mês.
