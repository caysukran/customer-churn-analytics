"""
Customer Churn Scoring, RFM Segmentation & Retention ROI Pipeline
Author: Şükran Çay (@caysukran) — Management Information Systems Portfolio
"""

from __future__ import annotations
import csv
import math
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CustomerProfile:
    customer_id: str
    account_name: str
    recency_days: int
    tx_frequency_12m: int
    annual_spend_try: float
    support_tickets_90d: int
    usage_drop_pct: float


def predict_churn_probability(c: CustomerProfile) -> float:
    """Calibrated logistic risk score combining recency decay, usage drop & support friction."""
    z = (
        -3.15
        + 0.028 * c.recency_days
        + 0.044 * c.usage_drop_pct
        + 0.24 * c.support_tickets_90d
        - 0.055 * c.tx_frequency_12m
    )
    return round(1.0 / (1.0 + math.exp(-z)), 4)


def classify_segment(c: CustomerProfile, churn_prob: float) -> str:
    if churn_prob >= 0.60 and c.annual_spend_try >= 140_000:
        return "HIGH-VALUE AT RISK"
    if churn_prob >= 0.60:
        return "CHURN ALERT"
    if c.recency_days <= 20 and c.annual_spend_try >= 200_000:
        return "CHAMPION"
    return "CORE HEALTHY"


def evaluate_portfolio(csv_path: Path) -> None:
    customers: list[CustomerProfile] = []
    with csv_path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            customers.append(
                CustomerProfile(
                    customer_id=row["customer_id"],
                    account_name=row["account_name"],
                    recency_days=int(row["recency_days"]),
                    tx_frequency_12m=int(row["tx_frequency_12m"]),
                    annual_spend_try=float(row["annual_spend_try"]),
                    support_tickets_90d=int(row["support_tickets_90d"]),
                    usage_drop_pct=float(row["usage_drop_pct"]),
                )
            )

    print(f"{'ID':<10} {'Account':<26} {'Spend (TRY)':>13} {'Churn %':>9} {'MIS Action Segment'}")
    print("-" * 84)

    revenue_at_risk = 0.0
    campaign_cost = 0.0
    for c in customers:
        prob = predict_churn_probability(c)
        segment = classify_segment(c, prob)
        if prob >= 0.55:
            revenue_at_risk += c.annual_spend_try * prob
            campaign_cost += 4500.0  # Targeted CSM intervention cost per account
        print(f"{c.customer_id:<10} {c.account_name:<26} {c.annual_spend_try:>13,.0f} {prob*100:>8.1f}% {segment}")

    expected_saved = revenue_at_risk * 0.42  # Assuming 42% save rate from proactive CRM outreach
    net_roi = ((expected_saved - campaign_cost) / campaign_cost * 100) if campaign_cost else 0.0

    print("-" * 84)
    print(f"Expected Revenue at Risk : TRY {revenue_at_risk:,.2f}")
    print(f"Projected Saved Revenue  : TRY {expected_saved:,.2f} (Net Retention ROI: {net_roi:.1f}%)")


if __name__ == "__main__":
    dataset = Path(__file__).resolve().parent.parent / "data" / "sample_customers.csv"
    evaluate_portfolio(dataset)
