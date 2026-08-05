import pandas as pd
from vulcan import model


@model(
    name='public.fraudtransaction',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='ALERT_ID',
    columns={
        'ALERT_ID': 'TEXT',
        'TRANSACTION_ID': 'TEXT',
        'CUSTOMER_ID': 'TEXT',
        'ALERT_STATUS': 'TEXT',
        'CLASSIFICATION': 'TEXT',
        'ANALYST_QUEUE': 'TEXT',
        'SOURCE': 'TEXT',
        'INITIAL_FLAGS': 'TEXT',
        'RISK_SCORE': 'NUMBER',
        'AMOUNT_AT_RISK': 'NUMBER',
        'RECEIVED_TIMESTAMP': 'TIMESTAMP',
    },
    description='Python FULL model that materializes all rows from PUBLIC.FRAUDTRANSACTION.',
    tags=('source', 'public', 'python'),
)
def fraudtransaction(context, **kwargs):
    """Materialize the PUBLIC.FRAUDTRANSACTION source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PUBLIC"."FRAUDTRANSACTION"'
    )
