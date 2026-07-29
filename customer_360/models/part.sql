MODEL (
  name customer_360.part,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (p_partkey),
  tags ('tpch', 'part', 'dimension', 'product'),
  terms ('tpch.part', 'product.dimension'),
  description 'Product (Part) dimension containing details about items including brand, manufacturer, size, type, and pricing',

  column_descriptions (
    p_partkey = 'Unique identifier for the product/part',
    p_name = 'Name of the product',
    p_mfgr = 'Manufacturer of the product',
    p_brand = 'Brand of the product',
    p_type = 'Type/category of the product',
    p_size = 'Size specification of the product',
    p_container = 'Packaging/container type',
    p_retailprice = 'Retail price of the product',
    p_comment = 'Additional comments about the product'
  ),

  column_tags (
    p_partkey = ('identifier', 'product'),
    p_name = ('product', 'name'),
    p_mfgr = ('product', 'manufacturer'),
    p_brand = ('product', 'brand'),
    p_type = ('product', 'category'),
    p_size = ('attribute'),
    p_container = ('attribute'),
    p_retailprice = ('financial', 'metric'),
    p_comment = ('metadata')
  ),

  column_terms (
    p_partkey = 'product.id',
    p_name = 'product.name',
    p_mfgr = 'product.manufacturer',
    p_brand = 'product.brand',
    p_type = 'product.type',
    p_size = 'product.size',
    p_container = 'product.container',
    p_retailprice = 'product.retail_price',
    p_comment = 'product.comment'
  ),

  assertions (
    not_null(columns := (p_partkey)),
    unique_values(columns := (p_partkey)),
    forall(criteria := (p_retailprice >= 0))
  )
);

SELECT
  P_PARTKEY AS p_partkey,
  P_NAME AS p_name,
  P_MFGR AS p_mfgr,
  P_BRAND AS p_brand,
  P_TYPE AS p_type,
  P_SIZE AS p_size,
  P_CONTAINER AS p_container,
  P_RETAILPRICE AS p_retailprice,
  P_COMMENT AS p_comment
FROM TPCH_DEV.RAW.PART
WHERE
  P_PARTKEY IS NOT NULL;