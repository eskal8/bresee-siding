#!/usr/bin/env python3
"""
Email campaign sender - Industrial Web Solutions outreach.

Sends the 23 emails in emails/ to the recipients in prospects.csv.
Each email file names its target company in its <title> tag, so the
lead list and the templates are matched by company name, never by
index (an index match silently sends the wrong email to the wrong person).

Credentials come from the environment only - never edit this file to add
a password, and never commit one.

USAGE
    # 1. See exactly what would go out, without sending anything
    python send_campaign.py --dry-run

    # 2. Send a small first batch
    python send_campaign.py --limit 3

    # 3. Send the rest
    python send_campaign.py

REQUIRES
    OUTLOOK_EMAIL         e.g. industrialwebsolutions@outlook.com
    OUTLOOK_APP_PASSWORD  an Outlook app password, NOT your account password
                          Generate at https://account.microsoft.com/security
                          (requires 2FA enabled on the account)
"""

import csv
import os
import re
import smtplib
import ssl
import sys
import time
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path

HERE = Path(__file__).parent
EMAILS_DIR = HERE / "emails"
LEADS_FILE = HERE / "prospects.csv"
SENT_LOG = HERE / "sent_emails.csv"

SMTP_SERVER = os.environ.get("SMTP_SERVER", "smtp-mail.outlook.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
OUTLOOK_EMAIL = os.environ.get("SMTP_EMAIL", "industrialwebsolutions@outlook.com")
OUTLOOK_APP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")

# Gmail works today with an app password. Outlook.com personal accounts cannot:
# Microsoft disables SMTP AUTH server-side (535 5.7.139) with no user setting.
PRESETS = {
    "gmail":   ("smtp.gmail.com", 587, "yourname@gmail.com"),
    "zoho":    ("smtp.zoho.com", 587, "kane@industrialweb.site"),
    "outlook": ("smtp-mail.outlook.com", 587, "industrialwebsolutions@outlook.com"),
}

def _get_password():
    """Prompt for the app password if it wasn't supplied via the environment."""
    import getpass
    try:
        return getpass.getpass("Outlook app password (hidden): ").strip()
    except Exception:
        return input("Outlook app password: ").strip()
SENDER_NAME = "Kane Thornberry"
PHONE = "(417) 658-2706"

SMTP_SERVER = "smtp-mail.outlook.com"
SMTP_PORT = 587

# Seconds between sends. Outlook throttles bursts; a steady drip also keeps
# you out of spam folders.
DELAY_SECONDS = 20

SIGNATURE = f"""
--
{SENDER_NAME}
Industrial Web Solutions
{PHONE}
"""


def load_leads():
    """Company name -> lead dict. Handles rows missing the Title column."""
    if not LEADS_FILE.exists():
        sys.exit(f"ERROR: {LEADS_FILE} not found. It holds the recipient list.")
    leads = {}
    with open(LEADS_FILE, encoding="utf-8") as f:
        for row in csv.reader(f):
            if not row or row[0].strip() in ("", "Company Name"):
                continue
            fields = [c.strip() for c in row]
            company = fields[0]
            email = next((c for c in fields if "@" in c), "")
            leads[company] = {"company": company, "email": email}
    return leads


def load_templates():
    """Company name -> (subject, filename)."""
    templates = {}
    for f in sorted(EMAILS_DIR.glob("*.html")):
        text = f.read_text(encoding="utf-8")
        subject = re.search(r"^Subject:\s*(.+)$", text, re.M)
        company = re.search(r"<title>Outreach:\s*(.+?)</title>", text)
        if not (subject and company):
            print(f"  ! skipping {f.name}: no subject/title")
            continue
        templates[company.group(1).strip()] = (
            subject.group(1).strip(), f.name)
    return templates


def already_sent():
    if not SENT_LOG.exists():
        return set()
    done = set()
    with open(SENT_LOG, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row.get("success") == "True" and row.get("to_email"):
                done.add(row["to_email"])
    return done


def log(to, subject, company, ok, err=""):
    new = not SENT_LOG.exists()
    with open(SENT_LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "company", "to_email", "subject", "success", "error"])
        w.writerow([datetime.now().isoformat(), company, to, subject, ok, err])


def build_message(to, subject, filename):
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"{SENDER_NAME} <{OUTLOOK_EMAIL}>"
    msg["To"] = to
    html = (EMAILS_DIR / filename).read_text(encoding="utf-8")
    html = re.sub(r"^Subject:[^\n]*\n", "", html)
    plain = re.sub(r"<[^>]+>", " ", html)
    plain = re.sub(r"[ \t]+", " ", plain)
    plain = re.sub(r"\n\s*\n+", "\n\n", plain)
    msg.attach(MIMEText(plain + SIGNATURE, "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))
    return msg


def main():
    if "--provider" in sys.argv:
        name = sys.argv[sys.argv.index("--provider") + 1].lower()
        if name not in PRESETS:
            sys.exit(f"Unknown provider {name}. Pick from: {', '.join(PRESETS)}")
        host, port, email = PRESETS[name]
        globals()["SMTP_SERVER"] = host
        globals()["SMTP_PORT"] = port
        if "SMTP_EMAIL" not in os.environ:
            globals()["OUTLOOK_EMAIL"] = email
    dry = "--dry-run" in sys.argv
    limit = None
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])

    if not dry and not OUTLOOK_APP_PASSWORD:
        pw = _get_password()
        if not pw:
            sys.exit("No password given - nothing sent.")
        globals()["OUTLOOK_APP_PASSWORD"] = pw

    leads = load_leads()
    templates = load_templates()
    done = already_sent()

    unmatched = [c for c in leads if c not in templates]
    orphans = [c for c in templates if c not in leads]
    if unmatched:
        print(f"NOTE: {len(unmatched)} leads have no matching email file: {unmatched}")
    if orphans:
        print(f"NOTE: {len(orphans)} email files have no matching lead: {orphans}")

    queue = [(c, leads[c], templates[c]) for c in leads
             if c in templates and leads[c]["email"] and leads[c]["email"] not in done]
    if limit:
        queue = queue[:limit]

    print(f"\n{'DRY RUN - nothing will be sent' if dry else 'READY TO SEND'}")
    print(f"  recipients in list : {len(leads)}")
    print(f"  already sent       : {len(done)}")
    print(f"  to send now        : {len(queue)}\n")

    sent = failed = 0
    for i, (company, lead, (subject, filename)) in enumerate(queue, 1):
        to = lead["email"]
        print(f"[{i}/{len(queue)}] {company}  <{to}>")
        print(f"         subject: {subject}")
        if dry:
            continue
        try:
            msg = build_message(to, subject, filename)
            ctx = ssl.create_default_context()
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=60) as s:
                s.starttls(context=ctx)
                s.login(OUTLOOK_EMAIL, OUTLOOK_APP_PASSWORD)
                s.send_message(msg)
            log(to, subject, company, True)
            sent += 1
            print("         SENT")
        except Exception as e:
            log(to, subject, company, False, str(e))
            failed += 1
            print(f"         FAILED: {e}")
        if i < len(queue):
            time.sleep(DELAY_SECONDS)

    if not dry:
        print(f"\nDone. {sent} sent, {failed} failed. Log: {SENT_LOG}")


if __name__ == "__main__":
    main()