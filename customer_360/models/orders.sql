MODEL (
  name customer_360.orders,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (o_orderkey),
  tags ('tpch', 'orders', 'fact'),
  terms ('tpch.orders', 'sales.order'),
  description 'Orders fact table capturing order-level information including customer, price, status, and priority',

  column_descriptions (
    o_orderkey = 'Unique identifier for the order',
    o_custkey = 'Identifier for the customer placing the order',
    o_orderstatus = 'Status of the order',
    o_totalprice = 'Total order price',
    o_orderdate = 'Date when the order was placed',
    o_orderpriority = 'Priority level of the order',
    o_clerk = 'Clerk responsible for processing the order',
    o_shippriority = 'Shipping priority of the order',
    o_comment = 'Additional comments about the order'
  ),

  column_tags (
    o_orderkey = ('identifier', 'order'),
    o_custkey = ('identifier', 'customer'),
    o_totalprice = ('financial', 'metric'),
    o_orderdate = ('date'),
    o_orderstatus = ('status')
  ),

  column_terms (
    o_orderkey = 'order.id',
    o_custkey = 'customer.id',
    o_totalprice = 'sales.order_amount',
    o_orderdate = 'order.date',
    o_orderstatus = 'order.status'
  ),

  assertions (
    not_null(columns := (o_orderkey)),
    unique_values(columns := (o_orderkey)),
    forall(criteria := (o_totalprice >= 0))
  )
);

SELECT
  O_ORDERKEY AS o_orderkey,
  O_CUSTKEY AS o_custkey,
  O_ORDERSTATUS AS o_orderstatus,
  O_TOTALPRICE AS o_totalprice,
  O_ORDERDATE AS o_orderdate,
  O_ORDERPRIORITY AS o_orderpriority,
  O_CLERK AS o_clerk,
  O_SHIPPRIORITY AS o_shippriority,
  O_COMMENT AS o_comment
FROM TPCH_DEV.RAW.ORDERS
WHERE
  O_ORDERKEY IS NOT NULL;