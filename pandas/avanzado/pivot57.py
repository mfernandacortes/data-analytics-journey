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
la gerencia quiere ver cuántos productos (ProductID) trabaja cada país de proveedor 
(Country de Suppliers, en filas) y cuántos están discontinuados o no (Discontinued, en columnas).

"""

# traer tablas:
s=pd.read_sql("select SupplierID, Country from Suppliers", engine)
p=pd.read_sql("select ProductID, ProductName, SupplierID, Discontinued from Products", engine)

# merge:
df=pd.merge(s, p, on="SupplierID")



# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns="Discontinued",
    values="ProductID",
    aggfunc="count",
    fill_value=0
)
print(informe)

"""
python pivot57.py

"""