MODEL (
  name model.performance,
  kind VIEW,
  grains (customer_performance_key)
);

SELECT
  c.c_custkey,
  c.c_name,
  c.c_mktsegment,
  o.o_orderdate,
  CONCAT(c.c_custkey::TEXT, '_', o.o_orderdate::TEXT) AS customer_performance_key,
  COUNT(DISTINCT o.o_orderkey) AS total_transactions,
  SUM(l.l_extendedprice * (1 - l.l_discount)) AS total_sales_amount,
  COUNT(DISTINCT o.o_custkey) AS unique_customers
FROM tpch_dev.raw.customer AS c
LEFT JOIN tpch_dev.raw.orders AS o
  ON c.c_custkey = o.o_custkey
LEFT JOIN tpch_dev.raw.lineitem AS l
  ON o.o_orderkey = l.l_orderkey
GROUP BY 
  c.c_custkey, 
  c.c_name, 
  c.c_mktsegment, 
  o.o_orderdate;