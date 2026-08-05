import pandas as pd
from vulcan import model


@model(
    name='raw.fact_production',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='RACK_ID',
    columns={
        'SERIAL': 'TEXT',
        'WORK_ORDER': 'TEXT',
        'PRODUCT': 'TEXT',
        'REVISION': 'TEXT',
        'HEAT_LOT': 'TEXT',
        'SUPPLIER_CODE': 'TEXT',
        'RACK_ID': 'TEXT',
        'TANK_LOAD_ID': 'TEXT',
        'OVEN_BATCH': 'TEXT',
        'EVENT_TIMESTAMP': 'TIMESTAMP',
        'CHARACTERISTIC_CODE': 'TEXT',
        'MEASURED_VALUE': 'NUMBER',
        'DISPOSITION': 'TEXT',
        'DEFECT_CODE': 'TEXT',
        'AVG_TEMPERATURE': 'TEXT',
        'MAX_TEMPERATURE': 'TEXT',
        'AVG_CURRENT': 'TEXT',
        'CHEM_VALUE': 'NUMBER',
        'RN': 'NUMBER',
    },
    description='Python FULL model that materializes all rows from RAW.FACT_PRODUCTION.',
    tags=("source", 'raw', "python"),
)
def fact_production(context, **kwargs):
    """Materialize the RAW.FACT_PRODUCTION source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."FACT_PRODUCTION"'
    )
