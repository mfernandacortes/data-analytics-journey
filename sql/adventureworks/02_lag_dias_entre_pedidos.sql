--Pedido del gerente: "Quiero ver, para cada pedido de los clientes 11000 a 11002, cuántos días 
--pasaron desde el pedido anterior del mismo cliente."

-- Se utiliza la herramienta LAG pero recordando que: un alias no se puede utilizar dentro de un 
-- mismo SELECT, por lo tanto, haría falta en este caso utilizar CTE para no repetir código:

use AdventureWorks2025;
select SalesOrderID, CustomerID, OrderDate,
LAG(OrderDate) OVER(PARTITION BY CustomerID ORDER BY OrderDate) as PedidoAnterior,
DATEDIFF(day, LAG(OrderDate) OVER(PARTITION BY CustomerID ORDER BY OrderDate), OrderDate) as Dias
from Sales.SalesOrderHeader
WHERE CustomerID between 11000 and 11002
ORDER BY CustomerID, OrderDate;