import pandas as pd
from vulcan import model


@model(
    name='raw.qms_inspection_measurements',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='DEVICE_ID',
    columns={
        'SERIAL': 'TEXT',
        'PLANT': 'TEXT',
        'LINE': 'TEXT',
        'CELL': 'TEXT',
        'WORK_ORDER': 'TEXT',
        'PRODUCT': 'TEXT',
        'REVISION': 'TEXT',
        'CHARACTERISTIC_CODE': 'TEXT',
        'MEASURED_VALUE': 'NUMBER',
        'LSL': 'NUMBER',
        'USL': 'NUMBER',
        'DEVICE_ID': 'TEXT',
        'DISPOSITION': 'TEXT',
        'DEFECT_CODE': 'TEXT',
        'TIMESTAMP': 'TIMESTAMP',
    },
    description='Python FULL model that materializes all rows from RAW.QMS_INSPECTION_MEASUREMENTS.',
    tags=("source", 'raw', "python"),
)
def qms_inspection_measurements(context, **kwargs):
    """Materialize the RAW.QMS_INSPECTION_MEASUREMENTS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."QMS_INSPECTION_MEASUREMENTS"'
    )
