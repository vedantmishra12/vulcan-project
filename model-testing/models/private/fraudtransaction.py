import pandas as pd
from vulcan import model


@model(
    name='private.fraudtransaction',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='ALERT_ID',
    columns={
        'ALERT_ID': 'TEXT',
        'TRANSACTION_ID': 'TEXT',
        'CUSTOMER_ID': 'TEXT',
        'SOURCE': 'TEXT',
        'RECEIVED_TIMESTAMP': 'TIMESTAMP',
        'RISK_SCORE': 'NUMBER',
        'ALERT_STATUS': 'TEXT',
        'INITIAL_FLAGS': 'TEXT',
        'ANALYST_QUEUE': 'TEXT',
        'CLASSIFICATION': 'TEXT',
        'AMOUNT_AT_RISK': 'NUMBER',
    },
    description='Python FULL model that materializes all rows from PRIVATE.FRAUDTRANSACTION.',
    tags=("source", 'private', "python"),
)
def fraudtransaction(context, **kwargs):
    """Materialize the PRIVATE.FRAUDTRANSACTION source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PRIVATE"."FRAUDTRANSACTION"'
    )
