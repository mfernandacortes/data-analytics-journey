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
Quiero saber cuántas unidades vendimos a clientes de cada país, año por año. Países en filas y años en 
columnas.
"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
c=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, OrderDate, CustomerID from Orders", engine)
od=pd.read_sql("select OrderID, Quantity from [Order Details]", engine)

#merge=
co=pd.merge(c, o, on="CustomerID")
df=pd.merge(co, od, on="OrderID")

# año:
df["anio"]=df["OrderDate"].dt.year

# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns="anio",
    values="Quantity",
    aggfunc="sum",
    fill_value=0
)
print(informe)

