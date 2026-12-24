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
Quiero ver cuánto se vendió, en plata, con cada transportista, año por año. 
Transportistas en filas y años en columnas.
"""
# =  ==  [  ]  (  )  {  }  "  ,  .  *  &  |  >  <  -
# traer tablas:
sh=pd.read_sql("select ShipperID, CompanyName from Shippers", engine)
o=pd.read_sql("select OrderID, OrderDate, ShipVia from Orders", engine)
od=pd.read_sql("select OrderID, Quantity, UnitPrice, Discount from [Order Details]", engine)

#merge=
sh_o=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")
df=pd.merge(sh_o, od, on="OrderID")

# monto:
df["monto"]= df["Quantity"] * df["UnitPrice"] * (1 - df["Discount"])
# año:
df["anio"]=df["OrderDate"].dt.year

# pivot:
informe=pd.pivot_table(
    df,
    index="CompanyName",
    columns="anio",
    values="monto",
    aggfunc="sum",
    fill_value=0
)
print(informe)

# python pivot72.py