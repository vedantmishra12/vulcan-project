import pandas as pd
from vulcan import model


@model(
    name='raw.dim_spec',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='CHARACTERISTIC_CODE',
    columns={
        'CHARACTERISTIC_CODE': 'TEXT',
        'LSL': 'FLOAT',
        'USL': 'FLOAT',
        'NOMINAL': 'FLOAT',
    },
    description='Python FULL model that materializes all rows from RAW.DIM_SPEC.',
    tags=("source", 'raw', "python"),
)
def dim_spec(context, **kwargs):
    """Materialize the RAW.DIM_SPEC source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."DIM_SPEC"'
    )
