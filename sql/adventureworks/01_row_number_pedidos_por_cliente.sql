-- Pedido del gerente: "Quiero ver los pedidos de los clientes 11000, 11001 y 11002, 
-- con el cliente, el ID del pedido y la fecha, ordenados por cliente y por fecha."

use AdventureWorks2025;
--ROW_NUMBER() OVER (PARTITION BY columna_grupo ORDER BY columna_orden)

-- Sales.SalesOrderHeader

select CustomerID, OrderID, OrderDate from Sales.SalesOrderHeader 
where CustomerID between 11000 and 11002
order by CustomerID and OrderDate