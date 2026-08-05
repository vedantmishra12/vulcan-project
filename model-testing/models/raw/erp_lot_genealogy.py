import pandas as pd
from vulcan import model


@model(
    name='raw.erp_lot_genealogy',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='RACK_ID',
    columns={
        'WORK_ORDER': 'TEXT',
        'PLANT': 'TEXT',
        'LINE': 'TEXT',
        'DATE': 'DATE',
        'PRODUCT': 'TEXT',
        'REVISION': 'TEXT',
        'QTY': 'NUMBER',
        'CELL': 'TEXT',
        'HEAT_LOT': 'TEXT',
        'SUPPLIER': 'TEXT',
        'RACK_ID': 'TEXT',
        'TANK': 'TEXT',
        'TANK_LOAD_ID': 'TEXT',
        'OVEN_BATCH': 'TEXT',
        'RELEASE_LOT': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.ERP_LOT_GENEALOGY.',
    tags=("source", 'raw', "python"),
)
def erp_lot_genealogy(context, **kwargs):
    """Materialize the RAW.ERP_LOT_GENEALOGY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."ERP_LOT_GENEALOGY"'
    )
