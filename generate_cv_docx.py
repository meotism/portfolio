"""Generate a professional DOCX CV from structured content data."""

import os
from docx import Document
from docx.shared import Pt, Inches, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# ── Constants ──────────────────────────────────────────────────────────────────
BLUE = RGBColor(0x11, 0x55, 0xCC)
BLACK = RGBColor(0x00, 0x00, 0x00)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)
FONT_NAME = "Calibri"
TITLE_SIZE = Pt(18)
SECTION_HEADER_SIZE = Pt(12)
BODY_SIZE = Pt(10)
SMALL_SIZE = Pt(9)
BULLET_SEP = " \u2022 "

# ── Content Data ───────────────────────────────────────────────────────────────
CONTACT_ITEMS = [
    ("text", "Ho Chi Minh city, Viet Nam"),
    ("link", "tranngoctuan391@gmail.com", "mailto:tranngoctuan391@gmail.com"),
    ("link", "LinkedIn", "https://www.linkedin.com/in/meotism/"),
    ("link", "GitHub", "https://github.com/meotism"),
    ("link", "Blogs", "https://dev.to/meotism"),
    ("link", "Portfolio", "https://meotism.streamlit.app/"),
]

SUMMARY = 'Software Engineer with 5+ years of experience building scalable backend systems across Generative AI, Healthcare, CRM, and Payment domains. Currently at Skylink Group, building the backend for MagicSwap, an AI photo and video editing app: multi-provider image and video generation pipelines (fal.ai, Google Gemini, OpenAI), subscription billing with RevenueCat, BigQuery analytics, and CI/CD on Kubernetes and Google Cloud Platform (GCP). Proficient in Python, TypeScript, Go, and SQL/NoSQL databases (PostgreSQL, MongoDB, Firestore), with a track record of migrating 3 billion records, reducing report run time by 30%, and integrating 10+ third-party services.'

SKILLS = [('Programming Languages', 'Python, Go, C#, TypeScript'),
 ('Industries', 'Healthcare, Payment, CRM, Generative AI, Technology Solutions'),
 ('Frameworks & Libraries',
  'Flask, Django, NestJS, Next.js, React, Echo, Gorm, Goose, SQLAlchemy, Celery, Pandas, NumPy, '
  'Scikit-learn, Streamlit'),
 ('Database Management Systems', 'MongoDB, PostgreSQL, MySQL, Oracle, Supabase, Firestore, BigQuery'),
 ('Source control', 'Git, GitHub, GitLab'),
 ('Code structure & architecture', 'Clean Architecture, Microservices, Monolithic'),
 ('Cloud, DevOps & Tools',
  'GCP (Cloud Run, Cloud Functions, Cloud Tasks), AWS (EC2, EKS, S3, SES), Firebase, Kubernetes, Docker, '
  'Argo-CD, GitLab CI, CI/CD, Nginx, Redis, Elasticsearch, gRPC, REST APIs, MQTT, SSO, Swagger, Sentry, '
  'Bash, Linux, fal.ai, Vertex AI (Gemini), OpenAI API, RevenueCat, Adjust, MCP, Playwright'),
 ('Soft Skills', 'Time management, teamwork, business communication, technical documentation')]

EXPERIENCES = [{'company_role': 'Skylink Group / Software Engineer',
  'project_date': 'MagicSwap AI / Dec 2025 - Present',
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
 {'company_role': 'Base Business Solutions / Software Engineer',
  'project_date': 'CRM / Mar 2025 - Dec 2025',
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
 {'company_role': 'FPT Corporation / Software Engineer',
  'project_date': 'Metadoc / Mar 2023 - Feb 2025',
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
 {'company_role': 'Executionlab.asia / Backend Developer',
  'project_date': 'Medipathy / Jun 2022 - Mar 2023',
  'project_url': 'https://medipathy.doctorsfile.jp/',
  'bullets': ['Integrated in-app messaging, email and push notification services for clinic operations, '
              'enabling broadcast announcements and faster task assignment and improving performance by 25%',
              'Mentored new team members, conducted code reviews and refactored code, cutting code lines and '
              'file storage by 10%',
              'Collaborated with teammates and clients to clarify business use cases and recommended '
              'cost-effective solutions'],
  'stack': 'Go, Echo, Sentry, Firebase, Redis, AWS SES, Swagger, MySQL, GitHub, Docker, Docker Compose, '
           'bash, S3, Crontab'},
 {'company_role': 'Paynetvn / Database Administrator Intern',
  'project_date': 'Paynetvn / Oct 2021 - Jan 2022',
  'project_url': 'https://business.paynetvn.com/',
  'bullets': ['Migrated application data from MSSQL to Oracle and wrote stored procedures and triggers to '
              'match workflow requirements',
              'Wrote scripts and generated test data with Mockaroo; Postman testing uncovered 24% of the '
              "service's bugs"],
  'stack': 'Mockaroo, Postman, C#, Winform, MSSQL, Oracle'}]

EDUCATION = {
    "name": "University of Science",
    "url": "https://en.hcmus.edu.vn/",
    "degree": " / Bachelor of Engineering, Major in Information System",
    "date": "2018 - 2022",
}

CERTIFICATIONS = [('IBM Artificial Intelligence Fundamentals',
  'https://www.credly.com/badges/3eb302a6-0853-4426-a9e7-aeeea4fb25ae',
  'IBM SkillsBuild | Dec 2026'),
 ('Introduction to CIP',
  'https://learn.opswatacademy.com/certificate/PmQotNbt5w',
  'OPSWAT Academy | May 2026'),
 ('MongoDB Schema Design Optimization Skill Badge',
  'https://www.credly.com/badges/e0d5028c-052f-4233-a8f1-f07c75f2c4dd',
  'MongoDB | Apr 2025'),
 ("From Relational Model (SQL) to MongoDB's Document Model",
  'https://www.credly.com/badges/d74de94a-1159-4fa0-ba3c-2f16f3760626',
  'MongoDB | Apr 2025'),
 ('Python Mega Course: Learn Python in 60 Days, Build 20 Apps',
  'https://www.udemy.com/certificate/UC-a6ebd616-77d3-4f7e-8235-92a8583ada31/',
  'Udemy | Aug 2024'),
 ('SQL (Intermediate) Certificate',
  'https://www.hackerrank.com/certificates/65fd556eb895',
  'HackerRank | Mar 2023'),
 ('VNU-EPT: B1.2', 'https://www.etcvnu.edu.vn/en', 'VietNam National University | May 2022')]

PROJECTS = [{'name': 'Quan Ly Chi Tieu',
  'desc': 'Group Expense App with AI Receipt Scanning',
  'tech': '(Next.js, React, TypeScript, Supabase, Upstash Redis, Gemini, Zod, Playwright, Zalo Bot)',
  'links': [('Website', 'https://quan-ly-chi-tieu-xi.vercel.app/')],
  'detail': 'Receipt photo to structured JSON, confirmed by the user before saving. Evaluated on 40 receipt photos, plus 16 blurred ones held out for testing; every misread in the blurred set was flagged for review'},
 {'name': 'Meotism Studio',
  'desc': 'AI Short-Video Production Pipeline',
  'tech': '(Python, Playwright, FFmpeg)',
  'links': [('Instagram', 'https://www.instagram.com/meotism/')],
  'detail': 'Scripting, clip checks, rendering, scheduling and reporting across 4 platforms. 100+ videos published; top reel 144K views'},
 {'name': 'Bomb IT 3D',
  'desc': 'Interactive 3D Game Demo',
  'tech': '(JavaScript, Three.js, WebGL)',
  'links': [('Website', 'https://meotism.github.io/Three.js/'),
            ('GitHub', 'https://github.com/meotism/Three.js')]},
 {'name': 'F&B Multi-channel',
  'desc': 'Multi-channel Food & Beverage Order Management',
  'tech': '(JavaScript, TypeScript, PLpgSQL, Supabase, Vercel Cron, Playwright, Service Workers)',
  'links': [('Website', 'https://meotism.github.io/F-B-multi-channel/'),
            ('GitHub', 'https://github.com/meotism/F-B-multi-channel')]},
 {'name': 'Cap cuu cuu ho',
  'desc': 'Simulation SOS Emergency Vietnam map system',
  'tech': '(Python, Flask, OSM, Google S2)',
  'links': [('Website', 'https://meotism.github.io/Cap-cuu-cuu-ho/'),
            ('GitHub', 'https://github.com/meotism/Cap-cuu-cuu-ho')]},
 {'name': "Chatbot's Phi",
  'desc': 'Chatbot assistant website',
  'tech': '(Python, LLM, Streamlit, Hugging Face, SpeechRecognition)',
  'links': [('Website', 'https://phi-chatbot.streamlit.app/'),
            ('GitHub', 'https://github.com/meotism/chatbot/blob/main/streamlit_app.py')]}]


# ── Helper Functions ───────────────────────────────────────────────────────────
def add_hyperlink(paragraph, text, url, color=BLUE, font_size=BODY_SIZE):
    """Add a clickable hyperlink to a paragraph."""
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = parse_xml(
        f'<w:hyperlink {nsdecls("w")} '
        f'r:id="{r_id}" '
        f'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f"</w:hyperlink>"
    )
    run_elem = parse_xml(
        f'<w:r {nsdecls("w")}>'
        f"<w:rPr>"
        f'<w:rFonts w:ascii="{FONT_NAME}" w:hAnsi="{FONT_NAME}"/>'
        f'<w:color w:val="{color}"/>'
        f'<w:sz w:val="{int(font_size.pt * 2)}"/>'
        f'<w:szCs w:val="{int(font_size.pt * 2)}"/>'
        f'<w:u w:val="single"/>'
        f"</w:rPr>"
        f"<w:t xml:space=\"preserve\">{text}</w:t>"
        f"</w:r>"
    )
    hyperlink.append(run_elem)
    paragraph._p.append(hyperlink)


def set_run_font(run, size=BODY_SIZE, bold=False, color=BLACK):
    """Apply font settings to a run."""
    run.font.name = FONT_NAME
    run.font.size = size
    run.font.bold = bold
    run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_NAME)


def add_section_header(doc, text):
    """Add a bold section header with a blue bottom border."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    set_run_font(run, size=SECTION_HEADER_SIZE, bold=True)

    # Add blue bottom border
    pPr = p._p.get_or_add_pPr()
    borders = parse_xml(
        f"<w:pBdr {nsdecls('w')}>"
        f'  <w:bottom w:val="single" w:sz="6" w:space="1" w:color="1155CC"/>'
        f"</w:pBdr>"
    )
    pPr.append(borders)
    return p


def add_left_right_line(doc, left_text, right_text, bold=True, size=BODY_SIZE):
    """Add a line with left text and right-aligned text using tab stops."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)

    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)

    run_left = p.add_run(left_text)
    set_run_font(run_left, size=size, bold=bold)

    p.add_run("\t")

    run_right = p.add_run(right_text)
    set_run_font(run_right, size=size, bold=bold)
    return p


def add_bullet_point(doc, text):
    """Add a bullet point paragraph."""
    p = doc.add_paragraph(style="List Bullet")
    p.clear()
    run = p.add_run(text)
    set_run_font(run, size=BODY_SIZE)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    return p


def add_stack_line(doc, stack_text):
    """Add a 'Stack:' line in smaller gray text."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.25)

    run_label = p.add_run("Stack: ")
    set_run_font(run_label, size=SMALL_SIZE, bold=True, color=DARK_GRAY)

    run_value = p.add_run(stack_text)
    set_run_font(run_value, size=SMALL_SIZE, color=DARK_GRAY)
    return p


def add_body_paragraph(doc, text):
    """Add a normal body text paragraph."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    set_run_font(run, size=BODY_SIZE)
    return p


# ── Document Assembly ──────────────────────────────────────────────────────────
def generate_docx(output_path):
    """Build the complete CV document."""
    doc = Document()

    # Page setup: A4 with 2cm margins
    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(15)
    section.bottom_margin = Mm(15)
    section.left_margin = Mm(20)
    section.right_margin = Mm(20)

    # Default style
    style = doc.styles["Normal"]
    style.font.name = FONT_NAME
    style.font.size = BODY_SIZE
    style.paragraph_format.space_after = Pt(0)
    style.paragraph_format.space_before = Pt(0)

    # Also configure List Bullet style
    if "List Bullet" in doc.styles:
        lb_style = doc.styles["List Bullet"]
        lb_style.font.name = FONT_NAME
        lb_style.font.size = BODY_SIZE

    # ── TITLE ──────────────────────────────────────────────────────────────
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_after = Pt(2)

    run1 = title_p.add_run("Tran Ngoc Tuan | ")
    set_run_font(run1, size=TITLE_SIZE)

    run2 = title_p.add_run("Software Engineer")
    set_run_font(run2, size=TITLE_SIZE, bold=True)

    # ── CONTACT LINE ───────────────────────────────────────────────────────
    contact_p = doc.add_paragraph()
    contact_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact_p.paragraph_format.space_after = Pt(6)

    for i, item in enumerate(CONTACT_ITEMS):
        if i > 0:
            sep_run = contact_p.add_run(BULLET_SEP)
            set_run_font(sep_run, size=BODY_SIZE)

        if item[0] == "text":
            r = contact_p.add_run(item[1])
            set_run_font(r, size=BODY_SIZE)
        elif item[0] == "link":
            add_hyperlink(contact_p, item[1], item[2], font_size=BODY_SIZE)

    # ── SUMMARY ────────────────────────────────────────────────────────────
    add_section_header(doc, "SUMMARY")
    add_body_paragraph(doc, SUMMARY)

    # ── SKILLS ─────────────────────────────────────────────────────────────
    add_section_header(doc, "SKILLS")
    for label, value in SKILLS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        run_label = p.add_run(f"{label}: ")
        set_run_font(run_label, size=BODY_SIZE, bold=True)
        run_value = p.add_run(value)
        set_run_font(run_value, size=BODY_SIZE)

    # ── PROFESSIONAL EXPERIENCE ────────────────────────────────────────────
    add_section_header(doc, "PROFESSIONAL EXPERIENCE")
    for exp in EXPERIENCES:
        add_left_right_line(doc, exp["company_role"], exp["project_date"])
        for bullet in exp["bullets"]:
            add_bullet_point(doc, bullet)
        add_stack_line(doc, exp["stack"])

    # ── EDUCATION ──────────────────────────────────────────────────────────
    add_section_header(doc, "EDUCATION")
    edu_p = doc.add_paragraph()
    edu_p.paragraph_format.space_before = Pt(4)
    edu_p.paragraph_format.space_after = Pt(2)

    tab_stops = edu_p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)

    add_hyperlink(edu_p, EDUCATION["name"], EDUCATION["url"], font_size=BODY_SIZE)
    run_degree = edu_p.add_run(EDUCATION["degree"])
    set_run_font(run_degree, size=BODY_SIZE, bold=True)
    edu_p.add_run("\t")
    run_date = edu_p.add_run(EDUCATION["date"])
    set_run_font(run_date, size=BODY_SIZE, bold=True)

    # ── CERTIFICATIONS & AWARDS ────────────────────────────────────────────
    add_section_header(doc, "CERTIFICATIONS & AWARDS")
    for cert_name, cert_url, cert_right in CERTIFICATIONS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)

        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)

        add_hyperlink(p, cert_name, cert_url, font_size=BODY_SIZE)
        p.add_run("\t")
        run_right = p.add_run(cert_right)
        set_run_font(run_right, size=BODY_SIZE)

    # ── PROJECT ────────────────────────────────────────────────────────────
    add_section_header(doc, "PROJECTS")
    for proj in PROJECTS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)

        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)

        # Project name (bold)
        title_text = proj["name"]
        if proj["desc"]:
            title_text += f" | {proj['desc']}"
        run_name = p.add_run(title_text + " ")
        set_run_font(run_name, size=BODY_SIZE, bold=True)

        # Tech stack
        run_tech = p.add_run(proj["tech"])
        set_run_font(run_tech, size=BODY_SIZE)

        # Links on the right
        p.add_run("\t")
        for j, (link_text, link_url) in enumerate(proj["links"]):
            if j > 0:
                sep = p.add_run(" | ")
                set_run_font(sep, size=BODY_SIZE)
            add_hyperlink(p, link_text, link_url, font_size=BODY_SIZE)

        if proj.get("detail"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            set_run_font(p.add_run(proj["detail"]), size=BODY_SIZE)

    # Save
    doc.save(output_path)
    print(f"Generated: {output_path}")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "assets", "resume.docx")
    generate_docx(output_path)
