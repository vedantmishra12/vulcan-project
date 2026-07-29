MODEL (
  name customer_360.partsupp,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (ps_partkey, ps_suppkey),
  tags ('tpch', 'partsupp', 'bridge'),
  description 'Bridge table between part and supplier',

  column_descriptions (
    ps_partkey = 'Part identifier',
    ps_suppkey = 'Supplier identifier',
    ps_availqty = 'Available quantity',
    ps_supplycost = 'Supply cost',
    ps_comment = 'Comments'
  ),

  column_tags (
    ps_partkey = ('identifier'),
    ps_suppkey = ('identifier'),
    ps_availqty = ('metric'),
    ps_supplycost = ('metric')
  ),

  column_terms (
    ps_partkey = 'product.id',
    ps_suppkey = 'supplier.id',
    ps_availqty = 'supply.quantity',
    ps_supplycost = 'supply.cost'
  )

  
);

SELECT
  PS_PARTKEY ,
  PS_SUPPKEY ,
  PS_AVAILQTY ,
  PS_SUPPLYCOST,
  PS_COMMENT 
FROM TPCH_DEV.RAW.PARTSUPP
WHERE
  PS_PARTKEY IS NOT NULL
  AND PS_SUPPKEY IS NOT NULL;