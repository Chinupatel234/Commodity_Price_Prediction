-- SQL analysis for commodities

-- View the most recent 10 records
SELECT Date, "NATURAL GAS", GOLD, "WTI CRUDE"
FROM commodities
ORDER BY Date DESC
LIMIT 10;

-- Calculate the Yearly Average Price for Gold
SELECT strftime('%Y', Date) AS Year,
ROUND(AVG(GOLD), 2) AS Avg_Gold_Price
FROM commodities
GROUP BY Year
ORDER BY Year DESC;

-- Find High Volatility Days for Oil
SELECT Date, "WTI CRUDE"
FROM commodities
WHERE "WTI CRUDE" > 100
ORDER BY Date DESC;

-- Count how many records we have per year
SELECT strftime('%Y', Date) AS Year,
COUNT(*) AS Trading_Days
FROM commodities
GROUP BY Year;
