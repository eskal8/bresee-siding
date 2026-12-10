# Industrial Web Solutions - Outreach & Portfolio

Live site: https://industrialweb.site/ (GitHub Pages, HTTPS)
Owner: Kane Thornberry · (417) 658-2706 · industrialwebsolutions@outlook.com

## Folder

| Path | What it is |
|---|---|
| `index.html` | The portfolio site. This is the deploy root. |
| `assets/` | Logo mark + favicon |
| `emails/` | 23 HTML outreach emails, one per lead |
| `REVIEW-AND-SEND.txt` | All 23 emails as plain text for review/paste |
| `outreach-emails.txt` | Same emails, plain-text source |
| `prospects.csv` | 24 leads with emails, location, industry |
| `draft/` | Superseded portfolio versions (not deployed) |
| `archive/` | Dead working files from earlier sessions. Safe to delete. |
| `send_campaign.py` | Sends `emails/` to `prospects.csv` |
| `scraper.py` | Lead generation |

## Sending the campaign

Everything is verified by `--dry-run`. Recipients are matched to templates
by company name (from each email's `<title>`), never by index.

```bash
# 1. Confirm the pairing is right - sends nothing
python send_campaign.py --dry-run

# 2. One-time credential setup (app password, NOT your account password)
#    https://account.microsoft.com/security  ->  requires 2FA enabled
export OUTLOOK_APP_PASSWORD=xxxx          # bash
set OUTLOOK_APP_PASSWORD=xxxx             # cmd
$env:OUTLOOK_APP_PASSWORD='xxxx'          # powershell

# 3. First batch of three, then check them in your Sent folder
python send_campaign.py --limit 3

# 4. The rest, 20s apart, logged to sent_emails.csv
python send_campaign.py
```

`python -c "import...` is not needed; stdlib only.

## Pricing (as used on the site and in the emails)

One Page $500 · Four Page $1,000 · Full Site $2,000 · Apps from $2,500

## Deploying

Push to `main`. GitHub Pages builds from GitHub Actions and serves
`index.html` only (CNAME + `assets/` are staged in). `git push` does deploy
this one - it is git-connected, unlike the Rumble Supply Co. repo.

```bash
git add -A && git commit -m "..." && git push
```
