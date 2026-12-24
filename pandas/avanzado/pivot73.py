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
Pedido del gerente: Quiero ver cuántas unidades vendimos de cada categoría de producto en cada país de 
nuestros clientes.

"""

# traer tablas:
ca=pd.read_sql("select CategoryID, CategoryName from Categories", engine)
p=pd.read_sql("select ProductID, CategoryID from Products", engine)
cu=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, CustomerID from Orders", engine)
od=pd.read_sql("select OrderID, ProductID, Quantity from [Order Details]", engine)


# merge:
df = (
    ca.merge(p, on="CategoryID")
      .merge(od, on="ProductID")
      .merge(o, on="OrderID")
      .merge(cu, on="CustomerID")
)
print(df["Quantity"].sum())

# pivot:
informe=pd.pivot_table(
    df,
    index=["CategoryID", "CategoryName"],
    columns="Country",
    values="Quantity",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Total"
)
print(informe)
"""
python pivot73.py

"""