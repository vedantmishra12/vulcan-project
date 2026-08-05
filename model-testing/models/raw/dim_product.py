import pandas as pd
from vulcan import model


@model(
    name='raw.dim_product',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='PRODUCT',
    columns={
        'PRODUCT': 'TEXT',
        'REVISION': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.DIM_PRODUCT.',
    tags=("source", 'raw', "python"),
)
def dim_product(context, **kwargs):
    """Materialize the RAW.DIM_PRODUCT source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."DIM_PRODUCT"'
    )
