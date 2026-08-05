import pandas as pd
from vulcan import model


@model(
    name='public.accounts',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='ACCOUNT_ID',
    columns={
        'ACCOUNT_ID': 'TEXT',
        'CUSTOMER_ID': 'TEXT',
        'ACCOUNT_TYPE': 'TEXT',
        'TOTAL_BALANCE': 'NUMBER',
        'TOTAL_PRODUCTS': 'NUMBER',
    },
    description='Python FULL model that materializes all rows from PUBLIC.ACCOUNTS.',
    tags=('source', 'public', 'python'),
)
def accounts(context, **kwargs):
    """Materialize the PUBLIC.ACCOUNTS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "PUBLIC"."ACCOUNTS"'
    )
