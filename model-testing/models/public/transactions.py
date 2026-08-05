import pandas as pd
from vulcan import model


@model(
    name='public.transactions',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TRANSACTION_ID',
    columns={
        'TRANSACTION_ID': 'TEXT',
        'ACCOUNT_ID': 'TEXT',
        'CUSTOMER_ID': 'TEXT',
        'AMOUNT': 'NUMBER',
        'CHANNEL': 'TEXT',
        'DEVICE_TYPE': 'TEXT',
        'DIRECTION': 'TEXT',
        'GEOLOCATION': 'TEXT',
        'MERCHANT': 'TEXT',
        'MERCHANT_CATEGORY': 'TEXT',
        'NARRATIVE': 'TEXT',
        'STATUS': 'TEXT',
        'IS_FLAGGED': 'BOOLEAN',
        'RISK_SCORE': 'NUMBER',
        'RISK_LEVEL': 'TEXT',
        'RISK_REASONS': 'TEXT',
        'TIMESTAMP': 'TIMESTAMP',
    },
    description='Python FULL model that materializes all rows from PUBLIC.TRANSACTIONS.',
    tags=('source', 'public', 'python'),
)
def transactions(context, **kwargs):
    """Materialize the PUBLIC.TRANSACTIONS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PUBLIC"."TRANSACTIONS"'
    )
