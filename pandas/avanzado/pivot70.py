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
Quiero saber cuántas unidades vendió cada empleado, año por año. Empleados en filas y años en columnas.
"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
e=pd.read_sql("select EmployeeID, LastName from Employees", engine)
o=pd.read_sql("select OrderID, OrderDate, EmployeeID from Orders", engine)
od=pd.read_sql("select OrderID, Quantity from [Order Details]", engine)

#merge=
eo=pd.merge(e, o, on="EmployeeID")
df=pd.merge(eo, od, on="OrderID")

# año:
df["anio"]=df["OrderDate"].dt.year

# pivot:
informe=pd.pivot_table(
    df,
    index="LastName",
    columns="anio",
    values="Quantity",
    aggfunc="sum",
    fill_value=0
)
print(informe)

