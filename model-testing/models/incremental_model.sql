MODEL (
  name vulcan_example.incremental_model,
  kind INCREMENTAL_BY_TIME_RANGE (
    time_column event_date
  ),
  owner 'example',
  start '2020-01-01',
  cron '@daily',
  grains [id, event_date],
  tags ('example', 'usage', 'events'),
  terms ('product.incremental_model', 'telemetry.events'),
  description 'Example incremental fact model used by the starter project',
  column_descriptions (
    id = 'Unique record identifier',
    item_id = 'Item identifier used for aggregation',
    event_date = 'Event date used as the incremental time column'
  ),
  column_tags (
    id = ('identifier', 'record'),
    item_id = ('identifier', 'foreign_key'),
    event_date = ('date', 'partition')
  ),
  column_terms (
    id = ('example.id', 'reference.id'),
    item_id = ('example.item_id', 'reference.item_id'),
    event_date = ('example.event_date', 'temporal.event_date')
  ),
  assertions (
    not_null(columns := (id, item_id, event_date)),
  ),
);

SELECT
  id,
  item_id,
  event_date::TIMESTAMP AS event_date,
FROM
  vulcan_example.seed_model
WHERE
  event_date BETWEEN @start_date AND @end_date
  