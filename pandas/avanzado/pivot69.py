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
Quiero ver cuánto pagamos de flete en cada país de envío, año por año. Países en filas y años en columnas.
"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
o=pd.read_sql("select OrderDate, ShipCountry, Freight from Orders", engine)

# año:
o["anio"]=o["OrderDate"].dt.year

# pivot:
informe=pd.pivot_table(
    o,
    index="ShipCountry",
    columns="anio",
    values="Freight",
    aggfunc="sum",
    fill_value=0
)
print(informe)

