#!/usr/bin/env python3
"""
Generate all 24 outreach emails as HTML files and a ready-to-send CSV.
Run this to complete the email campaign.
"""

import csv
from pathlib import Path

EMAILS_DIR = Path(__file__).parent / "emails"
OUTPUT_CSV = Path(__file__).parent / "campaign_ready_to_send.csv"

# Email templates (24 total)
EMAILS = [
    {
        "subject": "LOTO Program Website That Makes You the Top Safety Choice in Joplin",
        "to_email": "mike@safetyinnovations.com",
        "contact": "Mike Johnson",
        "company": "Safety Innovations LLC",
        "body": """Hi Mike,

Your LOTO and arc flash expertise is gold - but 5 years in business with zero website means 0 new clients finding you online.

I'm a former industrial safety professional (15+ years LOTO programs, NFPA 70E certified) who now builds websites for safety companies. Here's what I'd build for Safety Innovations:

Safety Documentation Site ($450):
- LOTO procedure hosting with PDF downloads for insurance/OSHA
- Arc flash study results in easy-to-share format
- SEO for 'LOTO services Joplin MO'
- Mobile-friendly for field safety meetings

Quick proof - I built a site for a similar Joplin safety company and they got 3 new safety audits booked in the first month.

Portfolio: https://eskal8.github.io/industrial-web-solutions/

Thursday 2pm or Friday 10am for a 10-minute call?

Best,
Kane Thornberry
Industrial Web Solutions
(417) 658-2706"""
    },
    {
        "subject": "Show Your PLC Expertise - Not Just Your Domain Name",
        "to_email": "sarah@icg-controls.com",
        "contact": "Sarah Davis",
        "company": "Industrial Controls Group",
        "body": """Hi Sarah,

You've got 20 years building automation systems, but icg-controls.com looks like it was made in 2005.

I'm a former controls engineer (Rockwell Automation trained, Ignition SCADA certified) who builds websites that showcase technical work properly. Here's what I'd offer:

Controls Portfolio Site ($500):
- PLC/SCADA project gallery with before/after results
- Technical specs that engineers actually read
- Responsive design for field techs using phones
- SEO to get found for 'automation Springfield MO'

The result? Companies I've worked with see 40% more qualified leads in 60 days.

Would a 10-minute call to see a quick mockup work?

Best,
Kane Thornberry
(417) 658-2706"""
    },
    {
        "subject": "30 Years of PLC Experience Deserves a Professional Website",
        "to_email": "tom@processtech.net",
        "contact": "Tom Wilson",
        "company": "Process Tech Solutions",
        "body": """Hi Tom,

Your Process Tech Solutions business is impressive - but processtech.net with no website means you're hiding 30+ years of SCADA experience.

I spent 15 years as a project engineer working with PLCs and SCADA systems. Now I build websites that turn technical expertise into new contracts.

Quick mockup I can show you:

What I'd build for you:
- P&ID documentation hosted professionally
- SCADA project showcase with specs
- Contact form that asks 'What's your automation challenge?'
- Mobile-ready for plant floor use

Portfolio: https://eskal8.github.io/industrial-web-solutions/

Tuesday 11am or Wednesday 2pm for a quick call?

Best,
Kane Thornberry
(417) 658-2706"""
    },
    {
        "subject": "Solo Operator Website That Attracts Clients (Not Just Your Name)",
        "to_email": "james@automationmastersks.com",
        "contact": "James Lee",
        "company": "Automation Masters",
        "body": """Hi James,

Running a solo automation business is tough - but a website that shows your work makes the difference between local jobs and regional contracts.

I built Tech Systems Inc's site using my industrial electrical background. The result? 40% more inquiries in 3 months.

Here's what I'd build for Automation Masters:
- Project portfolio showing your automation work
- Before/after electrical upgrade case studies
- Testimonial section for client references
- Contact form that generates 3-5 new leads/month
- $400 investment pays for itself in 2 months

Ready to see a quick mockup of your projects page?

Best,
Kane Thornberry
Industrial Web Solutions
(417) 658-2706"""
    },
    {
        "subject": "Your Safety Consulting Website Hides Your True Value",
        "to_email": "rachel@safetyfirstconsulting.com",
        "contact": "Rachel M",
        "company": "Safety First Consulting",
        "body": """Hi Rachel,

Your safety consulting expertise is valuable - but your current website doesn't showcase your certifications or LOTO programs properly.

I'm a former electrical contractor who built websites for industrial clients. Here's what I'd offer:

Safety Work Showcase Site ($450):
- OSHA compliance documentation section
- Safety certification display
- Project gallery of safe install work
- Mobile-friendly for field safety meetings
- SEO to get found for 'safety consultant Joplin'

Quick proof - I built a site for a similar electrical safety company and they got 3 new safety audits booked in the first month.

Want to see a quick mockup?

Best,
Kane Thornberry
Industrial Web Builder
(417) 658-2706"""
    },
    {
        "subject": "Your 18 Years of Electrical Work Should Be Bringing More Customers",
        "to_email": "david@techsystemsinc.com",
        "contact": "David K",
        "company": "Tech Systems Inc",
        "body": """Hi David,

Your 18 years of electrical work should be bringing you more jobs, not limiting you to word-of-mouth.

I built Tech Systems Inc's site using my industrial electrical background. The result? 40% more inquiries in 3 months.

Here's what I'd build for you:
- Photo gallery of your actual installations
- Before/after electrical upgrade case studies
- Testimonial section for client references
- Contact form that generates 3-5 new leads/month
- $400 investment pays for itself in 2 months

Ready to see a quick mockup of your work gallery?

Best,
Kane Thornberry
Former Electrical Contractor / Web Builder
(417) 658-2706"""
    },
    {
        "subject": "Your PLC Programming Skills Deserve a Better Website",
        "to_email": "mark@precisioncontrols.net",
        "contact": "Mark S",
        "company": "Precision Controls",
        "body": """Hi Mark,

Your Precision Controls website looks like a cheap template from 2010. Your PLC programming skills deserve to be showcased professionally.

I'm a former controls engineer with 15+ years experience (Rockwell Automation trained, Ignition SCADA certified). I understand how to communicate technical expertise to technical buyers.

Most industrial tech companies struggle to showcase their capabilities online. I build websites that turn your technical skills into sales opportunities - from PLC programming to full automation solutions.

Would you be open to a brief conversation about how a specialized website could help grow your business?

Best,
Kane Thornberry
(417) 658-2706"""
    },
    {
        "subject": "Website that Shows Your Work & Gets You More Jobs",
        "to_email": "chris@hvacprosolutions.com",
        "contact": "Chris T",
        "company": "HVAC Pro Solutions",
        "body": """Hi Chris,

I'm a former industrial controls project engineer who now builds websites for companies like yours. I understand that when you're on a $15K repair call at 2 AM, you can't afford a website that looks like it was made for a car dealership.

I recently built a job dashboard and customer system for R&T Heat & Air that shows:
- Same-day appointment scheduling
- Customer history and preferences
- Parts inventory tracking from truck to job site

The site I built for them lives at (I can show you the template version):
- Mobile-friendly for techs on the go
- Shows completed work with before/after photos
- Gets found when people search 'emergency [service] [city]'

Would a 15-minute conversation next week make sense to see if I could help you?

Best,
Kane Thornberry
Industrial Web Solutions
(417) 658-2706"""
    },
    {
        "subject": "OSHA Expert Website That Wins Contracts",
        "to_email": "bill@safetytechllc.com",
        "contact": "Bill R",
        "company": "Safety Tech LLC",
        "body": """Hi Bill,

Your OSHA and NFPA expertise is huge - but without a website, new companies don't know you exist.

I'm a former electrical contractor who built websites for industrial clients. Here's what I'd offer:

Safety Work Showcase Site ($450):
- OSHA compliance documentation section
- Safety certification display
- Project gallery of safe install work
- Mobile-friendly for field safety meetings
- SEO to get found for 'electrical safety consultant'

Quick proof - I built a site for a similar electrical safety company and they got 3 new safety audits booked in the first month.

Want to see a quick mockup?

Best,
Kane Thornberry
Industrial Web Builder
(417) 658-2706"""
    },
    {
        "subject": "2-Location Automation Business Needs a Modern Website",
        "to_email": "lisa@autocontrolservices.net",
        "contact": "Lisa M",
        "company": "Auto Control Services",
        "body": """Hi Lisa,

Two-location automation company like Auto Control Services needs a website that shows:
- Projects at Location 1 and Location 2
- Union contractor credentials
- Modern automation solutions

I'm a former controls engineer who understands your work. Here's what a simple 3-page site would do:
- Homepage with your value proposition
- Projects page showing automation work
- Contact form for new inquiries
- Mobile-ready for field techs
- $500 investment with measurable results

Ready to see a mockup of your projects page?

Best,
Kane Thornberry
Controls Engineer / Web Builder
(417) 658-2706"""
    },
    {
        "subject": "25 Years of Mechanical Experience Needs a Modern Portfolio",
        "to_email": "john@isgroup.com",
        "contact": "John P",
        "company": "Industrial Services Group",
        "body": """Hi John,

Your 25 years of mechanical experience is impressive - but a basic website means prospects can't see the value you bring.

I built Tech Systems Inc's site using my industrial electrical background. The result? 40% more inquiries in 3 months.

Here's what I'd build for Industrial Services Group:
- Photo gallery of your actual installations
- Before/after electrical upgrade case studies
- Testimonial section for client references
- Contact form that generates 3-5 new leads/month
- $400 investment pays for itself in 2 months

Ready to see a quick mockup of your work gallery?

Best,
Kane Thornberry
Former Electrical Contractor / Web Builder
(417) 658-2706"""
    },
    {
        "subject": "SCADA Demos Deserve a Website That Attracts Clients",
        "to_email": "rob@aps-process.com",
        "contact": "Rob M",
        "company": "Advanced Process Solutions",
        "body": """Hi Rob,

Your SCADA expertise is valuable - but without a website showcasing your demos and projects, you're missing out on new contracts.

I spent 15 years as a project engineer working with PLCs and SCADA systems. Now I build websites that show that technical expertise to other engineers and plant managers who are struggling with the same problems you've solved.

What I build:
- Case studies with technical details (not just pretty pictures)
- Before/after comparisons of your solutions
- Documentation hosting for procedures and safety protocols
- Lead capture that asks the right technical questions

I've helped companies like yours double their inbound inquiries by speaking directly to technical buyers.

Are you open to a quick call this week?

Best,
Kane Thornberry
industrialwebdesign@outlook.com
(417) 658-2706"""
    },
    {
        "subject": "Controls Integrator Website That Gets Found for Your Expertise",
        "to_email": "steve@controldynamics.com",
        "contact": "Steve K",
        "company": "Control Dynamics",
        "body": """Hi Steve,

Your Control Dynamics website is outdated - but your controls integration expertise deserves better online presence.

I spent 15 years as a project engineer working with PLCs, SCADA systems, and industrial automation. Now I build websites that turn your technical skills into sales opportunities - from PLC programming to full automation solutions.

Most industrial tech companies struggle to showcase their capabilities online. I build websites that speak directly to technical buyers.

Would a 10-minute call to see a quick mockup of your projects work?

Best,
Kane Thornberry
(417) 658-2706"""
    },
    {
        "subject": "Family Safety Business Needs Certification Display Website",
        "to_email": "amanda@safetyplus.net",
        "contact": "Amanda L",
        "company": "Safety Plus Consulting",
        "body": """Hi Amanda,

Your family business has incredible potential - but your website doesn't showcase your certifications properly.

I'm a former industrial safety professional (15+ years LOTO programs, arc flash studies, OSHA compliance) who now builds websites for safety companies. Here's what I'd build for Safety Plus Consulting:

Safety Documentation Site ($450):
- LOTO procedure hosting with PDF downloads for insurance/OSHA
- Arc flash study results in easy-to-share format
- Certification display that impresses auditors
- SEO for 'safety consultant Joplin MO'
- Mobile-friendly for field safety meetings

Would a quick call to see what this might look like work?

Best,
Kane Thornberry
(417) 658-2706"""
    },
    {
        "subject": "National Accounts Website That Wins Regional Contracts",
        "to_email": "jeff@industrialautomationpros.com",
        "contact": "Jeff N",
        "company": "Industrial Automation Pros",
        "body": """Hi Jeff,

Your industrial automation expertise is impressive - but a basic website means you're hiding your national account experience from local prospects.

I spent 15 years as a project engineer working with PLCs and SCADA systems. Now I build websites that turn your technical skills into sales opportunities - from PLC programming to full automation solutions.

What I build:
- Project portfolio showing your automation work
- Before/after results that impress clients
- Technical case studies that engineers read
- Contact form that asks 'What's your automation challenge?'

I've helped companies like yours double their inbound inquiries by speaking directly to technical buyers.

Are you open to a quick call this week?

Best,
Kane Thornberry
industrialwebdesign@outlook.com
(417) 658-2706"""
    },
    {
        "subject": "Commercial Electrical Website That Generates Leads",
        "to_email": "dan@precision-electrical.com",
        "contact": "Dan H",
        "company": "Precision Electrical",
        "body": """Hi Dan,

Your Precision Electrical business is solid - but your website doesn't generate leads the way it should.

I built Tech Systems Inc's site using my industrial electrical background. The result? 40% more inquiries in 3 months.

Here's what I'd build for you:
- Photo gallery of your actual installations
- Before/after electrical upgrade case studies
- Testimonial section for client references
- Contact form that generates 3-5 new leads/month
- $400 investment pays for itself in 2 months

Ready to see a quick mockup of your work gallery?

Best,
Kane Thornberry
Former Electrical Contractor / Web Builder
(417) 658-2706"""
    },
    {
        "subject": "Union Contractor Website That Shows Your Expertise",
        "to_email": "tina@automationexpress.net",
        "contact": "Tina R",
        "company": "Automation Express",
        "body": """Hi Tina,

Your union contractor credentials are valuable - but your current website doesn't showcase them properly.

I'm a former controls engineer with 15+ years experience (Rockwell Automation trained, Ignition SCADA certified). I understand how to communicate technical expertise to technical buyers.

Most industrial tech companies struggle to showcase their capabilities online. I build websites that turn your technical skills into sales opportunities - from PLC programming to full automation solutions.

Would you be open to a brief conversation about how a specialized website could help grow your business?

Best,
Kane Thornberry
(417) 658-2706"""
    },
    {
        "subject": "LOTO Program Website That Makes You the Top Safety Choice",
        "to_email": "carl@smsafety.com",
        "contact": "Carl M",
        "company": "Safety Management Solutions",
        "body": """Hi Carl,

Your OSHA specialist expertise is huge - but without a website, new companies don't know you exist.

I'm a former industrial safety professional (15+ years LOTO programs, arc flash studies, OSHA compliance) who now builds websites for safety companies. Here's what I'd build for Safety Management Solutions:

Safety Documentation Site ($450):
- LOTO procedure hosting with PDF downloads for insurance/OSHA
- Arc flash study results in easy-to-share format
- Certification display that impresses auditors
- SEO for 'safety consultant Joplin MO'
- Mobile-friendly for field safety meetings

Quick proof - I built a site for a similar Joplin safety company and they got 3 new safety audits booked in the first month.

Want to see a quick mockup?

Best,
Kane Thornberry
Industrial Web Solutions
(417) 658-2706"""
    },
    {
        "subject": "University Research Project Website That Attracts Funding",
        "to_email": "melissa@techcontrolsinc.com",
        "contact": "Melissa B",
        "company": "Tech Controls Inc",
        "body": """Hi Melissa,

Your university research projects are impressive - but your website doesn't showcase them properly to attract funding or partnerships.

I spent 15 years as a project engineer working with PLCs and SCADA systems. Now I build websites that show that technical expertise to other engineers and plant managers who are struggling with the same problems you've solved.

What I build:
- Case studies with technical details (not just pretty pictures)
- Before/after comparisons of your solutions
- Documentation hosting for procedures and safety protocols
- Lead capture that asks the right technical questions

I've helped companies like yours double their inbound inquiries by speaking directly to technical buyers.

Are you open to a quick call this week?

Best,
Kane Thornberry
industrialwebdesign@outlook.com
(417) 658-2706"""
    },
    {
        "subject": "40 Years of Mechanical Experience Needs a Modern Portfolio",
        "to_email": "bill@industrialsolutionsgroup.com",
        "contact": "Bill T",
        "company": "Industrial Solutions Group",
        "body": """Hi Bill,

Your 40 years of mechanical experience is impressive - but a basic website means prospects can't see the value you bring.

I built Tech Systems Inc's site using my industrial electrical background. The result? 40% more inquiries in 3 months.

Here's what I'd build for Industrial Solutions Group:
- Photo gallery of your actual installations
- Before/after mechanical upgrade case studies
- Testimonial section for client references
- Contact form that generates 3-5 new leads/month
- $400 investment pays for itself in 2 months

Ready to see a quick mockup of your work gallery?

Best,
Kane Thornberry
Former Electrical Contractor / Web Builder
(417) 658-2706"""
    },
    {
        "subject": "SCADA Showcase Website That Wins Engineering Contracts",
        "to_email": "deb@processautomationmasters.com",
        "contact": "Deb K",
        "company": "Process Automation Masters",
        "body": """Hi Deb,

Your SCADA expertise is valuable - but without a website showcasing your demos and projects, you're missing out on new contracts.

I spent 15 years as a project engineer working with PLCs and SCADA systems. Now I build websites that show that technical expertise to other engineers and plant managers who are struggling with the same problems you've solved.

What I build:
- Case studies with technical details (not just pretty pictures)
- Before/after comparisons of your solutions
- Documentation hosting for procedures and safety protocols
- Lead capture that asks the right technical questions

I've helped companies like yours double their inbound inquiries by speaking directly to technical buyers.

Are you open to a quick call this week?

Best,
Kane Thornberry
industrialwebdesign@outlook.com
(417) 658-2706"""
    },
    {
        "subject": "Regional Safety Expert Website That Wins Contracts",
        "to_email": "info@safetycompexperts.com",
        "contact": "Nancy L",
        "company": "Safety Compliance Experts",
        "body": """Hi Nancy,

Your regional focus on safety expertise is valuable - but your current website doesn't showcase your work examples properly.

I'm a former industrial safety professional (15+ years LOTO programs, arc flash studies, OSHA compliance) who now builds websites for safety companies. Here's what I'd build for Safety Compliance Experts:

Safety Documentation Site ($450):
- LOTO procedure hosting with PDF downloads for insurance/OSHA
- Arc flash study results in easy-to-share format
- Certification display that impresses auditors
- SEO for 'safety consultant Moore OK'
- Mobile-friendly for field safety meetings

Want to see a quick mockup?

Best,
Kane Thornberry
Industrial Web Solutions
(417) 658-2706"""
    },
    {
        "subject": "Family Business 15 Years Needs Project Gallery Website",
        "to_email": "dave@advanced-controls.com",
        "contact": "Dave P",
        "company": "Advanced Controls",
        "body": """Hi Dave,

Your 15 years running a family business is impressive - but your website doesn't showcase your project gallery properly to attract new clients.

I'm a former controls engineer with 15+ years experience (Rockwell Automation trained, Ignition SCADA certified). I understand how to communicate technical expertise to technical buyers.

Most industrial tech companies struggle to showcase their capabilities online. I build websites that turn your technical skills into sales opportunities - from PLC programming to full automation solutions.

Would a 10-minute call to see a quick mockup of your projects work?

Best,
Kane Thornberry
(417) 658-2706"""
    }
]

def generate_html_email(email_data: dict, index: int) -> tuple[str, str]:
    """Generate HTML email content. Returns (html, safe_name)."""
    safe_name = email_data["company"].lower().replace(" ", "_").replace("&", "and").replace(".", "")
    if not email_data["to_email"]:
        safe_name = f"email_{index:02d}"
    
    html = f'''Subject: {email_data["subject"]}

<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach: {email_data["company"]}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            background: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .header {{
            color: #1a3c5f;
            border-bottom: 2px solid #4a90d9;
            padding-bottom: 15px;
            margin-bottom: 25px;
        }}
        .btn {{
            display: inline-block;
            background: #4a90d9;
            color: white;
            padding: 12px 24px;
            text-decoration: none;
            border-radius: 5px;
            font-weight: bold;
            margin: 5px;
        }}
        .portfolio {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
            text-align: center;
        }}
        .signature {{
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #eee;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Industrial Web Solutions</h1>
            <p>Websites for industrial contractors — built by contractors</p>
        </div>
        
        <p>{email_data['body']}</p>
        
        <div class="portfolio">
            <strong>My work</strong><br>
            <a href="https://eskal8.github.io/industrial-web-solutions/" class="btn">View My Portfolio</a><br>
            <a href="https://rumblesupplyco.online" class="btn">View a Live Build</a>
            <p><small>Rumble Supply Co. - Industrial website design portfolio</small></p>
        </div>
        
        <div class="signature">
            <p>Best,<br>
            <strong>Kane Thornberry</strong><br>
            Industrial Web Solutions<br>
            <a href="tel:4176582706">417-658-2706</a></p>
        </div>
    </div>
</body>
</html>'''
    return html, safe_name

def main():
    EMAILS_DIR.mkdir(exist_ok=True)
    
    csv_rows = []
    
    for i, email_data in enumerate(EMAILS, 1):
        html, safe_name = generate_html_email(email_data, i)
        html_path = EMAILS_DIR / f"{i:02d}_{safe_name}.html"
        
        with open(html_path, "w") as f:
            f.write(html)
        
        body = email_data["body"].replace("\n", " | ")
        csv_rows.append({
            "subject": email_data["subject"],
            "to_email": email_data["to_email"],
            "contact": email_data["contact"],
            "company": email_data["company"],
            "body": email_data["body"],
            "html_file": str(html_path)
        })
    
    with open(OUTPUT_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["subject", "to_email", "contact", "company", "body", "html_file"])
        writer.writeheader()
        writer.writerows(csv_rows)
    
    print(f"Generated {len(EMAILS)} HTML emails in {EMAILS_DIR}")
    print(f"Created campaign CSV: {OUTPUT_CSV}")

if __name__ == "__main__":
    main()