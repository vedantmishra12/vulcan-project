import pandas as pd
from vulcan import model


@model(
    name='raw.lot_genealogy',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TANK_LOAD_ID',
    columns={
        'WORK_ORDER': 'TEXT',
        'PRODUCT': 'TEXT',
        'REVISION': 'TEXT',
        'PLANT': 'TEXT',
        'LINE': 'TEXT',
        'CELL': 'TEXT',
        'SUPPLIER': 'TEXT',
        'HEAT_LOT': 'TEXT',
        'TANK_LOAD_ID': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.LOT_GENEALOGY.',
    tags=("source", 'raw', "python"),
)
def lot_genealogy(context, **kwargs):
    """Materialize the RAW.LOT_GENEALOGY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."LOT_GENEALOGY"'
    )
