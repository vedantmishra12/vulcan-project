import pandas as pd
from vulcan import model


@model(
    name='raw.dim_measurement',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='DEVICE_ID',
    columns={
        'DEVICE_ID': 'TEXT',
        'OPERATOR': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.DIM_MEASUREMENT.',
    tags=("source", 'raw', "python"),
)
def dim_measurement(context, **kwargs):
    """Materialize the RAW.DIM_MEASUREMENT source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."DIM_MEASUREMENT"'
    )
