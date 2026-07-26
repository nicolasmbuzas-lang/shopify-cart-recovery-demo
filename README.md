# AI Abandoned Cart Recovery Agent

Automatically segments abandoned Shopify checkouts and drafts a personalized recovery email for each one using Claude — so a store owner recovers revenue that's currently just sitting in "abandoned checkouts" with no follow-up.

## What it does

1. Reads abandoned checkouts — either from a CSV, or live from a real Shopify store via the Admin GraphQL API (`abandonedCheckouts` query) if `SHOPIFY_STORE_DOMAIN` and `SHOPIFY_ADMIN_ACCESS_TOKEN` are set
2. Sends each checkout to Claude with a structured prompt
3. Gets back a **segment** (High/Low-Value × New/Returning), a **recovery priority (1-10)**, a **recommended incentive**, and a ready-to-send **email subject + body**
4. Writes everything to a new CSV, sorted highest-priority first

This is a simplified standalone version of the kind of automation I build for clients — in production this would run on a webhook/schedule instead of a manual run, and send the email automatically via the store's email provider instead of just drafting it.

**Note on live Shopify data**: `abandonedCheckouts` only returns a checkout once Shopify's own backend has finished processing it as abandoned, which isn't instant after a shopper leaves checkout — the API call itself works correctly (verified against a real dev store) even when the list comes back empty shortly after a test abandonment.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# edit .env and add your Anthropic API key (get one at console.anthropic.com)
```

## Usage

```bash
python cart_recovery.py
```

Or with custom file paths:

```bash
python cart_recovery.py my_checkouts.csv results.csv
```

## Extending this

- **Auto-send**: pipe `email_subject`/`email_body` into an email provider (Klaviyo, SendGrid, Shopify Email) instead of just writing them to a CSV
- **n8n/Zapier version**: run this on a schedule (e.g. hourly) against the live store instead of a manual run, and send the email directly — no CSV involved in production
- **Follow-up sequence**: generate a 2nd and 3rd touch (different tone/incentive) for carts that don't convert after the first email

## Why Claude here instead of a fixed discount-code blast

Generic "10% off, come back!" blasts train customers to always wait for a discount, and treat a $15 phone-case cart the same as a $300 cookware set. Claude reads the actual cart contents and customer history to decide whether an incentive is even necessary, tailors the tone (new customer vs. someone who's ordered before), and writes copy that references the specific products left behind instead of a generic "you left something in your cart!" template.
