MODEL (
  name customer_360.geography,
  kind FULL,
  owner 'vedantmishratmdcio',
  cron '@daily',
  grains (n_nationkey),
  tags ('tpch', 'geography', 'dimension'),
  terms ('geography.dimension', 'tpch.region', 'tpch.nation'),
  description 'Geography dimension combining nation and region',

  column_descriptions (
    n_nationkey = 'Unique identifier for nation',
    n_name = 'Nation name',
    r_regionkey = 'Region identifier',
    r_name = 'Region name'
  ),

  column_tags (
    n_nationkey = ('identifier'),
    r_regionkey = ('identifier')
  ),

  column_terms (
    n_nationkey = ('geography.nation_id'),
    r_regionkey = ('geography.region_id')
  ),

  assertions (
    not_null(columns := (n_nationkey, r_regionkey))
  ),
);

SELECT
  n.N_NATIONKEY AS n_nationkey,
  n.N_NAME AS n_name,
  r.R_REGIONKEY AS r_regionkey,
  r.R_NAME AS r_name
FROM TPCH_DEV.RAW.NATION n
JOIN TPCH_DEV.RAW.REGION r
  ON n.N_REGIONKEY = r.R_REGIONKEY
WHERE
  n.N_NATIONKEY IS NOT NULL
  AND r.R_REGIONKEY IS NOT NULL;