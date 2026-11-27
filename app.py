import pandas as pd
import plotly.express as px
import streamlit as st

FONTE = "https://dados.pbh.gov.br/"

st.set_page_config(page_title="Transporte Coletivo BH", layout="wide")


@st.cache_data
def carregar_dados():
    df = pd.read_csv("dados_transporte_bh.csv", sep=";", dtype=str)
    df.columns = df.columns.str.strip()

    df["LINHA"] = df["LINHA"].str.strip()
    df["TOTAL USUARIOS"] = pd.to_numeric(df["TOTAL USUARIOS"].str.strip(), errors="coerce").fillna(0)

    df = df[df["LINHA"].notna() & (df["LINHA"] != "")]

    usuarios = df.groupby("LINHA", as_index=False)["TOTAL USUARIOS"].sum()
    usuarios["TOTAL USUARIOS"] = usuarios["TOTAL USUARIOS"].astype(int)
    usuarios = usuarios.sort_values("TOTAL USUARIOS", ascending=False).reset_index(drop=True)
    return usuarios


usuarios = carregar_dados()

st.title("Transporte Coletivo de Belo Horizonte")

st.sidebar.title("Menu")
opcao = st.sidebar.radio("Visualizar:", ["Tabela", "Gráficos"])
st.sidebar.write("Fonte: dados abertos da Prefeitura de Belo Horizonte")
st.sidebar.write(FONTE)

if opcao == "Tabela":
    st.header("Total de usuários por linha")
    st.dataframe(usuarios, use_container_width=True, hide_index=True)
else:
    st.header("Linhas com mais e menos usuários")

    mais = usuarios.head(5)
    menos = usuarios.tail(5).sort_values("TOTAL USUARIOS")

    col1, col2 = st.columns(2)

    graf_mais = px.bar(mais, x="LINHA", y="TOTAL USUARIOS",
                       title="5 linhas que mais transportam usuários", text_auto=True)
    graf_mais.update_xaxes(type="category")
    col1.plotly_chart(graf_mais, use_container_width=True)

    graf_menos = px.bar(menos, x="LINHA", y="TOTAL USUARIOS",
                        title="5 linhas que menos transportam usuários", text_auto=True)
    graf_menos.update_xaxes(type="category")
    col2.plotly_chart(graf_menos, use_container_width=True)

st.caption("Fonte: dados abertos da Prefeitura de Belo Horizonte " https://dados.pbh.gov.br/)