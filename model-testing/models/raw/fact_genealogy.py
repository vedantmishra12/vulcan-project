import pandas as pd
from vulcan import model


@model(
    name='raw.fact_genealogy',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='RACK_ID',
    columns={
        'WORK_ORDER': 'TEXT',
        'HEAT_LOT': 'TEXT',
        'RACK_ID': 'TEXT',
        'TANK_LOAD_ID': 'TEXT',
        'OVEN_BATCH': 'TEXT',
        'SERIAL': 'TEXT',
        'EVENT_TIMESTAMP': 'TIMESTAMP',
    },
    description='Python FULL model that materializes all rows from RAW.FACT_GENEALOGY.',
    tags=("source", 'raw', "python"),
)
def fact_genealogy(context, **kwargs):
    """Materialize the RAW.FACT_GENEALOGY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."FACT_GENEALOGY"'
    )
