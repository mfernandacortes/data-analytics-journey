-- Pedido del gerente: "Quiero ver los pedidos de los clientes 11000, 11001 y 11002, numerados según 
-- el orden en que compró cada uno (1.º, 2.º, 3.º...), con el cliente, la fecha y ese número."

use AdventureWorks2025;
--ROW_NUMBER() OVER (PARTITION BY columna_grupo ORDER BY columna_orden)

WITH pedidos_cliente AS (
    SELECT 
        c.CustomerID, c.CompanyName,
        o.OrderID,
        o.OrderDate
    FROM Customers c
    JOIN Orders o ON c.CustomerID = o.CustomerID
)
SELECT 
    CustomerID, CompanyName,
    OrderID, OrderDate,
    LAG(OrderDate) OVER (PARTITION BY CustomerID ORDER BY OrderDate) as pedido_anterior,
    DATEDIFF(day, 
        LAG(OrderDate) OVER (PARTITION BY CustomerID ORDER BY OrderDate), 
        OrderDate) as dias_entre_pedidos
FROM pedidos_cliente
ORDER BY CustomerID, OrderDate
