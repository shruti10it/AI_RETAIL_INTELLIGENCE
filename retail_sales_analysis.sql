-- ==========================================
-- AI RETAIL INTELLIGENCE PROJECT
-- COMPLETE SQL SALES ANALYSIS
-- ==========================================

-- STEP 1: SELECT DATABASE

USE ai_retail_intelligence;


-- STEP 2: CHECK TOTAL RECORDS

SELECT
    COUNT(*) AS TotalRecords
FROM retail_sales;


-- STEP 3: TOTAL SALES REVENUE

SELECT
    ROUND(SUM(Revenue), 2) AS TotalRevenue
FROM retail_sales
WHERE IsCancelled = 0;


-- STEP 4: TOTAL ORDERS

SELECT
    COUNT(DISTINCT InvoiceNo) AS TotalOrders
FROM retail_sales
WHERE IsCancelled = 0;


-- STEP 5: TOTAL CUSTOMERS

SELECT
    COUNT(DISTINCT CustomerID) AS TotalCustomers
FROM retail_sales
WHERE IsCancelled = 0;


-- STEP 6: TOP 10 SELLING PRODUCTS

SELECT
    Description,
    SUM(Quantity) AS TotalQuantity
FROM retail_sales
WHERE IsCancelled = 0
GROUP BY Description
ORDER BY TotalQuantity DESC
LIMIT 10;


-- STEP 7: TOP 10 COUNTRIES BY REVENUE

SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS TotalRevenue
FROM retail_sales
WHERE IsCancelled = 0
GROUP BY Country
ORDER BY TotalRevenue DESC
LIMIT 10;


-- STEP 8: MONTHLY SALES REVENUE

SELECT
    YearMonth,
    ROUND(SUM(Revenue), 2) AS MonthlyRevenue
FROM retail_sales
WHERE IsCancelled = 0
GROUP BY YearMonth
ORDER BY YearMonth;


-- STEP 9: AVERAGE ORDER VALUE

SELECT
    ROUND(
        SUM(Revenue) / NULLIF(COUNT(DISTINCT InvoiceNo), 0),
        2
    ) AS AverageOrderValue
FROM retail_sales
WHERE IsCancelled = 0;


-- STEP 10: TOP 10 CUSTOMERS

SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS CustomerRevenue
FROM retail_sales
WHERE IsCancelled = 0
AND CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY CustomerRevenue DESC
LIMIT 10;


-- STEP 11: COUNTRY-WISE ORDER COUNT

SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders
FROM retail_sales
WHERE IsCancelled = 0
GROUP BY Country
ORDER BY TotalOrders DESC
LIMIT 10;


-- STEP 12: CANCELLED ORDERS

SELECT
    COUNT(DISTINCT InvoiceNo) AS CancelledOrders
FROM retail_sales
WHERE IsCancelled = 1;


-- STEP 13: YEAR-WISE REVENUE

SELECT
    LEFT(YearMonth, 4) AS SalesYear,
    ROUND(SUM(Revenue), 2) AS YearlyRevenue
FROM retail_sales
WHERE IsCancelled = 0
GROUP BY LEFT(YearMonth, 4)
ORDER BY SalesYear;


-- ==========================================
-- PROJECT SQL ANALYSIS COMPLETED
-- ==========================================