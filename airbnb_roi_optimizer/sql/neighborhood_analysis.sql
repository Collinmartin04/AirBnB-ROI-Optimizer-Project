
-- Nashville Airbnb Neighborhood Analysis
-- Compare average nightly listing prices
-- across neighborhoods with at least 20 listings

SELECT
    neighbourhood,
    COUNT(*) AS total_listings,
    ROUND(AVG(price), 2) AS avg_nightly_price,
    ROUND(MIN(price), 2) AS min_price,
    ROUND(MAX(price), 2) AS max_price
FROM listings
GROUP BY neighbourhood
HAVING COUNT(*) >= 20
ORDER BY avg_nightly_price DESC
LIMIT 10;
