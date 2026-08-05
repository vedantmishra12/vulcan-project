import pandas as pd
from vulcan import model


@model(
    name='private.accounts',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='ACCOUNT_ID',
    columns={
        'ACCOUNT_ID': 'TEXT',
        'CUSTOMER_ID': 'TEXT',
        'ACCOUNT_TYPE': 'TEXT',
        'BALANCE': 'NUMBER',
        'PRODUCTS_HELD': 'NUMBER',
        'CREATED_DATE': 'DATE',
    },
    description='Python FULL model that materializes all rows from PRIVATE.ACCOUNTS.',
    tags=("source", 'private', "python"),
)
def accounts(context, **kwargs):
    """Materialize the PRIVATE.ACCOUNTS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PRIVATE"."ACCOUNTS"'
    )
