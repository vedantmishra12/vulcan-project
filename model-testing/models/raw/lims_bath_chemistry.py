import pandas as pd
from vulcan import model


@model(
    name='raw.lims_bath_chemistry',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TANK_LOAD_ID',
    columns={
        'SAMPLE_TS': 'TIMESTAMP',
        'PLANT': 'TEXT',
        'LINE': 'TEXT',
        'BATH': 'TEXT',
        'ANALYTE': 'TEXT',
        'VALUE': 'NUMBER',
        'LCL': 'NUMBER',
        'UCL': 'NUMBER',
        'CHEM_SUPPLIER': 'TEXT',
        'METHOD': 'TEXT',
        'TANK_LOAD_ID': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.LIMS_BATH_CHEMISTRY.',
    tags=("source", 'raw', "python"),
)
def lims_bath_chemistry(context, **kwargs):
    """Materialize the RAW.LIMS_BATH_CHEMISTRY source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."LIMS_BATH_CHEMISTRY"'
    )
