import pandas as pd
from sqlalchemy import create_engine 

# conexión, descomentar según de donde trabaje, por defecto es la de escritorio
engine = create_engine( 
    # ESCRITORIO:
     "mssql+pyodbc://FERCHUSERVER/AdventureWorks2025?driver=SQL+Server&trusted_connection=yes"
    # NOTEBOOK:
    # "mssql+pyodbc://.\\SQLEXPRESS/AdventureWorks2025?driver=SQL+Server&trusted_connection=yes"

)

"""
CONSIGNA:
(continuación de 07_comparativo_ventas.py):
Junio de 2025 tiene un monto muy bajo. Para tener con qué comparar,
se analiza junio de 2024.

Se pide:
1. Cuántas líneas de pedido tiene.
2. Cuál es su primera y última fecha.
3. Cuál es el monto máximo y mínimo de una línea.
"""

# traer tablas:
o=pd.read_sql("select SalesOrderID, OrderDate from Sales.SalesOrderHeader", engine)
sod=pd.read_sql("select SalesOrderID, OrderQty, UnitPrice, UnitPriceDiscount from Sales.SalesOrderDetail", engine)

# merge:
df=pd.merge(o, sod, on="SalesOrderID")

# calcular monto:
df["monto"]=df["OrderQty"] * df["UnitPrice"] * (1 - df["UnitPriceDiscount"])

# año y mes:
df["anio"]=df["OrderDate"].dt.year
df["mes"]=df["OrderDate"].dt.month
print(df)

junio2024=df[(df["mes"]==6) & (df["anio"]==2024)]
print(junio2024)




print(len(junio2024))
print(junio2024["OrderDate"].min())
print(junio2024["OrderDate"].max())
print(junio2024["monto"].max())
print(junio2024["monto"].min())


# pivot:


"""
python 08_comparativo_ventas2.py

"""