--Pedido del gerente: "Quiero ver, para cada pedido de los clientes 11000 a 11002, cuántos días 
--pasaron desde el pedido anterior del mismo cliente."

use AdventureWorks2025;
select SalesOrderID, CustomerID, OrderDate,
LAG(OrderDate) OVER(PARTITION BY CustomerID ORDER BY OrderDate) as PedidoAnterior
from Sales.SalesOrderHeader
WHERE CustomerID between 11000 and 11002
ORDER BY CustomerID, OrderDate;