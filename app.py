import streamlit as st
import plotly.express as px

from dataSet import df, usuarios, eventos,compras,taxa_conversao
from graficos import grafico_carrinho_compra, grafico_periodo_compras,grafico_top_mais_comprados,grafico_top_mes,grafico_top_acessos

##AJUSTANDO TELA
st.set_page_config(layout='wide')

##Construindo Página

st.title("Análise de Vendas Google")

##ABAS
aba1, aba2 = st.tabs(["Insights","DataSet"])
#Aba1
with aba1:
    col1,col2,col3,col4 = st.columns(4)
    with col1:
        st.metric("Usuários",usuarios)
    with col2:
        st.metric("Eventos",eventos)
    with col3:
        st.metric("Compras",compras)
    with col4:
        st.metric("Taxa de Conversao",taxa_conversao)

    col5, col6 = st.columns(2)
    with col5:
        st.plotly_chart(grafico_carrinho_compra,use_container_width=True)

    with col6:
        st.plotly_chart(grafico_periodo_compras,use_container_width=True)

    col7,col8,col9 = st.columns(3)
    with col7:
        st.plotly_chart(grafico_top_mais_comprados,use_container_width=True)
    with col8:
        st.plotly_chart(grafico_top_mes ,use_container_width=True)
    with col9:
        st.plotly_chart(grafico_top_acessos ,use_container_width=True)
#Aba2:
with aba2:
    st.dataframe(df)