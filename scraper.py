#!/usr/bin/env python3
"""
Industrial Lead Scraper - Finds businesses that need websites
"""
import csv
import json
from datetime import datetime
from pathlib import Path

# Configuration
OUTPUT_DIR = Path(__file__).parent
LEADS_FILE = OUTPUT_DIR / "leads.csv"
LEADS_JSON = OUTPUT_DIR / "leads.json"

# Target industries to search
INDUSTRIES = [
    "safety consulting",
    "industrial safety",
    "loto consultant",
    "arc flash study",
    "osha consulting",
    "plc programming",
    "scada services",
    "industrial automation",
    "controls integrator",
    "electrical contractor",
    "mechanical contractor",
    "plumbing contractor",
    "hvac contractor",
    "industrial maintenance",
    "process control",
    "vfd services",
    "programmable logic controller",
    "industrial website",
    "safety training"
]

# Geographic targets (adjust as needed)
LOCATIONS = [
    "joplin mo",
    "columbus ks",
    "springfield mo",
    "kansas city mo",
    "columbia mo",
    "fort scott ks",
    "parsons ks",
    "council bluffs ia",
    "sioux city ia",
    "tulsa ok",
    "oklahoma city ok"
]

def generate_search_queries():
    """Generate search queries for lead generation"""
    queries = []
    for industry in INDUSTRIES:
        for location in LOCATIONS:
            queries.append(f"{industry} {location}")
    return queries

def create_leads_template():
    """Create a template CSV for manual lead entry"""
    headers = ["Company Name", "Contact Person", "Email", "Phone", "Website", 
               "Industry", "Location", "Service", "Notes", "Date Added"]
    
    with open(LEADS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
    
    print(f"Created leads template: {LEADS_FILE}")
    return headers

def create_sample_leads():
    """Create sample leads for testing"""
    sample_leads = [
        ["ABC Industrial Solutions", "John Smith", "john@abcindustrial.com", "417-555-0101", 
         "www.abcindustrial.com", "Safety Consulting", "Springfield MO", "LOTO Program", "", datetime.now().strftime("%Y-%m-%d")],
        ["SafetyPro LLC", "Mike Johnson", "mike@safetypro.com", "417-555-0202", 
         "", "Industrial Safety", "Joplin MO", "OSHA Compliance", "No website", datetime.now().strftime("%Y-%m-%d")],
        ["AutoTech Controls", "Sarah Davis", "sarah@autotech-controls.com", "417-555-0303", 
         "www.autotech-controls.com", "PLC Programming", "Columbia MO", "Automation", "", datetime.now().strftime("%Y-%m-%d")],
    ]
    
    headers = ["Company Name", "Contact Person", "Email", "Phone", "Website", 
               "Industry", "Location", "Service", "Notes", "Date Added"]
    
    with open(LEADS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(sample_leads)
    
    print(f"Created sample leads file: {LEADS_FILE}")
    return sample_leads

def create_outreach_templates():
    """Create email templates for different industries"""
    templates = {
        "safety": {
            "subject": "Former Safety Pro Building Websites for Safety Companies",
            "body": """Hi {name},

I was an industrial safety professional for 15+ years (LOTO programs, arc flash studies, OSHA compliance) before becoming a website builder. 

Many safety consultants have great expertise but websites that don't convert leads. I build websites specifically for safety professionals - showcasing certifications, programs, and services with technical credibility.

Would a 15-minute conversation about your current website's performance be valuable?

Best,
{your_name}"""
        },
        "controls": {
            "subject": "Former PLC Engineer Building Websites for Controls Companies",
            "body": """Hi {name},

As a former controls engineer with 15+ years experience (Rockwell Automation trained, Ignition SCADA certified), I understand how to communicate technical expertise to technical buyers.

Most industrial tech companies struggle to showcase their capabilities online. I build websites that turn your technical skills into sales opportunities - from PLC programming to full automation solutions.

Would you be open to a brief conversation about how a specialized website could help grow your business?

Best,
{your_name}"""
        },
        "contractor": {
            "subject": "How to Get More Customers from Your Website",
            "body": """Hi {name},

I noticed your company [COMPANY] could benefit from a website that generates leads instead of just existing online.

With 15+ years as an industrial contractor (maintaining electrical systems, LOTO programs, safety protocols), I now specialize in building websites for companies like yours. My background means I understand how to market industrial services effectively.

Would a 15-minute call about your current website be worthwhile?

Best,
{your_name}"""
        }
    }
    
    template_file = OUTPUT_DIR / "outreach_templates.json"
    with open(template_file, 'w', encoding='utf-8') as f:
        json.dump(templates, f, indent=2)
    
    print(f"Created outreach templates: {template_file}")
    return templates

def main():
    """Run lead scraping setup"""
    print("=" * 50)
    print("INDUSTRIAL LEAD SCRAPER SETUP")
    print("=" * 50)
    
    # Create leads template
    create_leads_template()
    
    # Create sample leads
    create_sample_leads()
    
    # Create outreach templates
    templates = create_outreach_templates()
    
    # Print next steps
    print("\n" + "=" * 50)
    print("NEXT STEPS")
    print("=" * 50)
    print("""
1. LEAD SOURCES TO SCRAPE MANUALLY:
   - Google Maps: Search industries + locations
   - LinkedIn Sales Navigator: Find decision makers
   - Industry trade publications: Identify advertisers/contact info
   - Chamber of Commerce directories
   - Yelp/Google Business: Service area businesses

2. FILL IN THE leds.csv FILE with leads you find

3. CUSTOMIZE EMAILS:
   - Replace [COMPANY] with actual company name
   - Adjust message based on recipient's role
   - Add specific pain points you noticed

4. SEND OUTREACH:
   - Start with 20-30 personalized emails
   - Follow up after 3 days
   - Track responses in spreadsheet

5. QUALIFY LEADS:
   - Budget confirmation
   - Timeline discussion
   - Specific needs assessment
   - Referral opportunities
""")

if __name__ == "__main__":
    main()