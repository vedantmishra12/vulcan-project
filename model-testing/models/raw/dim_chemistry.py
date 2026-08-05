import pandas as pd
from vulcan import model


@model(
    name='raw.dim_chemistry',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='BATH',
    columns={
        'BATH': 'TEXT',
        'ANALYTE': 'TEXT',
        'LCL': 'FLOAT',
        'UCL': 'FLOAT',
    },
    description='Python FULL model that materializes all rows from RAW.DIM_CHEMISTRY.',
    tags=("source", 'raw', "python"),
)
def dim_chemistry(context, **kwargs):
    """Materialize the RAW.DIM_CHEMISTRY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."DIM_CHEMISTRY"'
    )
