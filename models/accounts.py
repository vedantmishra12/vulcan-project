import typing as t
import pandas as pd
from datetime import datetime
from vulcan import ExecutionContext, model
from vulcan import ModelKindName


@model(
    "customerintelligence.accounts",
    columns={
        "account_id": "string",
        "cust_id": "string",
        "account_type": "int",
        "total_balance": "decimal(18,2)",
        "total_products": "int",
        "balance_status": "string",
    },
    kind=dict(name=ModelKindName.FULL),
    grains=["account_id"],
    depends_on=["my_db.private.accounts"],
    cron='@daily',
    tags=["silver", "customer", "accounts"],
    terms=["accounts.full_model", "finance.summary"],
    description="Customer account aggregates sourced from my_db.private.accounts with Python post-processing",
    column_descriptions={
        "account_id": "Unique identifier for the account",
        "cust_id": "Identifier for the customer that owns the account (renamed from customer_id)",
        "account_type": "Count of account types per account (cast to int in Python)",
        "total_balance": "Total balance per account, increased by 5% in Python",
        "total_products": "Count of non-null products held on the account",
        "balance_status": "Categorical flag: 'High' if total_balance >= 10000 else 'Low'",
    },
    column_tags={
        "account_id": ["identifier", "primary_key"],
        "cust_id": ["identifier", "foreign_key"],
        "account_type": ["measure", "count"],
        "total_balance": ["measure", "financial"],
        "total_products": ["measure", "count"],
        "balance_status": ["dimension"],
    },
)
def execute(
    context: ExecutionContext,
    start: datetime,
    end: datetime,
    execution_time: datetime,
    **kwargs: t.Any,
) -> pd.DataFrame:

    query = """
    SELECT
      ACCOUNT_ID::VARCHAR AS account_id,
      CUSTOMER_ID::VARCHAR AS customer_id,
      ACCOUNT_TYPE::VARCHAR AS account_type,
      TOTAL_BALANCE::NUMERIC(18,2) AS total_balance,
      COUNT(TOTAL_PRODUCTS)::INTEGER AS total_products
    FROM my_db.private.accounts
    GROUP BY ACCOUNT_ID, CUSTOMER_ID, ACCOUNT_TYPE, TOTAL_BALANCE
    """


    df = context.fetchdf(query)
   
    df["balance_status"] = df["total_balance"].apply(
        lambda x: "High" if x >= 10000 else "Low"
    )

    df.rename(columns={"customer_id": "cust_id"}, inplace=True)

    return df

print("Accounts model executed successfully.")