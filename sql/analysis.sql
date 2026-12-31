-- Table: shipments (data/shipments.csv). Standard SQL, tested on SQLite.

-- 1. Late deliveries by warehouse choice
SELECT Source, COUNT(*) AS shipments,
       ROUND(100.0 * AVG(IsLate), 1) AS late_rate_pct,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS shipment_share_pct,
       ROUND(100.0 * SUM(IsLate) / SUM(SUM(IsLate)) OVER (), 1) AS late_share_pct
FROM shipments GROUP BY Source;

-- 2. Five worst states with at least 100 shipments
SELECT State, COUNT(*) AS shipments, ROUND(100.0 * AVG(IsLate), 1) AS late_rate_pct,
       ROUND(100.0 * AVG(CASE WHEN Source = 'Farther warehouse' THEN 1 ELSE 0 END), 1) AS farther_pct
FROM shipments GROUP BY State HAVING COUNT(*) >= 100
ORDER BY AVG(IsLate) DESC LIMIT 5;

-- 3. What if half of the farther shipments moved to the nearest warehouse?
WITH base AS (
  SELECT State, Carrier, Service, AVG(IsLate) AS late_rate, AVG(ShippingCost) AS cost
  FROM shipments WHERE Source = 'Nearest warehouse' GROUP BY State, Carrier, Service
), overall AS (
  SELECT AVG(IsLate) AS late_rate, AVG(ShippingCost) AS cost
  FROM shipments WHERE Source = 'Nearest warehouse'
)
SELECT ROUND(0.5 * SUM(s.IsLate - COALESCE(b.late_rate, o.late_rate))) AS late_avoided,
       ROUND(0.5 * SUM(s.ShippingCost - COALESCE(b.cost, o.cost))) AS cost_saved
FROM shipments s CROSS JOIN overall o
LEFT JOIN base b ON b.State = s.State AND b.Carrier = s.Carrier AND b.Service = s.Service
WHERE s.Source = 'Farther warehouse';
