-- Advanced Analysis:
-- Compare neighborhood median and average nightly prices
-- using SQL window functions

WITH ranked_prices AS (
    SELECT
        neighbourhood,
        price,
        ROW_NUMBER() OVER (
            PARTITION BY neighbourhood
            ORDER BY price
        ) AS row_num,
        COUNT(*) OVER (
            PARTITION BY neighbourhood
        ) AS total_listings
    FROM listings
    WHERE price > 0
),

neighborhood_stats AS (
    SELECT
        neighbourhood,
        MAX(total_listings) AS total_listings,
        ROUND(AVG(price), 2) AS avg_price,
        ROUND(AVG(
            CASE
                WHEN row_num IN (
                    (total_listings + 1) / 2,
                    (total_listings + 2) / 2
                )
                THEN price
            END
        ), 2) AS median_price
    FROM ranked_prices
    GROUP BY neighbourhood
)

SELECT
    neighbourhood,
    total_listings,
    avg_price,
    median_price,
    ROUND(avg_price - median_price, 2) AS mean_median_gap
FROM neighborhood_stats
WHERE total_listings >= 20
ORDER BY median_price DESC
LIMIT 10;
