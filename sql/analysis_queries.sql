-- Total waste per city
SELECT city, SUM(quantity_kg) AS total_waste
FROM food_waste
GROUP BY city;

-- Peak waste time
SELECT time_of_day, SUM(quantity_kg) AS waste
FROM food_waste
GROUP BY time_of_day
ORDER BY waste DESC;

-- Restaurant-wise waste
SELECT restaurant_id, SUM(quantity_kg) AS waste
FROM food_waste
GROUP BY restaurant_id;

