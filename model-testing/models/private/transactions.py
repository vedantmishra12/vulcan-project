import pandas as pd
from vulcan import model


@model(
    name='private.transactions',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TRANSACTION_ID',
    columns={
        'TRANSACTION_ID': 'TEXT',
        'ACCOUNT_ID': 'TEXT',
        'CUSTOMER_ID': 'TEXT',
        'AMOUNT': 'NUMBER',
        'MERCHANT': 'TEXT',
        'MERCHANT_CATEGORY': 'TEXT',
        'TIMESTAMP': 'TIMESTAMP',
        'DEVICE_TYPE': 'TEXT',
        'GEOLOCATION': 'TEXT',
        'STATUS': 'TEXT',
        'DIRECTION': 'TEXT',
        'CHANNEL': 'TEXT',
        'NARRATIVE': 'TEXT',
        'RISK_SCORE': 'NUMBER',
        'RISK_LEVEL': 'TEXT',
        'RISK_REASONS': 'TEXT',
        'IS_FLAGGED': 'BOOLEAN',
    },
    description='Python FULL model that materializes all rows from PRIVATE.TRANSACTIONS.',
    tags=("source", 'private', "python"),
)
def transactions(context, **kwargs):
    """Materialize the PRIVATE.TRANSACTIONS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PRIVATE"."TRANSACTIONS"'
    )
