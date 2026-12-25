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
Pedido del gerente: "Quiero ver cuántos pedidos despachó cada transportista en cada año."

"""

# traer tablas:
sh=pd.read_sql("select ShipperID, CompanyName from Shippers", engine)
o=pd.read_sql("select OrderID, ShipVia, OrderDate from Orders", engine)


# merge:
df=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")

# año:
df["anio"]=df["OrderDate"].dt.year

# pivot:
informe=pd.pivot_table(
    df,
    index=["ShipperID", "CompanyName"],
    columns="anio",
    values="OrderID",
    aggfunc="count",
    fill_value=0,
    margins=True,
    margins_name="Total"

)

print(informe)

# confirmar porque falta un pedido:
print(o[o["ShipVia"].isna()])

# python pivot78.py