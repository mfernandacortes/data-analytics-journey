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
La gerencia quiere ver cuántos productos (ProductID) tiene cada categoría (CategoryName, en filas) y 
cuántos están discontinuados o no (Discontinued, en columnas).

"""
# =  ==  !=  [  ]  (  )  {  }  "  '  ,  .  :  _  *  &  |  >  <  >=  <=
# traer tablas:
ca=pd.read_sql("select CategoryID, CategoryName from Categories", engine)
p=pd.read_sql("select ProductID, CategoryID, ProductName, Discontinued from Products", engine)

# merge:
df=pd.merge(ca, p, on="CategoryID")

print(df)


# pivot:
informe = pd.pivot_table(
    df,
    index= "CategoryName",
    columns= "Discontinued",
    values= "ProductID",
    aggfunc= "count",
    fill_value= 0
)

print(informe)

"""
python pivot60.py

"""