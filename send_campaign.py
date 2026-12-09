#!/usr/bin/env python3
"""
Email Campaign Sender - Industrial Web Design Leads
Uses Outlook SMTP with App Password authentication.

BEFORE RUNNING:
1. Edit OUTLOOK_EMAIL and OUTLOOK_APP_PASSWORD below with your credentials
2. Ensure 2FA is enabled on your Outlook account and generate an App Password
   - https://account.microsoft.com/security
3. Run: python send_campaign.py

The script reads leads from leads.csv and sends the matching template
from outreach-emails.txt (email 1 = lead 1, etc.)
"""

import csv
import smtplib
import ssl
from email.mime.text import MIMEText
from datetime import datetime
from pathlib import Path

# ===== CONFIGURATION - EDIT THESE =====
OUTLOOK_EMAIL = "industrialwebdesign@outlook.com"
OUTLOOK_APP_PASSWORD = "YOUR_APP_PASSWORD_HERE"  # Replace with actual app password
SENDER_NAME = "Kane Thornberry"
SENDER_PHONE = "(417) 658-2706"
PORTFOLIO_URL = "https://eskal8.github.io/industrial-web-solutions/"

# Files
LEADS_FILE = Path(__file__).parent / "leads.csv"
DOUTREACH_FILE = Path(__file__).parent / "outreach-emails.txt"
SENT_LOG = Path(__file__).parent / "sent_emails.csv"

# SMTP Settings
SMTP_SERVER = "smtp-mail.outlook.com"
SMTP_PORT = 587

# ===== END CONFIGURATION =====


def parse_outreach_emails(content: str) -> list[dict]:
    """Parse the outreach-emails.txt file into structured emails."""
    emails = []
    emails_raw = content.split("=" * 80)

    for block in emails_raw:
        if not block.strip() or "EMAIL" not in block:
            continue

        lines = block.strip().split("\n")
        company = ""
        contact = ""
        email = ""
        subject = ""
        body = ""

        for i, line in enumerate(lines):
            line = line.strip()
            if line.startswith("Company:"):
                company = line.split(":", 1)[1].strip()
            elif line.startswith("Contact:"):
                contact = line.split(":", 1)[1].strip()
            elif line.startswith("Email:"):
                email = line.split(":", 1)[1].strip()
            elif line.startswith("Subject:"):
                subject = line.split(":", 1)[1].strip()
            elif i > 0 and "Email" not in lines[1:i+1].__str__():
                if line and not line.startswith("="):
                    body += line + "\n"

        if email and subject:
            body = body.strip()
            # Remove signature block
            if "Best," in body:
                body = body.split("Best,")[0].strip()
            emails.append({
                "company": company,
                "contact": contact,
                "email": email,
                "subject": subject,
                "body": body
            })
    return emails


def load_leads() -> list[dict]:
    """Load leads from CSV file."""
    leads = []
    with open(LEADS_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            leads.append(row)
    return leads


def send_email(to_email: str, subject: str, body: str) -> dict:
    """Send a single email via Outlook SMTP."""
    msg = MIMEText(body, "plain")
    msg["Subject"] = subject
    msg["From"] = OUTLOOK_EMAIL
    msg["To"] = to_email

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls(context=context)
            server.login(OUTLOOK_EMAIL, OUTLOOK_APP_PASSWORD)
            server.send_message(msg)

        return {"success": True, "error": None}
    except Exception as e:
        return {"success": False, "error": str(e)}


def log_sent(lead: dict, email_info: dict, result: dict):
    """Append to sent log CSV."""
    file_exists = SENT_LOG.exists()

    with open(SENT_LOG, "a", newline="") as f:
        fieldnames = ["timestamp", "company", "contact", "to_email", "subject", "success", "error"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "company": lead.get("Company Name", ""),
            "contact": lead.get("Contact Person", ""),
            "to_email": lead.get("Email", ""),
            "subject": email_info.get("subject", ""),
            "success": result["success"],
            "error": result.get("error", "")
        })


def main():
    # Check configuration
    if OUTLOOK_APP_PASSWORD == "YOUR_APP_PASSWORD_HERE":
        print("ERROR: Set OUTLOOK_APP_PASSWORD in this script before running!")
        print("Generate an App Password at: https://account.microsoft.com/security")
        return

    # Load data
    leads = load_leads()
    with open(DOUTREACH_FILE, "r") as f:
        emails = parse_outreach_emails(f.read())

    print(f"Loaded {len(leads)} leads and {len(emails)} email templates\n")

    # Send emails
    sent = 0
    failed = 0

    for i, lead in enumerate(leads):
        if i >= len(emails):
            break

        to_email = lead.get("Email", "").strip()
        if not to_email or "@" not in to_email:
            print(f"Skip {lead.get('Company Name', 'Unknown')}: no valid email")
            continue

        email_info = emails[i]

        # Build full email body
        body = f"""Hi {lead.get('Contact Person', '').split()[0] if lead.get('Contact Person') else ''},

{email_info['body']}

Best,
{SENDER_NAME}
{SENDER_NAME}
{SENDER_PHONE}
"""

        print(f"Sending to {to_email} ({lead.get('Company Name', 'Unknown')})...")

        result = send_email(to_email, email_info['subject'], body)
        log_sent(lead, email_info, result)

        if result["success"]:
            print(f"  ✓ Sent successfully")
            sent += 1
        else:
            print(f"  ✗ Failed: {result['error']}")
            failed += 1

    print(f"\nCampaign complete: {sent} sent, {failed} failed")


if __name__ == "__main__":
    main()