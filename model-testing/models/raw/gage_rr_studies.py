import pandas as pd
from vulcan import model


@model(
    name='raw.gage_rr_studies',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='STUDY_ID',
    columns={
        'STUDY_ID': 'TEXT',
        'STUDY_DATE': 'DATE',
        'PLANT': 'TEXT',
        'DEVICE_ID': 'TEXT',
        'CHARACTERISTIC_CODE': 'TEXT',
        'PART_SAMPLE': 'NUMBER',
        'OPERATOR': 'TEXT',
        'TRIAL': 'NUMBER',
        'MEASURED_VALUE': 'NUMBER',
    },
    description='Python FULL model that materializes all rows from RAW.GAGE_RR_STUDIES.',
    tags=("source", 'raw', "python"),
)
def gage_rr_studies(context, **kwargs):
    """Materialize the RAW.GAGE_RR_STUDIES source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."GAGE_RR_STUDIES"'
    )
