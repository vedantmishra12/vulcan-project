import pandas as pd
from vulcan import model


@model(
    name='private.customer',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='CUSTOMER_ID',
    columns={
        'CUSTOMER_ID': 'TEXT',
        'NAME': 'TEXT',
        'PHONE': 'TEXT',
        'EMAIL': 'TEXT',
        'TIER': 'TEXT',
        'ACCOUNT_STATUS': 'TEXT',
        'KYC_DATE': 'DATE',
        'NDPR_CONSENT': 'BOOLEAN',
        'ADDRESS': 'TEXT',
    },
    description='Python FULL model that materializes all rows from PRIVATE.CUSTOMER.',
    tags=("source", 'private', "python"),
)
def customer(context, **kwargs):
    """Materialize the PRIVATE.CUSTOMER source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PRIVATE"."CUSTOMER"'
    )
