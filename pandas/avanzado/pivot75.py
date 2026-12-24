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
Quiero ver cuántos pedidos tomó cada empleado en cada año.

"""

# traer tablas:
e=pd.read_sql("select EmployeeID, LastName from Employees", engine)
o=pd.read_sql("select OrderID, EmployeeID, OrderDate from Orders", engine)


# merge:
df=pd.merge(e, o, on="EmployeeID")

# año:
df["anio"]=df["OrderDate"].dt.year


# pivot:

informe=pd.pivot_table(
    df,
    index=["EmployeeID", "LastName"],
    columns="anio",
    values="OrderID",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total"

)

print(informe)
"""
python pivot75.py

"""