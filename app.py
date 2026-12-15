import duckdb
import streamlit as st

st.set_page_config(page_title="Painel da economia brasileira", layout="wide")


@st.cache_data
def carregar_dados():
    conexao = duckdb.connect("data/painel.duckdb", read_only=True)
    tabela = conexao.execute(
        "select * from fct_indicadores_mensais order by mes"
    ).df()
    conexao.close()
    return tabela


dados = carregar_dados()
ultimo = dados.dropna(subset=["ipca_12m"]).iloc[-1]

st.title("Painel da economia brasileira")
st.caption(f"Dados do Banco Central. Mês mais recente: {ultimo['mes']:%m/%Y}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Selic", f"{ultimo['selic_aa']:.2%}")
col2.metric("IPCA 12 meses", f"{ultimo['ipca_12m']:.2%}")
col3.metric("Juro real", f"{ultimo['juro_real']:.2%}")
col4.metric("Dólar médio", f"R$ {ultimo['dolar_medio']:.2f}")

st.subheader("Selic, IPCA 12 meses e juro real")
st.line_chart(dados.set_index("mes")[["selic_aa", "ipca_12m", "juro_real"]])

st.subheader("Dólar médio do mês")
st.line_chart(dados.set_index("mes")["dolar_medio"])

with st.expander("Ver a tabela completa"):
    st.dataframe(dados)
