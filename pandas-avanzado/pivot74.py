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
Pedido del gerente: Quiero ver cuántos pedidos recibimos de cada país de nuestros clientes, año por año.

"""

# traer tablas:
cu=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, CustomerID, OrderDate from Orders", engine)


# merge:
df=pd.merge(cu, o, on="CustomerID")

# año:
df["anio"]=df["OrderDate"].dt.year
print(df)

# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns="anio",
    values="OrderID",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total"
)

print(informe)

"""
python pivot74.py

"""