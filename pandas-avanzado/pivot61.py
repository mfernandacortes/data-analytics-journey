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
La gerencia quiere ver cuántos pedidos (OrderID) atendió cada empleado (LastName, en filas) por 
transportista (CompanyName, en columnas).

"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <
# traer tablas:

sh=pd.read_sql("select ShipperID, CompanyName from Shippers", engine)
e=pd.read_sql("select EmployeeID, LastName from Employees", engine)
o=pd.read_sql("select OrderID, EmployeeID, ShipVia from Orders", engine)

# merge:
sh_o=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")
df=pd.merge(sh_o, e, on="EmployeeID")


print(df)


# pivot:
informe=pd.pivot_table(
    df,
    index= "LastName",
    columns= "CompanyName",
    values= "OrderID",
    aggfunc="count",
    fill_value=0
)

print(informe)

"""
python pivot61.py

"""