/* ============================================
   Second-hand Car Dealer Analysis using SQL
   ============================================ */

/* 1. Create Database */
CREATE DATABASE CarDealer;
USE CarDealer;

/* 2. Create Table */
CREATE TABLE cars (
    car_id INT PRIMARY KEY,
    brand VARCHAR(50),
    model VARCHAR(50),
    year INT,
    fuel_type VARCHAR(20),
    transmission VARCHAR(20),
    price INT,
    kilometers_driven INT,
    seller_type VARCHAR(20),
    city VARCHAR(50),
    sale_date DATE
);

/* 3. Insert Data */
INSERT INTO cars VALUES
(1,'Maruti','Swift',2018,'Petrol','Manual',450000,40000,'Dealer','Delhi','2023-01-10'),
(2,'Hyundai','i20',2019,'Diesel','Manual',550000,30000,'Dealer','Mumbai','2023-02-15'),
(3,'Honda','City',2017,'Petrol','Automatic',650000,50000,'Dealer','Delhi','2023-03-20'),
(4,'Toyota','Innova',2016,'Diesel','Manual',900000,70000,'Dealer','Chennai','2023-02-25'),
(5,'Maruti','Baleno',2020,'Petrol','Manual',600000,20000,'Dealer','Delhi','2023-04-05'),
(6,'Hyundai','Creta',2019,'Diesel','Automatic',950000,35000,'Dealer','Mumbai','2023-05-18'),
(7,'Honda','Amaze',2018,'Petrol','Manual',500000,45000,'Dealer','Pune','2023-06-12'),
(8,'Toyota','Fortuner',2017,'Diesel','Automatic',1800000,60000,'Dealer','Delhi','2023-07-08'),
(9,'Mahindra','XUV500',2016,'Diesel','Manual',750000,80000,'Dealer','Chandigarh','2023-08-10'),
(10,'Tata','Nexon',2021,'Petrol','Manual',850000,15000,'Dealer','Mumbai','2023-09-05');

/* ============================================
   DATA ANALYSIS QUERIES
   ============================================ */

/* 4. Total Cars Sold */
SELECT COUNT(*) AS total_cars_sold
FROM cars;

/* 5. Total Revenue */
SELECT SUM(price) AS total_revenue
FROM cars;

/* 6. Average Car Price */
SELECT AVG(price) AS average_price
FROM cars;

/* 7. Sales by Fuel Type */
SELECT fuel_type, COUNT(*) AS cars_sold, AVG(price) AS avg_price
FROM cars
GROUP BY fuel_type;

/* 8. Sales by City */
SELECT city, COUNT(*) AS cars_sold, SUM(price) AS revenue
FROM cars
GROUP BY city
ORDER BY revenue DESC;

/* 9. Price Range Analysis */
SELECT
    CASE
        WHEN price < 500000 THEN 'Low Price'
        WHEN price BETWEEN 500000 AND 1000000 THEN 'Medium Price'
        ELSE 'High Price'
    END AS price_category,
    COUNT(*) AS number_of_cars
FROM cars
GROUP BY price_category;

/* 10. Top 5 Expensive Cars */
SELECT brand, model, price
FROM cars
ORDER BY price DESC
LIMIT 5;

/* 11. Cars by Transmission */
SELECT transmission, COUNT(*) AS total_cars
FROM cars
GROUP BY transmission;

/* 12. Monthly Sales */
SELECT MONTH(sale_date) AS month, COUNT(*) AS cars_sold, SUM(price) AS revenue
FROM cars
GROUP BY month
ORDER BY month;

/* 13. Average Price by Brand */
SELECT brand, AVG(price) AS avg_price
FROM cars
GROUP BY brand
ORDER BY avg_price DESC;
