import pandas as pd


df_events = pd.read_csv("dados/events.csv",sep=",", encoding="latin1")
df_items = pd.read_csv("dados/items.csv",sep=",",  encoding="latin1")
df_users = pd.read_csv("dados/users.csv",sep=",", encoding="latin1")



##Padronizando Colunas
#DATA PARA DATA
df_users["date"] = pd.to_datetime(df_users["date"])
df_events["date"] = pd.to_datetime(df_events["date"])


#STRING PARA STR
sep_data = df_events.columns.drop("date")
df_events[sep_data] = (
    df_events[sep_data]
    .astype(str)
    
)
df_items = df_items.astype(str)

##Convertendo para numero
df_items["id"] = pd.to_numeric(df_items["id"])
df_events["item_id"] = pd.to_numeric(df_events["item_id"])
df_events["user_id"] = pd.to_numeric(df_events["user_id"])

##JUNTANDO AS TABELAS COM MERG
#itens com events
df_item_events = pd.merge(df_items,df_events, left_on="id", right_on="item_id", how="inner")

#e agora com user
df = pd.merge(df_users,df_item_events, left_on="id", right_on="user_id", how="inner")

checkout = (df_events["type"] == "begin_checkout").sum()
##KPIS
usuarios = df_events["user_id"].nunique()
eventos = len(df_events)
compras = (df_events["type"] == "purchase").sum()
taxa_conversao = ((compras / checkout) * 100)

##Df para GF de quantidade de eventos por type
tipo_evento = (df_events["type"].value_counts().reset_index())
#renomeando as colunas
tipo_evento.columns = ["type","events"]


#DF para GF de linha
periodo_compras = df_events[df_events["type"] == "purchase"]
periodo_compras_date = ( 
    periodo_compras
    .groupby("date")
    .size()
    .reset_index(name="Compras")
)

##DF para GF de barras produto mais comprado
df_purchase = df[df["type"] == "purchase"]
df_top_compras = (
    df_purchase["name"]
    .value_counts()
    .head(6)
    .reset_index() 
)
df_top_compras.columns = ["produto","Compras"]

##DF para GF de barra mês q mais teve compras
periodo_compras_date["mes"] = periodo_compras_date["date"].dt.to_period("M")
compras_mes = (
    periodo_compras_date
    .groupby("mes")
    .size()
    .reset_index(name="compras")
)
compras_mes["mes"] = compras_mes["mes"].astype(str)

##DF para produto mais acessadod
df_pord_acessados = (
    df["name"]
    .value_counts()
    .head(5)
    .reset_index()
)
df_pord_acessados.columns = ["Produtos", "Eventos"]
print(df_pord_acessados)
