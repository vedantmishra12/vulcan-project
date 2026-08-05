import pandas as pd
from vulcan import model


@model(
    name='raw.fact_chemistry',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TANK_LOAD_ID',
    columns={
        'TANK_LOAD_ID': 'TEXT',
        'EVENT_TIMESTAMP': 'TIMESTAMP',
        'ANALYTE': 'TEXT',
        'CHEM_VALUE': 'NUMBER',
        'CHEMISTRY_KEY': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.FACT_CHEMISTRY.',
    tags=("source", 'raw', "python"),
)
def fact_chemistry(context, **kwargs):
    """Materialize the RAW.FACT_CHEMISTRY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."FACT_CHEMISTRY"'
    )
