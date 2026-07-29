MODEL (
  name customer_360.lineitem,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (l_orderkey, l_linenumber),
  tags ('tpch', 'lineitem', 'fact'),
  terms ('tpch.lineitem', 'sales.transaction'),
  description 'Line item fact table capturing detailed order-level transactions including pricing, quantity, discount, and shipping information',

  column_descriptions (
    l_orderkey = 'Identifier for the order',
    l_linenumber = 'Line number within the order',
    l_partkey = 'Identifier for the product/part',
    l_suppkey = 'Identifier for the supplier',
    l_quantity = 'Quantity of items ordered',
    l_extendedprice = 'Total price before discount and tax',
    l_discount = 'Discount applied to the line item',
    l_tax = 'Tax applied to the line item',
    l_returnflag = 'Return status flag',
    l_linestatus = 'Current status of the line item',
    l_shipdate = 'Date when the item was shipped',
    l_commitdate = 'Date when the order was committed',
    l_receiptdate = 'Date when the item was received',
    l_shipinstruct = 'Shipping instructions',
    l_shipmode = 'Mode of shipping',
    l_comment = 'Additional comments'
  ),

  column_tags (
    l_orderkey = ('identifier', 'order'),
    l_linenumber = ('identifier', 'line'),
    l_partkey = ('identifier', 'product'),
    l_suppkey = ('identifier', 'supplier'),
    l_quantity = ('metric'),
    l_extendedprice = ('financial', 'metric'),
    l_discount = ('metric'),
    l_tax = ('metric')
  ),

  column_terms (
    l_orderkey = 'order.id',
    l_linenumber = 'order.line_number',
    l_partkey = 'product.id',
    l_suppkey = 'supplier.id',
    l_quantity = 'sales.quantity',
    l_extendedprice = 'sales.gross_amount',
    l_discount = 'sales.discount',
    l_tax = 'sales.tax'
  ),

  assertions (
    not_null(columns := (l_orderkey, l_linenumber)),
    forall(criteria := (l_quantity >= 0)),
    forall(criteria := (l_extendedprice >= 0))
  )
);

SELECT
  L_ORDERKEY AS l_orderkey,
  L_LINENUMBER AS l_linenumber,
  L_PARTKEY AS l_partkey,
  L_SUPPKEY AS l_suppkey,
  L_QUANTITY AS l_quantity,
  L_EXTENDEDPRICE AS l_extendedprice,
  L_DISCOUNT AS l_discount,
  L_TAX AS l_tax,
  L_RETURNFLAG AS l_returnflag,
  L_LINESTATUS AS l_linestatus,
  L_SHIPDATE AS l_shipdate,
  L_COMMITDATE AS l_commitdate,
  L_RECEIPTDATE AS l_receiptdate,
  L_SHIPINSTRUCT AS l_shipinstruct,
  L_SHIPMODE AS l_shipmode,
  L_COMMENT AS l_comment
FROM TPCH_DEV.RAW.LINEITEM
WHERE
  L_ORDERKEY IS NOT NULL
  AND L_LINENUMBER IS NOT NULL;