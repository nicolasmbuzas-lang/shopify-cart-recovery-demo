# AI Abandoned Cart Recovery Agent

Automatically segments abandoned Shopify checkouts and drafts a personalized recovery email for each one using Claude — so a store owner recovers revenue that's currently just sitting in "abandoned checkouts" with no follow-up.

## What it does

1. Reads a CSV of abandoned checkouts (products, cart value, currency, returning-customer flag)
2. Sends each checkout to Claude with a structured prompt
3. Gets back a **segment** (High/Low-Value × New/Returning), a **recovery priority (1-10)**, a **recommended incentive**, and a ready-to-send **email subject + body**
4. Writes everything to a new CSV, sorted highest-priority first

This is a simplified standalone version of the kind of automation I build for clients — in production this would plug directly into the Shopify Admin API (`checkouts` webhook) instead of reading a CSV, and send the email automatically via the store's email provider instead of just drafting it.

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

- **Real Shopify data**: replace the CSV read with a call to the Admin API's abandoned-checkouts endpoint (`GET /admin/api/2025-01/checkouts.json`) — the `.env.example` already has placeholders for the store domain and access token
- **Auto-send**: pipe `email_subject`/`email_body` into an email provider (Klaviyo, SendGrid, Shopify Email) instead of just writing them to a CSV
- **n8n/Zapier version**: trigger this on Shopify's `checkouts/create` and `checkouts/update` webhooks, run the Claude step, and send the email — no CSV involved in production
- **Follow-up sequence**: generate a 2nd and 3rd touch (different tone/incentive) for carts that don't convert after the first email

## Why Claude here instead of a fixed discount-code blast

Generic "10% off, come back!" blasts train customers to always wait for a discount, and treat a $15 phone-case cart the same as a $300 cookware set. Claude reads the actual cart contents and customer history to decide whether an incentive is even necessary, tailors the tone (new customer vs. someone who's ordered before), and writes copy that references the specific products left behind instead of a generic "you left something in your cart!" template.
