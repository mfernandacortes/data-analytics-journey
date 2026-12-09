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

Quiero saber cuánta plata descontamos en total en cada categoría de producto, año por año. Categorías 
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


# pivot:


"""
python pivot64.py

"""