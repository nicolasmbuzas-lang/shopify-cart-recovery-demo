"""
AI-powered abandoned cart recovery agent.

Reads a CSV of abandoned Shopify checkouts, uses Claude to segment each one
and draft a personalized recovery email, and writes the results to a new CSV
sorted by recovery priority (highest first).

Usage:
    python cart_recovery.py [input_csv] [output_csv]

Requires:
    ANTHROPIC_API_KEY environment variable (or a .env file — see .env.example)
"""

import csv
import os
import sys

import anthropic
import requests
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-4-8")
SHOPIFY_API_VERSION = "2025-01"

SYSTEM_PROMPT = """You are an e-commerce lifecycle marketer for a Shopify store. \
Given an abandoned checkout (products, cart value, currency, and whether the \
customer has ordered before), decide how to win the sale back.

Segment the cart as one of: "High-Value New", "High-Value Returning", \
"Low-Value New", "Low-Value Returning" (use the store's own judgment for what \
counts as high value, generally above 150 in the cart's currency).

Assign a recovery priority from 1 (low, a small basic-item cart) to 10 \
(high, a large cart from a returning customer — most worth a human's time \
if the automated email doesn't convert). Recommend a concrete incentive \
(e.g. free shipping, a specific percentage off, no incentive if unnecessary). \
Then write a short, warm, non-pushy recovery email (subject + body) that \
references the actual products left in the cart. Never sound desperate or \
use fake urgency."""


class RecoveryPlan(BaseModel):
    segment: str = Field(
        description='One of: "High-Value New", "High-Value Returning", "Low-Value New", "Low-Value Returning"'
    )
    priority: int = Field(description="Recovery priority from 1 to 10")
    recommended_incentive: str = Field(description="Concrete incentive to offer, or 'None'")
    email_subject: str = Field(description="Subject line for the recovery email")
    email_body: str = Field(description="Body of the recovery email")


def plan_recovery(client: anthropic.Anthropic, checkout: dict) -> RecoveryPlan:
    checkout_text = (
        f"Customer name: {checkout.get('customer_name', 'Unknown')}\n"
        f"Returning customer: {checkout.get('is_returning_customer', 'false')}\n"
        f"Products in cart: {checkout.get('product_names', '')}\n"
        f"Cart value: {checkout.get('cart_value', '0')} {checkout.get('currency', 'USD')}\n"
    )

    response = client.messages.parse(
        model=MODEL,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": checkout_text}],
        output_format=RecoveryPlan,
    )
    return response.parsed_output


ABANDONED_CHECKOUTS_QUERY = """
query AbandonedCheckouts($first: Int!) {
  abandonedCheckouts(first: $first) {
    edges {
      node {
        id
        createdAt
        totalPriceSet { shopMoney { amount currencyCode } }
        customer {
          firstName
          lastName
          numberOfOrders
          defaultEmailAddress { emailAddress }
        }
        lineItems(first: 20) {
          edges { node { title } }
        }
      }
    }
  }
}
"""


def fetch_shopify_abandoned_checkouts(domain: str, token: str) -> list[dict]:
    url = f"https://{domain}/admin/api/{SHOPIFY_API_VERSION}/graphql.json"
    response = requests.post(
        url,
        headers={"X-Shopify-Access-Token": token, "Content-Type": "application/json"},
        json={"query": ABANDONED_CHECKOUTS_QUERY, "variables": {"first": 50}},
    )
    response.raise_for_status()
    payload = response.json()
    if payload.get("errors"):
        raise RuntimeError(f"Shopify GraphQL error: {payload['errors']}")

    checkouts = []
    for edge in payload["data"]["abandonedCheckouts"]["edges"]:
        node = edge["node"]
        customer = node.get("customer") or {}
        product_names = ", ".join(
            item["node"]["title"] for item in node["lineItems"]["edges"]
        )
        money = node["totalPriceSet"]["shopMoney"]
        checkouts.append(
            {
                "checkout_id": node["id"],
                "customer_name": (
                    f"{customer.get('firstName', '')} {customer.get('lastName', '')}".strip()
                    or "Unknown"
                ),
                "email": (customer.get("defaultEmailAddress") or {}).get(
                    "emailAddress", "unknown"
                ),
                "product_names": product_names,
                "cart_value": money["amount"],
                "currency": money["currencyCode"],
                "is_returning_customer": str((customer.get("numberOfOrders") or 0) > 0).lower(),
                "abandoned_at": node["createdAt"],
            }
        )
    return checkouts


def main() -> None:
    input_path = sys.argv[1] if len(sys.argv) > 1 else "abandoned_checkouts.csv"
    output_path = sys.argv[2] if len(sys.argv) > 2 else "recovery_emails.csv"

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    client = anthropic.Anthropic()

    store_domain = os.environ.get("SHOPIFY_STORE_DOMAIN")
    access_token = os.environ.get("SHOPIFY_ADMIN_ACCESS_TOKEN")

    if store_domain and access_token:
        print(f"Fetching abandoned checkouts from {store_domain}...")
        checkouts = fetch_shopify_abandoned_checkouts(store_domain, access_token)
    else:
        with open(input_path, newline="", encoding="utf-8") as f:
            checkouts = list(csv.DictReader(f))

    if not checkouts:
        source = store_domain if store_domain and access_token else input_path
        sys.exit(f"No abandoned checkouts found in {source}")

    results = []
    for i, checkout in enumerate(checkouts, start=1):
        print(f"[{i}/{len(checkouts)}] Planning recovery for {checkout.get('checkout_id', 'unknown')}...")
        plan = plan_recovery(client, checkout)
        results.append({**checkout, **plan.model_dump()})

    results.sort(key=lambda r: r["priority"], reverse=True)

    fieldnames = list(checkouts[0].keys()) + [
        "segment",
        "priority",
        "recommended_incentive",
        "email_subject",
        "email_body",
    ]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"\nDone. Wrote {len(results)} recovery plans to {output_path}")


if __name__ == "__main__":
    main()
