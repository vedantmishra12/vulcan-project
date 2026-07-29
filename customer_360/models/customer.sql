MODEL (
  name customer_360.customer,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (c_custkey),
  tags ('tpch', 'customer', 'dimension'),
  terms ('customer.dimension', 'tpch.customer'),
  description 'Customer dimension model built from TPCH raw customer table',

  column_descriptions (
    c_custkey = 'Unique identifier for the customer',
    c_name = 'Name of the customer',
    c_address = 'Address of the customer',
    c_nationkey = 'Identifier for the customer nation',
    c_phone = 'Customer phone number',
    c_acctbal = 'Customer account balance',
    c_mktsegment = 'Market segment associated with the customer',
    c_comment = 'Additional customer information or comments'
  ),

  column_tags (
    c_custkey = ('identifier', 'customer'),
    c_name = ('customer', 'name'),
    c_address = ('customer', 'address'),
    c_nationkey = ('identifier', 'nation'),
    c_phone = ('customer', 'contact'),
    c_acctbal = ('customer', 'financial'),
    c_mktsegment = ('customer', 'segment'),
    c_comment = ('customer', 'description')
  ),

  column_terms (
    c_custkey = ('customer.customer_id', 'tpch.customerkey'),
    c_name = ('customer.name'),
    c_address = ('customer.address'),
    c_nationkey = ('customer.nation_id'),
    c_phone = ('customer.phone'),
    c_acctbal = ('customer.account_balance'),
    c_mktsegment = ('customer.market_segment'),
    c_comment = ('customer.comment')
  ),

  assertions (
    not_null(columns := (c_custkey)),
    forall(criteria := (c_custkey > 0))
  ),
);

SELECT
  C_CUSTKEY AS c_custkey,
  C_NAME AS c_name,
  C_ADDRESS AS c_address,
  C_NATIONKEY AS c_nationkey,
  C_PHONE AS c_phone,
  C_ACCTBAL AS c_acctbal,
  C_MKTSEGMENT AS c_mktsegment,
  C_COMMENT AS c_comment
FROM TPCH_DEV.RAW.CUSTOMER;