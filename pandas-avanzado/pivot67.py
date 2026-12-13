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
Quiero saber cuántas unidades vendimos de cada categoría de producto, año por año. Categorías en 
filas y años en columnas.
"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
ca=pd.read_sql("select CategoryID, CategoryName from Categories", engine)
p=pd.read_sql("select ProductID, CategoryID, ProductName from Products", engine)
od=pd.read_sql("select OrderID, ProductID, Quantity from [Order Details]", engine)
o=pd.read_sql("select OrderID, OrderDate from Orders", engine)

# merge:
ca_p=pd.merge(ca, p, on="CategoryID")
df1=pd.merge(ca_p, od, on="ProductID")
df= pd.merge(df1, o, on= "OrderID")

# año
df["anio"]=df["OrderDate"].dt.year

print(df)

#Agregar margenes y totales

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
"""
python pivot67.py
"""
