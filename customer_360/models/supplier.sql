MODEL (
  name customer_360.supplier,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (s_suppkey),
  tags ('tpch', 'supplier', 'dimension', 'supply_chain'),
  terms ('tpch.supplier', 'procurement.supplier'),
  description 'Supplier dimension table containing supplier master data including contact details, geography linkage, and financial balance',

  column_descriptions (
    s_suppkey = 'Unique identifier for the supplier',
    s_name = 'Name of the supplier',
    s_address = 'Address of the supplier',
    s_nationkey = 'Foreign key referencing nation',
    s_phone = 'Supplier contact phone number',
    s_acctbal = 'Account balance of the supplier (can be negative or positive)',
    s_comment = 'Additional descriptive comments about the supplier'
  ),

  column_tags (
    s_suppkey = ('identifier', 'supplier'),
    s_name = ('supplier', 'name'),
    s_address = ('supplier', 'address'),
    s_nationkey = ('identifier', 'nation'),
    s_phone = ('contact'),
    s_acctbal = ('financial'),
    s_comment = ('metadata')
  ),

  column_terms (
    s_suppkey = ('supplier.id'),
    s_name = ('supplier.name'),
    s_nationkey = ('supplier.nation_id'),
    s_acctbal = ('finance.account_balance')
  ),

  assertions (
    not_null(columns := (s_suppkey)),
    unique_values(columns := (s_suppkey))
  )
);

SELECT
  S_SUPPKEY AS s_suppkey,
  S_NAME AS s_name,
  S_ADDRESS AS s_address,
  S_NATIONKEY AS s_nationkey,
  S_PHONE AS s_phone,
  S_ACCTBAL AS s_acctbal,
  S_COMMENT AS s_comment
FROM TPCH_DEV.RAW.SUPPLIER
WHERE
  S_SUPPKEY IS NOT NULL;