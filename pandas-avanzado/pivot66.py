import pandas as pd
from sqlalchemy import create_engine 

# conexión, descomentar según de donde trabaje, por defecto es la de escritorio
engine = create_engine( 
    # ESCRITORIO:
     "mssql+pyodbc://FERCHUSERVER/Northwind?driver=SQL+Server&trusted_connection=yes"
    # NOTEBOOK:
    # "mssql+pyodbc://.\\SQLEXPRESS/Northwind?driver=SQL+Server&trusted_connection=yes"

)

"""
CONSIGNA:
Quiero ver cuántos pedidos recibió cada país de nuestros clientes con cada transportista. Países en 
filas y transportistas en columnas.

"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
sh=pd.read_sql("select ShipperID, CompanyName from Shippers", engine)
c=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, CustomerID, ShipVia from Orders", engine)

# merge:
sh_o=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")
df=pd.merge(sh_o, c, on="CustomerID")

print(df)


#Agregar margenes y totales

# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns="CompanyName",
    values="OrderID",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total"
).round(2)

print(informe)
