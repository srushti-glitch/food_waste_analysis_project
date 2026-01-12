
CREATE TABLE food_waste (
    id INT AUTO_INCREMENT PRIMARY KEY,
    restaurant_id VARCHAR(10),
    city VARCHAR(50),
    food_type VARCHAR(50),
    quantity_kg FLOAT,
    time_of_day VARCHAR(20),
    day_of_week VARCHAR(20)
);
