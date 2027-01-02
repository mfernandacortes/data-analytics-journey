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
Pedido del gerente: "Quiero ver cuánta plata vendimos a cada país de nuestros clientes con cada 
transportista."

"""

# traer tablas:
su=pd.read_sql("select ShipperID, CompanyName from Shippers", engine)
c=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, CustomerID, ShipVia from Orders", engine)
od=pd.read_sql("select OrderID, Quantity, UnitPrice, Discount from [Order Details]", engine)


# merge:
df=(
   su.merge(o, left_on="ShipperID", right_on="ShipVia")
     .merge(c, on="CustomerID")
     .merge(od, on="OrderID")

)
print(df)

# calcular monto:
df["monto"]=df["Quantity"] * df["UnitPrice"] * (1 - df["Discount"])

# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns="CompanyName",
    values="monto",
    aggfunc="sum",
    margins=True,
    margins_name="Total"
)
print(informe.round(2))
