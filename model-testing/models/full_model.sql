MODEL (
  name vulcan_example.full_model,
  kind FULL,
  owner 'example',
  cron '@daily',
  grains (item_id),
  tags ('example', 'summary', 'orders'),
  terms ('product.full_model', 'example.summary'),
  description 'Example aggregate model built from the incremental starter model',
  column_descriptions (
    item_id = 'Identifier for the grouped item',
    num_orders = 'Count of distinct records aggregated into the full model'
  ),
  column_tags (
    item_id = ('identifier', 'grouping'),
    num_orders = ('metric', 'aggregate')
  ),
  column_terms (
    item_id = ('example.item_id', 'reference.item_id'),
    num_orders = ('example.num_orders', 'metric.num_orders')
  ),
  assertions (
    not_null(columns := (item_id)),
    forall(criteria := (item_id > 0))
  ),
);

SELECT
  item_id,
  COUNT(DISTINCT id) AS num_orders,
FROM
  vulcan_example.incremental_model
GROUP BY item_id
  