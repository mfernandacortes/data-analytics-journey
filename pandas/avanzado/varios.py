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
Parte 1: De la tabla Products de Northwind, traer ProductName, UnitPrice y Discontinued. Mostrar solo los productos 
que cuestan más de 30 y no están discontinuados.
Parte 2: productos que cuestan menos de 10 o están discontinuados.
Parte 3: productos que no están discontinuados y que cuestan menos de 10 o más de 50.

"""

# traer tablas:
p=pd.read_sql("select ProductID, ProductName, UnitPrice, Discontinued from Products", engine)

# condiciones de parte 1:
filtrados=p[(p["UnitPrice"] > 30) & (p["Discontinued"] == False)]

# mostrar el filtro (parte 1):
print(filtrados)

# parte 2:
filtrados2=p[(p["UnitPrice"] < 10) | p["Discontinued"] == True]

print(filtrados2)

filtrados3=p[(p["Discontinued"]== False) & ((p["UnitPrice"] < 10) | (p["UnitPrice"] > 50))]

print(filtrados3)


"""
python varios.py

"""