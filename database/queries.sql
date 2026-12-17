
-- 1. Total number of Airbnb listings
SELECT COUNT(*) AS total_listings
FROM listings;


-- 2. Average price by room type
SELECT
    room_type,
    ROUND(AVG(price), 2) AS average_price
FROM listings
GROUP BY room_type
ORDER BY average_price DESC;


-- 3. Number of listings in each neighbourhood
SELECT
    neighbourhood,
    COUNT(*) AS total_listings
FROM listings
GROUP BY neighbourhood
ORDER BY total_listings DESC
LIMIT 10;


-- 4. Top 10 expensive neighbourhoods
SELECT
    neighbourhood,
    ROUND(AVG(price), 2) AS average_price,
    COUNT(*) AS listing_count
FROM listings
GROUP BY neighbourhood
HAVING COUNT(*) >= 3
ORDER BY average_price DESC
LIMIT 10;


-- 5. Average availability by room type
SELECT
    room_type,
    ROUND(AVG(availability_365), 2) AS average_availability
FROM listings
GROUP BY room_type
ORDER BY average_availability DESC;


-- 6. Top 10 most reviewed listings
SELECT
    name,
    neighbourhood,
    room_type,
    number_of_reviews,
    price
FROM listings
ORDER BY number_of_reviews DESC
LIMIT 10;
