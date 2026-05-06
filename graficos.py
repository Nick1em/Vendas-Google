import plotly.express as px

from dataSet import df, usuarios, eventos,compras,taxa_conversao,tipo_evento,periodo_compras_date, df_top_compras,compras_mes,df_pord_acessados

grafico_carrinho_compra = px.bar(
    tipo_evento,
    x = "type",
    y = "events",
    title="Carrinho, Checkout,Compra!",
    text_auto=True,
    color_discrete_sequence=[
        "#0052AF",
    ]
)

grafico_periodo_compras = px.line(
    periodo_compras_date,
    x = "date",
    y = "Compras",
    title="Periodo de Compras",
    color_discrete_sequence=[
        "#000080",
    ]
)

grafico_top_mais_comprados = px.bar (
    df_top_compras,
    x = "Compras",
    y = "produto",
    title="Top mais vendidos",
    text_auto=True,
    color_discrete_sequence=[
        "#3D91B3"
    ]
   
)

grafico_top_mes = px.bar(
    compras_mes,
    x="mes",
    y="compras",
    title="Frequência Mensal de Compras",
    color_discrete_sequence=[
        "#3D91B3"
    ]
)

grafico_top_acessos = px.bar(
    df_pord_acessados,
    x="Eventos",
    y="Produtos",
    orientation="h",
    title="Produtos Mais Acessados",
    text_auto=True,
    color_discrete_sequence=[
        "#E4DC6B"
    ]
)
