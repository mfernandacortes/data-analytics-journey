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
La gerencia quiere ver el monto total vendido de cada categoría de producto (CategoryName, en filas) 
por cada año de pedido (OrderDate, en columnas).

"""
# =  ==  [  ]  (  )  {  }  "  '  ,  .  :  *  &  |  >  <  _  \  #

# traer tablas:
ca= pd.read_sql("select CategoryID, CategoryName from Categories", engine)
p= pd.read_sql("select ProductID, CategoryID from Products", engine)
o= pd.read_sql("select OrderID, OrderDate from Orders", engine)
od= pd.read_sql("select OrderID, ProductID, Quantity, UnitPrice, Discount from [Order Details]", engine)

# merge:
ca_p=pd.merge(ca, p, on="CategoryID")
cap_od=pd.merge(ca_p, od, on="ProductID")
df=pd.merge(cap_od, o, on="OrderID")

# calcular monto:
print(df)

# pivot:


"""
python pivot65.py

"""