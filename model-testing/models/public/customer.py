import pandas as pd
from vulcan import model


@model(
    name='public.customer',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='CUSTOMER_ID',
    columns={
        'CUSTOMER_ID': 'TEXT',
        'NAME': 'TEXT',
        'EMAIL': 'TEXT',
        'PHONE': 'TEXT',
        'ADDRESS': 'TEXT',
        'ACCOUNT_STATUS': 'TEXT',
        'TIER': 'TEXT',
        'KYC_DATE': 'DATE',
        'NDPR_CONSENT': 'BOOLEAN',
    },
    description='Python FULL model that materializes all rows from PUBLIC.CUSTOMER.',
    tags=('source', 'public', 'python'),
)
def customer(context, **kwargs):
    """Materialize the PUBLIC.CUSTOMER source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PUBLIC"."CUSTOMER"'
    )
