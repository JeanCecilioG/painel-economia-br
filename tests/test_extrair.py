from datetime import date, timedelta

from src.extrair import contar_repetidas, gerar_janelas


def test_janelas_desde_2015():
    janelas = gerar_janelas(date(2015, 1, 1), date(2026, 12, 15))
    assert janelas == [
        (date(2015, 1, 1), date(2019, 12, 31)),
        (date(2020, 1, 1), date(2024, 12, 31)),
        (date(2025, 1, 1), date(2026, 12, 15)),
    ]


def test_janelas_sem_buraco_nem_sobreposicao():
    janelas = gerar_janelas(date(2015, 1, 1), date(2026, 12, 15))
    for atual, proxima in zip(janelas, janelas[1:]):
        assert proxima[0] - atual[1] == timedelta(days=1)


def test_periodo_curto_vira_uma_janela():
    janelas = gerar_janelas(date(2026, 3, 10), date(2026, 6, 1))
    assert janelas == [(date(2026, 3, 10), date(2026, 6, 1))]


def test_contar_repetidas():
    dados = [
        {"data": "01/01/2026"},
        {"data": "02/01/2026"},
        {"data": "01/01/2026"},
    ]
    assert contar_repetidas(dados) == 1
