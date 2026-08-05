import typing as t
import pandas as pd
from datetime import datetime
from vulcan import ExecutionContext, model
from vulcan import ModelKindName


@model(
    "customerintelligence.fraudtransaction",
    columns={
        "alert_id": "string",
        "transaction_id": "string",
        "customer_id": "string",
        "alert_status": "string",
        "classification": "string",
        "analyst_queue": "string",
        "source": "string",
        "initial_flags": "string",
        "risk_score": "decimal(18,2)",
        "amount_at_risk": "decimal(18,2)",
        "received_timestamp": "timestamp",
    },
    kind=dict(name=ModelKindName.FULL),
    grains=["alert_id"],
    depends_on=["my_db.private.fraudtransaction"],
    cron='@daily',
    tags=["silver", "fraud", "alerts"],
    terms=["fraud.alert_record", "risk.fraud_alert"],
    description="Fraud alert record sourced from my_db.private.fraudtransaction",
    column_descriptions={
        "alert_id": "Unique alert identifier",
        "transaction_id": "Identifier for the underlying transaction",
        "customer_id": "Customer involved in the flagged transaction",
        "alert_status": "Current status of the alert",
        "classification": "Fraud classification label",
        "analyst_queue": "Analyst work queue the alert is assigned to",
        "source": "Source system that raised the alert",
        "initial_flags": "Initial rule flags triggered",
        "risk_score": "Computed risk score for the alert",
        "amount_at_risk": "Monetary amount at risk",
        "received_timestamp": "Timestamp when the alert was received",
    },
    column_tags={
        "alert_id": ["identifier", "primary_key"],
        "transaction_id": ["identifier", "foreign_key"],
        "customer_id": ["identifier", "foreign_key"],
        "alert_status": ["dimension"],
        "classification": ["dimension"],
        "risk_score": ["measure", "financial"],
        "amount_at_risk": ["measure", "financial"],
        "received_timestamp": ["dimension", "date"],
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
      ALERT_ID::VARCHAR            AS alert_id,
      TRANSACTION_ID::VARCHAR      AS transaction_id,
      COUNT(CUSTOMER_ID)::VARCHAR         AS customer_id,
      ALERT_STATUS::VARCHAR        AS alert_status,
      CLASSIFICATION::VARCHAR      AS classification,
      ANALYST_QUEUE::VARCHAR       AS analyst_queue,
      SOURCE::VARCHAR              AS source,
      INITIAL_FLAGS::VARCHAR       AS initial_flags,
      RISK_SCORE::NUMERIC(18,2)    AS risk_score,
      AMOUNT_AT_RISK::NUMERIC(18,2) AS amount_at_risk,
      RECEIVED_TIMESTAMP::TIMESTAMP AS received_timestamp
    FROM my_db.private.fraudtransaction
    GROUP BY alert_id, transaction_id, alert_status, classification, analyst_queue, source, initial_flags, risk_score, amount_at_risk, received_timestamp
    """

    df = context.fetchdf(query)


    
    df["analyst_queue"] = df["analyst_queue"].fillna("UNASSIGNED")

   
    df["high_risk"] = df["risk_score"] >= 80

   
   

    return df

print("Fraud transaction model executed successfully.")