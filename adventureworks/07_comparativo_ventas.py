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

La gerencia quiere ver cómo evolucionaron las ventas mes a mes en cada año
(2022 a 2025) y si algún mes tiene un comportamiento raro.

Se pide:
1. Calcular el monto de cada línea de pedido (OrderQty * UnitPrice * (1 - UnitPriceDiscount)).
2. Sumar el monto por año y mes.
3. Armar la misma tabla en formato pivot (meses en filas, años en columnas).
4. Revisar junio de 2025, que tiene un monto muy bajo: cuántas líneas tiene
   y cuál es su primera y última fecha.

Fuente: Sales.SalesOrderHeader y Sales.SalesOrderDetail (AdventureWorks2025).


"""

# traer tablas:
o=pd.read_sql("select SalesOrderID, OrderDate from Sales.SalesOrderHeader", engine)
sod=pd.read_sql("select SalesOrderID, OrderQty, UnitPrice, UnitPriceDiscount from Sales.SalesOrderDetail", engine)

# merge:
df=pd.merge(o, sod, on="SalesOrderID")

# calcular monto (punto 1 consigna):
df["monto"]=df["OrderQty"] * df["UnitPrice"] * (1 - df["UnitPriceDiscount"])

# año:
df["anio"]=df["OrderDate"].dt.year

# mes:
df["mes"]=df["OrderDate"].dt.month

# agrupar por año y mes (punto 2 consigna):
agrup=df.groupby(["anio", "mes"])["monto"].sum().round(2)
print(agrup)


# pivot (consigna punto 3, los meses sin datos quedan en cero): 
informe=pd.pivot_table(
    df,
    index="mes",
    columns="anio",
    values="monto",
    aggfunc="sum",
    fill_value=0

)

print(informe)

# revisar junio de 2025 (consigna punto 4):
# Filtra solo los pedidos de junio de 2025 y muestra cuántas líneas tiene
# y cuál es su primera y última fecha (2.047 líneas, del 1 al 29 de junio).

junio2025=df[(df["mes"] == 6) & (df["anio"] == 2025)]


print(len(junio2025))
print(junio2025["OrderDate"].min())
print(junio2025["OrderDate"].max())

"""
python 07_comparativo_ventas.py

"""