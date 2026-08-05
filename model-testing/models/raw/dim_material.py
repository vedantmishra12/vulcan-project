import pandas as pd
from vulcan import model


@model(
    name='raw.dim_material',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='HEAT_LOT',
    columns={
        'HEAT_LOT': 'TEXT',
        'SUPPLIER_CODE': 'TEXT',
        'MATERIAL': 'TEXT',
        'CERT_TEMPER': 'TEXT',
        'CERT_FE_PCT': 'FLOAT',
        'CERT_SI_PCT': 'FLOAT',
    },
    description='Python FULL model that materializes all rows from RAW.DIM_MATERIAL.',
    tags=("source", 'raw', "python"),
)
def dim_material(context, **kwargs):
    """Materialize the RAW.DIM_MATERIAL source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."DIM_MATERIAL"'
    )
