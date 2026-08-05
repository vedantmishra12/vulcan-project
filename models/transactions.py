import typing as t
import pandas as pd
from datetime import datetime
from vulcan import ExecutionContext, model
from vulcan import ModelKindName


@model(
    "customerintelligence.transactions",
    columns={
        "transaction_id": "string",
        "account_id": "string",
        "customer_id": "string",
        "amount": "decimal(18,2)",
        "channel": "string",
        "device_type": "string",
        "direction": "string",
        "geolocation": "string",
        "merchant": "string",
        "merchant_category": "string",
        "narrative": "string",
        "status": "string",
        "is_flagged": "boolean",
        "risk_score": "decimal(18,2)",
        "risk_level": "string",
        "risk_reasons": "string",
        "transaction_timestamp": "timestamp",
    },
    kind=dict(name=ModelKindName.FULL),
    grains=["transaction_id"],
    depends_on=["my_db.private.transactions"],
    cron='@daily',
    tags=["silver", "transactions", "events"],
    terms=["transactions.event_record", "finance.transaction"],
    description="Customer transaction events sourced from my_db.private.transactions",
    column_descriptions={
        "transaction_id": "Unique transaction identifier",
        "account_id": "Identifier for the account involved",
        "customer_id": "Identifier for the customer involved",
        "amount": "Transaction amount",
        "channel": "Channel through which the transaction was executed",
        "device_type": "Device type used",
        "direction": "Inbound or outbound direction",
        "geolocation": "Geographic location of the transaction",
        "merchant": "Merchant name",
        "merchant_category": "Merchant category",
        "narrative": "Free-text narrative describing the transaction",
        "status": "Current transaction status",
        "is_flagged": "Whether the transaction was flagged as suspicious",
        "risk_score": "Computed risk score for the transaction",
        "risk_level": "Categorical risk level",
        "risk_reasons": "Reasons contributing to the risk score",
        "transaction_timestamp": "Timestamp of the transaction",
    },
    column_tags={
        "transaction_id": ["identifier", "primary_key"],
        "account_id": ["identifier", "foreign_key"],
        "customer_id": ["identifier", "foreign_key"],
        "amount": ["measure", "financial"],
        "channel": ["dimension"],
        "device_type": ["dimension"],
        "direction": ["dimension"],
        "merchant_category": ["dimension"],
        "status": ["dimension"],
        "is_flagged": ["compliance", "boolean"],
        "risk_score": ["measure", "financial"],
        "risk_level": ["dimension"],
        "risk_reasons": ["dimension"],
        "transaction_timestamp": ["dimension", "date"],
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
      TRANSACTION_ID::VARCHAR      AS transaction_id,
      ACCOUNT_ID::VARCHAR          AS account_id,
      CUSTOMER_ID::VARCHAR         AS customer_id,
      SUM(AMOUNT)::NUMERIC(18,2)        AS amount,
      CHANNEL::VARCHAR             AS channel,
      DEVICE_TYPE::VARCHAR         AS device_type,
      DIRECTION::VARCHAR           AS direction,
      GEOLOCATION::VARCHAR         AS geolocation,
      MERCHANT::VARCHAR            AS merchant,
      MERCHANT_CATEGORY::VARCHAR   AS merchant_category,
      NARRATIVE::VARCHAR           AS narrative,
      STATUS::VARCHAR              AS status,
      IS_FLAGGED::BOOLEAN          AS is_flagged,
      RISK_SCORE::NUMERIC(18,2)    AS risk_score,
      RISK_LEVEL::VARCHAR          AS risk_level,
      RISK_REASONS::VARCHAR        AS risk_reasons,
      "TIMESTAMP"::TIMESTAMP       AS transaction_timestamp
    FROM my_db.private.transactions
    GROUP BY transaction_id, account_id, customer_id, channel, device_type, direction, geolocation, merchant, merchant_category, narrative, status, is_flagged, risk_score, risk_level, risk_reasons, transaction_timestamp
    """

       
    df = context.fetchdf(query)

    # -------------------------
    # Example Python changes
    # -------------------------

    # Fill missing merchant names
    df["merchant"] = df["merchant"].fillna("UNKNOWN")

    # Round numeric columns
    df["amount"] = df["amount"].round(2)
    df["risk_score"] = df["risk_score"].round(2)

    # Create a high-risk flag
    df["high_risk"] = df["risk_score"] >= 80

    # Convert status to uppercase
    df["status"] = df["status"].str.upper()

    

    return df

print("Transactions model executed successfully.")