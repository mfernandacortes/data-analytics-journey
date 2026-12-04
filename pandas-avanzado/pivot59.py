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
la gerencia quiere ver cuántos pedidos (OrderID) despachó cada transportista (CompanyName, en columnas) 
a cada país de envío (ShipCountry de Orders, en filas).

"""

# traer tablas:
sh=pd.read_sql("select ShipperID, CompanyName from Shippers", engine)
o=pd.read_sql("select OrderID, ShipVia, ShipCountry from Orders", engine)

# merge:
df=pd.merge(sh, o, left_on="ShipperID", right_on="ShipVia")
print(df)
# pivot:


"""
python pivot59.py

"""