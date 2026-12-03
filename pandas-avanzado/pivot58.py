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
la gerencia quiere ver cuánto vendió cada empleado (LastName en filas) por año (columnas), en monto 
(Quantity * UnitPrice * (1 - Discount)).

"""

# traer tablas:
e = pd.read_sql("select EmployeeID, LastName from Employees", engine)
o = pd.read_sql("select OrderID, EmployeeID, OrderDate from Orders", engine)
od = pd.read_sql("select OrderID, Quantity, UnitPrice, Discount from [Order Details]", engine)

# merge:
eo = pd.merge(e, o, on="EmployeeID")
df= pd.merge(eo, od, on="OrderID")

# calcular monto:

df["monto"]=df["Quantity"] * df[ "UnitPrice"] * (1 - df[ "Discount"])

# anio:
df["anio"]=df["OrderDate"].dt.year


# pivot:
informe=pd.pivot_table(
    df,
    index="LastName",
    columns="anio",
    values="monto",
    aggfunc="sum",
    fill_value=0
)

print(informe)

"""
python pivot58.py

"""