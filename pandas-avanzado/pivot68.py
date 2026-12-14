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
filas y transportistas en columnas
"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
sh=pd.read_sql("select ShipperID, CompanyName as sh from Shippers", engine)
cu= pd.read_sql("select CustomerID, CompanyName, Country from Customers", engine)
o=pd.read_sql("select OrderID, CustomerID, OrderDate, ShipVia from Orders", engine)

# merge:
sh_o=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")
df=pd.merge(sh_o, cu, on="CustomerID")

# año
df["anio"]=df["OrderDate"].dt.year

print(df)

#Agregar margenes y totales
"""
# pivot:
informe=pd.pivot_table(
    df,
    index="CategoryName",
    columns="anio",
    values="Quantity",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Total"
).round(2)

print(informe)

#python pivot68.py
"""
