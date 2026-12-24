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
Pedido de la gerencia:

Quiero saber cuánta plata se vendio en total en cada categoría de producto, año por año. Categorías 
en filas y años en columnas.

"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <
# traer tablas:
ca=pd.read_sql("select CategoryID, CategoryName from Categories", engine)
p=pd.read_sql("select ProductID, CategoryID from Products", engine)
od=pd.read_sql("select OrderID, ProductID, Quantity, UnitPrice, Discount from [Order Details]", engine)
o=pd.read_sql("select OrderID, OrderDate from Orders", engine)

# merge:
ca_p= pd.merge(ca, p, on= "CategoryID")
df1= pd.merge(ca_p, od, on= "ProductID")
df=pd.merge(df1, o, on="OrderID")

print(df)
# monto
df["monto"]=df["Quantity"] * df["UnitPrice"] * (1 - df["Discount"])
# año
df["anio"]=df["OrderDate"].dt.year


# pivot:
informe=pd.pivot_table(
    df,
    index="CategoryName",
    columns="anio",
    values="monto",
    aggfunc="sum",
    fill_value=0
)
print(informe)
"""
python pivot64.py

"""