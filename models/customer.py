import typing as t
import pandas as pd
from datetime import datetime
from vulcan import ExecutionContext, model
from vulcan import ModelKindName


@model(
    "customerintelligence.customer",
    columns={
        "customer_id": "string",
        "name": "string",
        "email": "string",
        "phone": "string",
        "address": "string",
        "account_status": "string",
        "tier": "string",
        "kyc_date": "timestamp",
        "ndpr_consent": "boolean",
    },
    kind=dict(name=ModelKindName.FULL),
    grains=["customer_id"],
    depends_on=["my_db.private.customer"],
    cron='@daily',
    tags=["silver", "customer", "profile"],
    terms=["customer.profile", "kyc.customer_record"],
    description="Customer profile record sourced from my_db.private.customer",
    column_descriptions={
        "customer_id": "Unique identifier for the customer",
        "name": "Customer full name",
        "email": "Customer email address",
        "phone": "Customer phone number",
        "address": "Customer postal address",
        "account_status": "Current account status",
        "tier": "Customer tier (bronze/silver/gold)",
        "kyc_date": "Date the customer completed KYC",
        "ndpr_consent": "Whether the customer granted NDPR consent",
    },
    column_tags={
        "customer_id": ["identifier", "primary_key"],
        "email": ["pii", "contact"],
        "phone": ["pii", "contact"],
        "address": ["pii", "contact"],
        "account_status": ["dimension"],
        "tier": ["dimension"],
        "kyc_date": ["dimension", "date"],
        "ndpr_consent": ["compliance", "boolean"],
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
      COUNT(CUSTOMER_ID)::VARCHAR    AS customer_id,
      NAME::VARCHAR           AS name,
      EMAIL::VARCHAR          AS email,
      PHONE::VARCHAR          AS phone,
      ADDRESS::VARCHAR        AS address,
      ACCOUNT_STATUS::VARCHAR AS account_status,
      TIER::VARCHAR           AS tier,
      KYC_DATE::TIMESTAMP     AS kyc_date,
      NDPR_CONSENT::BOOLEAN   AS ndpr_consent
    FROM my_db.private.customer
    GROUP BY name, email, phone, address, account_status, tier, kyc_date, ndpr_consent
    """

    df = context.fetchdf(query)

  

   
    df["phone"] = df["phone"].fillna("Not Available")

    # Convert names to uppercase
    df["name"] = df["name"].str.upper()

 


    return df

print("Customer model executed successfully.")


