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
Pedido del gerente: "Quiero ver cuántos pedidos tomó cada empleado en cada país de nuestros clientes."

"""

# traer tablas:
e=pd.read_sql("select EmployeeID, LastName from Employees", engine)
c=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, EmployeeID, CustomerID from Orders", engine)


# merge:
eo=pd.merge(e, o, on="EmployeeID")
df=pd.merge(eo, c, on="CustomerID")


# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns=["EmployeeID", "LastName"],
    values="OrderID",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total"
)

print(informe)

# python pivot81.py