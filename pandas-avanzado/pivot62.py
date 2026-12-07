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
La gerencia quiere ver cuántos pedidos (OrderID) se hicieron en cada mes (filas) de cada año (columnas).

"""

# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <
# traer tablas
o=pd.read_sql("select OrderID, OrderDate from Orders", engine)

# anio:
o["anio"]=o["OrderDate"].dt.year

# mes:
o["mes"]=o["OrderDate"].dt.month


# pivot:
informe=pd.pivot_table(
    o,
    index="mes",
    columns="anio",
    values="OrderID",
    aggfunc="count",
    fill_value=0
)

print(informe)

"""
python pivot62.py

"""