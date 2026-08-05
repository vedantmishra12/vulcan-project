import pandas as pd
from vulcan import model


@model(
    name='raw.historian_telemetry',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TANK_LOAD_ID',
    columns={
        'TIMESTAMP': 'TIMESTAMP',
        'PLANT': 'TEXT',
        'LINE': 'TEXT',
        'ASSET': 'TEXT',
        'SENSOR': 'TEXT',
        'VALUE': 'NUMBER',
        'TANK_LOAD_ID': 'TEXT',
        'RECIPE': 'TEXT',
        'SERIAL': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.HISTORIAN_TELEMETRY.',
    tags=("source", 'raw', "python"),
)
def historian_telemetry(context, **kwargs):
    """Materialize the RAW.HISTORIAN_TELEMETRY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."HISTORIAN_TELEMETRY"'
    )
