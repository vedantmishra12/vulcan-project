MODEL (
  name vulcan_example.seed_model,
  kind SEED (
    path '../seeds/seed_data.csv'
  ),
  owner 'example',
  columns (
    id INTEGER,
    item_id INTEGER,
    event_date TIMESTAMP
  ),
  grains [id, event_date],
  tags ('example', 'seed', 'reference'),
  terms ('product.seed_model', 'reference.seed_data'),
  description 'Example seed model used by the starter project',
  column_descriptions (
    id = 'Unique row identifier',
    item_id = 'Item identifier for the seed row',
    event_date = 'Seed row event date'
  ),
  column_tags (
    id = ('identifier', 'primary_key'),
    item_id = ('identifier', 'foreign_key'),
    event_date = ('date', 'reference')
  ),
  column_terms (
    id = ('example.id', 'reference.id'),
    item_id = ('example.item_id', 'reference.item_id'),
    event_date = ('example.event_date', 'temporal.event_date')
  )
);
  