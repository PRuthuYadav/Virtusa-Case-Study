SELECT DATE_FORMAT(o.date, '%Y-%m') AS month,
       SUM(p.price * oi.quantity) AS revenue
FROM Orders o
JOIN Order_Items oi ON o.order_id = oi.order_id
JOIN Products p ON oi.product_id = p.product_id
GROUP BY DATE_FORMAT(o.date, '%Y-%m')
ORDER BY month;
