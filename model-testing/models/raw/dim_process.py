import pandas as pd
from vulcan import model


@model(
    name='raw.dim_process',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='ASSET',
    columns={
        'ASSET': 'TEXT',
        'SENSOR': 'TEXT',
        'RECIPE': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.DIM_PROCESS.',
    tags=("source", 'raw', "python"),
)
def dim_process(context, **kwargs):
    """Materialize the RAW.DIM_PROCESS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."DIM_PROCESS"'
    )
