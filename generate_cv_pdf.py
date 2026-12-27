"""Generate a professional PDF CV from structured content using HTML+CSS and WeasyPrint."""

import os
from weasyprint import HTML

# ── Content Data (same as generate_cv_docx.py) ────────────────────────────────

CONTACT_ITEMS = [
    ("text", "Ho Chi Minh city, Viet Nam", ""),
    ("link", "tranngoctuan391@gmail.com", "mailto:tranngoctuan391@gmail.com"),
    ("link", "LinkedIn", "https://www.linkedin.com/in/meotism/"),
    ("link", "GitHub", "https://github.com/meotism"),
    ("link", "Blogs", "https://dev.to/meotism"),
    ("link", "Portfolio", "https://meotism.streamlit.app/"),
]

SUMMARY = 'Software Engineer with 5+ years of experience building scalable backend systems across Generative AI, Healthcare, CRM, and Payment domains. Currently at Skylink Group, building the backend for MagicSwap, an AI photo and video editing app: multi-provider image and video generation pipelines (fal.ai, Google Gemini, OpenAI), subscription billing with RevenueCat, BigQuery analytics, and CI/CD on Kubernetes and Google Cloud Platform (GCP). Proficient in Python, TypeScript, Go, and SQL/NoSQL databases (PostgreSQL, MongoDB, Firestore), with a track record of migrating 3 billion records, reducing report run time by 30%, and integrating 10+ third-party services.'

SKILLS = [('Programming Languages', 'Python, Go, C#, TypeScript', '', ''),
 ('Industries', 'Healthcare, Payment, CRM, Generative AI, Technology Solutions', '', ''),
 ('Frameworks &amp; Libraries',
  'Flask, Django, NestJS, Next.js, React, Echo, Gorm, Goose, SQLAlchemy, Celery, Pandas, NumPy, '
  'Scikit-learn, Streamlit',
  '',
  ''),
 ('Database Management Systems', 'MongoDB, PostgreSQL, MySQL, Oracle, Supabase, Firestore, BigQuery', '', ''),
 ('Source control', 'Git, GitHub, GitLab', '', ''),
 ('Code structure &amp; architecture', 'Clean Architecture, Microservices, Monolithic', '', ''),
 ('Cloud, DevOps &amp; Tools',
  'GCP (Cloud Run, Cloud Functions, Cloud Tasks), AWS (EC2, EKS, S3, SES), Firebase, Kubernetes, Docker, '
  'Argo-CD, GitLab CI, CI/CD, Nginx, Redis, Elasticsearch, gRPC, REST APIs, MQTT, SSO, Swagger, Sentry, '
  'Bash, Linux, fal.ai, Vertex AI (Gemini), OpenAI API, RevenueCat, Adjust, MCP, Playwright',
  '',
  ''),
 ('Soft Skills', 'Time management, teamwork, business communication, technical documentation', '', '')]

EXPERIENCES = [{'company': 'Skylink Group',
  'role': 'Software Engineer',
  'project': 'MagicSwap AI',
  'date': 'Dec 2025 - Present',
  'project_url': '',
  'bullets': ['Architected and deployed cloud-native backend services on GCP and Kubernetes with Argo-CD '
              'GitOps and GitLab CI, using Python, TypeScript, PostgreSQL, Redis, Firestore and BigQuery',
              'Built a multi-provider generative AI pipeline for image and video features on mobile and web, '
              'with a versioned model catalog shared across backend, CMS and internal tools; onboarded 40+ '
              'models and led migrations ahead of provider deprecations',
              'Improved pipeline reliability and cost control with idempotent submissions, error-aware '
              'retries, request tracing, an AI cost ledger and per-user quotas',
              'Integrated RevenueCat subscription billing for mobile and web, attribution events and '
              'transactional email; built a market-based recommendation service on BigQuery',
              'Developed an internal BI portal (Next.js, Flask, BigQuery) for acquisition, retention, '
              'monetization and AI cost analytics, with a natural-language assistant and an MCP server for '
              'AI agents',
              'Owned cloud billing and DevOps operations: detected an exposed SDK credential through billing '
              'alerts, rotated keys, enforced Firebase App Check and reduced storage and CDN costs'],
  'stack': 'Python, TypeScript, Firebase Cloud Functions, Firestore, BigQuery, PostgreSQL, Redis, Next.js, '
           'NestJS, Flask, gRPC, GCP, AWS, Kubernetes, Argo-CD, GitLab CI, Docker, RevenueCat, fal.ai, '
           'Gemini, OpenAI, MCP'},
 {'company': 'Base Business Solutions',
  'role': 'Software Engineer',
  'project': 'CRM',
  'date': 'Mar 2025 - Dec 2025',
  'project_url': '',
  'bullets': ['Migrated 3 billion purchase-order and bill records and implemented the Loyalty service',
              'Built MongoDB troubleshooting tools to add and remove indexes, monitor slow queries and '
              'manage configuration settings',
              'Implemented and maintained call-center features that capture missed-call interactions and '
              'create agent tasks, plus action logs, daily user activity tracking and workflows',
              'Optimized MongoDB aggregation pipelines and report APIs, reducing run time by 30%, and added '
              'user-activity tracking and time-series reports to the Report service',
              'Added article update history to the Knowledge Base service'],
  'stack': 'Django, Celery, Docker, daphne, MongoDB, pandas, marshmallow, threading, podman, Redis, Postman, '
           'GitLab, SMTP, MSSQL, Monstache, Elasticsearch'},
 {'company': 'FPT Corporation',
  'role': 'Software Engineer',
  'project': 'Metadoc',
  'date': 'Mar 2023 - Feb 2025',
  'project_url': 'http://METADOC.VN',
  'bullets': ['Developed a workflow system for patient treatment booking, health profile management and '
              'visualization of health and activity data to support diagnosis, reducing medical examination '
              'time by 30% and increasing participants by 1.2 times',
              'Designed and implemented database schemas, backend services and APIs with tests, serving '
              'about 2,000 requests per day',
              'Integrated third-party services (Garmin, Zalo, Facebook, Agora, Foxpay) and optimized '
              'workflows, reducing bugs and improving efficiency by 20%'],
  'stack': 'Python, Flask, MQTT, Redis, nginx, Consul, uWSGI, NodeJS, MongoDB, Webhook, SSO, PostgreSQL, '
           'GitLab, Firebase, Docker, Docker Compose, Crontab, Postman, SMTP, minIO'},
 {'company': 'Executionlab.asia',
  'role': 'Backend Developer',
  'project': 'Medipathy',
  'date': 'Jun 2022 - Mar 2023',
  'project_url': 'https://medipathy.doctorsfile.jp/',
  'bullets': ['Integrated in-app messaging, email and push notification services for clinic operations, '
              'enabling broadcast announcements and faster task assignment and improving performance by 25%',
              'Mentored new team members, conducted code reviews and refactored code, cutting code lines and '
              'file storage by 10%',
              'Collaborated with teammates and clients to clarify business use cases and recommended '
              'cost-effective solutions'],
  'stack': 'Go, Echo, Sentry, Firebase, Redis, AWS SES, Swagger, MySQL, GitHub, Docker, Docker Compose, '
           'bash, S3, Crontab'},
 {'company': 'Paynetvn',
  'role': 'Database Administrator Intern',
  'project': 'Paynetvn',
  'date': 'Oct 2021 - Jan 2022',
  'project_url': 'https://business.paynetvn.com/',
  'bullets': ['Migrated application data from MSSQL to Oracle and wrote stored procedures and triggers to '
              'match workflow requirements',
              'Wrote scripts and generated test data with Mockaroo; Postman testing uncovered 24% of the '
              "service's bugs"],
  'stack': 'Mockaroo, Postman, C#, Winform, MSSQL, Oracle'}]

EDUCATION = {
    "name": "University of Science",
    "url": "https://en.hcmus.edu.vn/",
    "degree": "Bachelor of Engineering, Major in Information System",
    "date": "2018 - 2022",
}

CERTIFICATIONS = [('IBM Artificial Intelligence Fundamentals',
  'https://www.credly.com/badges/3eb302a6-0853-4426-a9e7-aeeea4fb25ae',
  'IBM SkillsBuild',
  'Dec 2026'),
 ('Introduction to CIP',
  'https://learn.opswatacademy.com/certificate/PmQotNbt5w',
  'OPSWAT Academy',
  'May 2026'),
 ('MongoDB Schema Design Optimization Skill Badge',
  'https://www.credly.com/badges/e0d5028c-052f-4233-a8f1-f07c75f2c4dd',
  'MongoDB',
  'Apr 2025'),
 ("From Relational Model (SQL) to MongoDB's Document Model",
  'https://www.credly.com/badges/d74de94a-1159-4fa0-ba3c-2f16f3760626',
  'MongoDB',
  'Apr 2025'),
 ('Python Mega Course: Learn Python in 60 Days, Build 20 Apps',
  'https://www.udemy.com/certificate/UC-a6ebd616-77d3-4f7e-8235-92a8583ada31/',
  'Udemy',
  'Aug 2024'),
 ('SQL (Intermediate) Certificate',
  'https://www.hackerrank.com/certificates/65fd556eb895',
  'HackerRank',
  'Mar 2023'),
 ('VNU-EPT: B1.2', 'https://www.etcvnu.edu.vn/en', 'VietNam National University', 'May 2022')]

PROJECTS = [('Quan Ly Chi Tieu | Group Expense App with AI Receipt Scanning',
  '(Next.js, React, TypeScript, Supabase, Upstash Redis, Gemini, Zod, Playwright, Zalo Bot)',
  [('Website', 'https://quan-ly-chi-tieu-xi.vercel.app/')],
  'Receipt photo to structured JSON, confirmed by the user before saving. Evaluated on 40 receipt photos, plus 16 blurred ones held out for testing; every misread in the blurred set was flagged for review'),
 ('Meotism Studio | AI Short-Video Production Pipeline',
  '(Python, Playwright, FFmpeg)',
  [('Instagram', 'https://www.instagram.com/meotism/')],
  'Scripting, clip checks, rendering, scheduling and reporting across 4 platforms. 100+ videos published; top reel 144K views'),
 ('Bomb IT 3D | Interactive 3D Game Demo',
  '(JavaScript, Three.js, WebGL)',
  [('Website', 'https://meotism.github.io/Three.js/'), ('GitHub', 'https://github.com/meotism/Three.js')]),
 ('F&amp;B Multi-channel | Multi-channel Food &amp; Beverage Order Management',
  '(JavaScript, TypeScript, PLpgSQL, Supabase, Vercel Cron, Playwright, Service Workers)',
  [('Website', 'https://meotism.github.io/F-B-multi-channel/'),
   ('GitHub', 'https://github.com/meotism/F-B-multi-channel')]),
 ('Cap cuu cuu ho | Simulation SOS Emergency Vietnam map system',
  '(Python, Flask, OSM, Google S2)',
  [('Website', 'https://meotism.github.io/Cap-cuu-cuu-ho/'),
   ('GitHub', 'https://github.com/meotism/Cap-cuu-cuu-ho')]),
 ("Chatbot's Phi | Chatbot assistant website",
  '(Python, LLM, Streamlit, Hugging Face, SpeechRecognition)',
  [('Website', 'https://phi-chatbot.streamlit.app/'),
   ('GitHub', 'https://github.com/meotism/chatbot/blob/main/streamlit_app.py')])]


# ── HTML Builder ───────────────────────────────────────────────────────────────

CSS = """
@page {
    size: A4;
    margin: 1.5cm 2cm;
}
body {
    font-family: Calibri, Arial, Helvetica, sans-serif;
    font-size: 10pt;
    color: #000;
    line-height: 1.35;
    margin: 0;
    padding: 0;
}
a {
    color: #1155CC;
    text-decoration: none;
}
a:hover {
    text-decoration: underline;
}
.title {
    text-align: center;
    font-size: 18pt;
    margin-bottom: 2pt;
}
.title .bold {
    font-weight: bold;
}
.contact {
    text-align: center;
    font-size: 10pt;
    margin-bottom: 8pt;
    color: #000;
}
.section-header {
    font-size: 12pt;
    font-weight: bold;
    border-bottom: 1.5pt solid #1155CC;
    padding-bottom: 2pt;
    margin-top: 10pt;
    margin-bottom: 4pt;
}
.summary, .pastimes {
    margin-bottom: 2pt;
    text-align: justify;
}
.skill-line {
    margin: 1pt 0;
}
.skill-label {
    font-weight: bold;
}
.exp-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-top: 6pt;
    margin-bottom: 2pt;
}
.exp-left {
    font-weight: bold;
    font-size: 10pt;
}
.exp-right {
    font-weight: bold;
    font-size: 10pt;
    text-align: right;
    white-space: nowrap;
}
.exp-right .project-name {
    font-variant: small-caps;
}
ul {
    margin: 2pt 0 2pt 18pt;
    padding: 0;
}
li {
    margin: 1pt 0;
}
.stack-line {
    margin: 2pt 0 6pt 18pt;
    font-size: 9pt;
    color: #333;
}
.stack-label {
    font-weight: bold;
}
.edu-line {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-top: 4pt;
}
.edu-left {
    font-weight: bold;
}
.edu-right {
    text-align: right;
    white-space: nowrap;
}
.cert-line {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin: 1pt 0;
}
.cert-right {
    text-align: right;
    white-space: nowrap;
    margin-left: 12pt;
}
.project-line {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin: 1pt 0;
}
.project-left {
    flex: 1;
}
.project-name-bold {
    font-weight: bold;
}
.project-links {
    text-align: right;
    white-space: nowrap;
    margin-left: 8pt;
}
"""


def build_contact_html():
    parts = []
    for item in CONTACT_ITEMS:
        if item[0] == "text":
            parts.append(item[1])
        elif item[0] == "link":
            parts.append(f'<a href="{item[2]}">{item[1]}</a>')
    return " &bull; ".join(parts)


def build_skills_html():
    lines = []
    for row in SKILLS:
        label1, value1, label2, value2 = row
        line = f'<div class="skill-line"><span class="skill-label">{label1}:</span> {value1}'
        if label2 and value2:
            line += f'&nbsp;&nbsp;&nbsp;&nbsp;<span class="skill-label">{label2}:</span> {value2}'
        line += "</div>"
        lines.append(line)
    return "\n".join(lines)


def build_experience_html():
    sections = []
    for exp in EXPERIENCES:
        # Header line
        left = f'{exp["company"]} / <span style="font-variant:small-caps">{exp["role"]}</span>'
        project_text = exp["project"]
        if exp.get("project_url"):
            project_text = f'<a href="{exp["project_url"]}">{exp["project"]}</a>'
        right = f'<span class="project-name">{project_text}</span> / {exp["date"]}'

        html = f'<div class="exp-header"><div class="exp-left">{left}</div><div class="exp-right">{right}</div></div>'

        # Bullet points
        html += "<ul>"
        for bullet in exp["bullets"]:
            html += f"<li>{bullet}</li>"
        html += "</ul>"

        # Stack
        html += f'<div class="stack-line"><span class="stack-label">Stack:</span> {exp["stack"]}</div>'
        sections.append(html)
    return "\n".join(sections)


def build_education_html():
    return (
        f'<div class="edu-line">'
        f'<div class="edu-left"><a href="{EDUCATION["url"]}">{EDUCATION["name"]}</a>'
        f' / {EDUCATION["degree"]}</div>'
        f'<div class="edu-right">{EDUCATION["date"]}</div>'
        f"</div>"
    )


def build_certifications_html():
    lines = []
    for name, url, issuer, date in CERTIFICATIONS:
        lines.append(
            f'<div class="cert-line">'
            f'<div><a href="{url}">{name}</a></div>'
            f'<div class="cert-right">{issuer} | {date}</div>'
            f"</div>"
        )
    return "\n".join(lines)


def build_projects_html():
    lines = []
    for name, tech, links, *detail in PROJECTS:
        link_parts = [f'<a href="{url}">{text}</a>' for text, url in links]
        links_html = " | ".join(link_parts)
        lines.append(
            f'<div class="project-line">'
            f'<div class="project-left"><span class="project-name-bold">{name}</span> {tech}</div>'
            f'<div class="project-links">{links_html}</div>'
            f"</div>"
            + "".join(f"<div>{d}</div>" for d in detail)
        )
    return "\n".join(lines)


def build_html():
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{CSS}</style>
</head>
<body>

<div class="title">Tran Ngoc Tuan | <span class="bold">Software Engineer</span></div>
<div class="contact">{build_contact_html()}</div>

<div class="section-header">SUMMARY</div>
<div class="summary">{SUMMARY}</div>

<div class="section-header">SKILLS</div>
{build_skills_html()}

<div class="section-header">PROFESSIONAL EXPERIENCE</div>
{build_experience_html()}

<div class="section-header">EDUCATION</div>
{build_education_html()}

<div class="section-header">CERTIFICATIONS &amp; AWARDS</div>
{build_certifications_html()}

<div class="section-header">PROJECTS</div>
{build_projects_html()}


</body>
</html>"""


def generate_pdf(output_path):
    html_content = build_html()
    HTML(string=html_content).write_pdf(output_path)
    print(f"Generated: {output_path}")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "assets", "resume.pdf")
    generate_pdf(output_path)
