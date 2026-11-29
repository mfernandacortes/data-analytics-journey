import pandas as pd
from sqlalchemy import create_engine 

# conexión, descomentar según de donde trabaje, por defecto es la de escritorio
engine = create_engine( 
    # ESCRITORIO:
     "mssql+pyodbc://FERCHUSERVER/AdventureWorks2025?driver=SQL+Server&trusted_connection=yes"
    # NOTEBOOK:
    # "mssql+pyodbc://.\\SQLEXPRESS/AdventureWorks2025?driver=SQL+Server&trusted_connection=yes"

)

"""
CONSIGNA:
En la comparación de enero a junio de 2024 contra 2025, el monto de junio de 2025
es muy bajo (unos 47.491) frente a los otros meses. La gerencia quiere saber si
eso se debe a que el mes está incompleto o a que no hubo ventas de bicicletas.
Ya se comprobó que junio de 2025 va del 1 al 29 de junio, con 2.047 líneas de pedido
y un monto máximo por línea de 159.
"""

# traer tablas:
o=pd.read_sql("select SalesOrderID, OrderDate from Sales.SalesOrderHeader", engine)
sod=pd.read_sql("select SalesOrderID, OrderQty, UnitPrice, UnitPriceDiscount from Sales.SalesOrderDetail", engine)

# merge:
df=pd.merge(o, sod, on="SalesOrderID")

# calcular monto:
df["monto"]=df["OrderQty"] * df["UnitPrice"] * (1 - df["UnitPriceDiscount"])

# año y mes:
df["anio"]=df["OrderDate"].dt.year
df["mes"]=df["OrderDate"].dt.month
print(df)

# pivot:


"""
python 08_comparativo_ventas2.py

"""