import pandas as pd
from vulcan import model


@model(
    name='raw.erp_transactions',
    kind="FULL",
    owner="example",
    cron="@daily",
    grain='TRANSACTION_ID',
    columns={
        'TRANSACTION_ID': 'TEXT',
        'DATE': 'DATE',
        'PLANT': 'TEXT',
        'TYPE': 'TEXT',
        'SUPPLIER_CODE': 'TEXT',
        'SUPPLIER_NAME': 'TEXT',
        'HEAT_LOT': 'TEXT',
        'MATERIAL': 'TEXT',
        'QTY_KG': 'NUMBER',
        'CERT_FE_PCT': 'NUMBER',
        'CERT_SI_PCT': 'NUMBER',
        'CERT_TEMPER': 'TEXT',
        'OPERATION': 'TEXT',
        'LINE': 'TEXT',
        'WORK_ORDER': 'TEXT',
        'PRODUCT': 'TEXT',
        'QUANTITY': 'NUMBER',
        'CELL': 'TEXT',
        'RELEASE_LOT': 'TEXT',
        'DEFECT_CODE': 'TEXT',
        'SCRAP_COST_USD': 'NUMBER',
    },
    description='Python FULL model that materializes all rows from RAW.ERP_TRANSACTIONS.',
    tags=("source", 'raw', "python"),
)
def erp_transactions(context, **kwargs):
    """Materialize the RAW.ERP_TRANSACTIONS source table."""
    return context.engine_adapter.fetchdf(
        'SELECT * FROM "RAW"."ERP_TRANSACTIONS"'
    )
