import pandas as pd
from vulcan import model


@model(
    name='raw.plm_enginerring_specs',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='DRAWING_ID',
    columns={
        'PART_NUMBER': 'TEXT',
        'PART_NAME': 'TEXT',
        'REVISION': 'TEXT',
        'EFFECTIVITY_DATE': 'DATE',
        'CHARACTERISTIC_CODE': 'TEXT',
        'CHARACTERISTIC_NAME': 'TEXT',
        'CHARACTERISTIC_CLASS': 'TEXT',
        'NOMINAL': 'NUMBER',
        'LSL': 'NUMBER',
        'USL': 'NUMBER',
        'UNIT': 'TEXT',
        'DRAWING_ID': 'TEXT',
        'CONTROL_PLAN_REF': 'TEXT',
    },
    description='Python FULL model that materializes all rows from RAW.PLM_ENGINERRING_SPECS.',
    tags=("source", 'raw', "python"),
)
def plm_enginerring_specs(context, **kwargs):
    """Materialize the RAW.PLM_ENGINERRING_SPECS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."PLM_ENGINERRING_SPECS"'
    )
