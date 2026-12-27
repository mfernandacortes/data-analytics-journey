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
Pedido del gerente: "Quiero ver cuántos pedidos despachó cada transportista en cada país de nuestros 
clientes."

"""

# traer tablas:
sh=pd.read_sql("select ShipperID, CompanyName as Transportista from Shippers", engine)
c=pd.read_sql("select CustomerID, Country from Customers", engine)
o=pd.read_sql("select OrderID, CustomerID, ShipVia from Orders", engine)


# merge:
sh_o=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")
df=pd.merge(sh_o, c, on="CustomerID")

print(df)
# pivot:
informe=pd.pivot_table(
    df,
    index="Country",
    columns="Transportista",
    values="OrderID",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total"
)
print(informe)
