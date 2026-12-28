import streamlit as st  

skill_col_size = 5

def menu():
    bar0, bar1, bar2, bar3, bar4, bar5 = st.columns([0.1,1,1,1,1,1])
    bar1.page_link("mainpage.py", label="Introduction", icon="🏠")
    bar2.page_link("pages/experience.py", label= "Experience", icon="📚")
    bar3.page_link("pages/projects.py", label="Projects", icon="💻")
    bar4.page_link("pages/certifications.py", label="Certifications", icon="🏆")
    bar5.page_link("pages/contacts.py", label="Contacts", icon="🌏")
    st.write("")

def footer():
    st.markdown("""
    <style>
        .footer {
            position: relative;
            bottom: 0;
            left: 0;
            width: 100%;
            text-align: center;
            padding: 10px;
            font-size: 12px;
        }
    </style>
    <div class="footer">
       Designed & inspired by <a href="https://github.com/Rsirp0c/portfolio" target="_blank">Haoran Cheng</a>. <br>
        Customized & rebuilt by me.
    </div>
""", unsafe_allow_html=True)


#publication_url --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
linkedin_logo = '''                                                                                                                                          
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
  <i class="fa-brands fa-linkedin" style="font-size: 28px;"></i>                                                                           
'''

github_logo = '''
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
  <i class="fa-brands fa-github" style="font-size: 28px;"></i>                                                                           
'''

# personal info (for main page) --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
info = {'brief':
              """    
                I'm Tuan (Brian Tran), a Software Engineer with 5+ years of experience designing and running backend systems \
                    in Generative AI, Healthcare, CRM, and Payments. At Skylink Group I build the backend for MagicSwap, an AI photo \
                      and video editing app, covering multi-provider generation pipelines, subscription billing, analytics, and CI/CD on GCP and Kubernetes. \
                        I care about systems that are reliable in production, code that teammates can maintain, and results that can be measured. \
                          I keep up with the field through engineering blogs and podcasts, and I share what I learn on [Dev Community](https://dev.to/meotism).
              """,
        "title":"Software Developer",
        'fullname':'Tran Ngoc Tuan', 
        'study':'Ho Chi Minh City University of Science',
        'location':'HCMC, VietNam',
        'interest':'Creating videos for my channel, Meotism Studio {channels}; reading tech blogs and books; cooking; and playing badminton, football, and ping pong',
        'channels':[('TikTok', 'fa-brands fa-tiktok', 'inherit', 'https://www.tiktok.com/@meotism'),
                    ('Instagram', 'fa-brands fa-instagram', '#E1306C', 'https://www.instagram.com/meotism/'),
                    ('YouTube', 'fa-brands fa-youtube', '#FF0000', 'https://www.youtube.com/channel/UCVw6he7h2-Nm__3lTPPouUQ')],
        'skills':['Python', 'Go', 'C#', 'TypeScript', 'Flask', 'Django', 'NestJS', 'Next.js', 'React', 'Echo',
                   'SQLAlchemy', 'Celery', 'Pandas', 'Streamlit', 'MongoDB', 'PostgreSQL', 'MySQL', 'Oracle',
                   'Supabase', 'Firestore', 'BigQuery', 'Redis', 'Elasticsearch', 'GCP', 'Cloud Run',
                   'Cloud Functions', 'AWS', 'Firebase', 'Kubernetes', 'Docker', 'Argo-CD', 'GitLab CI', 'Nginx',
                   'gRPC', 'REST APIs', 'MQTT', 'SSO', 'Swagger', 'Sentry', 'Bash', 'Microservices', 'fal.ai',
                   'Gemini', 'OpenAI API', 'RevenueCat', 'MCP', 'Playwright', 'Git', 'CI/CD', 'Linux']
        }
# Experience --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#[[header, subheader, date, location, content, link, link_url], [...], etc.]

Experience = [[":violet[Skylink Group] | MagicSwap AI", "Software Engineer",  "Skylink Group",
              "Dec 2025 – Present", "HCMC, VN",
              """
              - :grey[**Description:**] MagicSwap is an AI photo and video editor on iOS, Android and web, built by Skylink Group
              - :grey[**Responsibilities:**] I am responsible for the AI generation backend, billing integrations, BI tooling and DevOps

                - Architected and deployed cloud-native backend services on GCP and Kubernetes with Argo-CD GitOps and GitLab CI, using Python, TypeScript, PostgreSQL, Redis, Firestore and BigQuery
                - Built a multi-provider generative AI pipeline for image and video features on mobile and web, with a versioned model catalog shared across backend, CMS and internal tools; onboarded 40+ models and led migrations ahead of provider deprecations
                - Improved pipeline reliability and cost control with idempotent submissions, error-aware retries, request tracing, an AI cost ledger and per-user quotas 
                - Integrated RevenueCat subscription billing for mobile and web, attribution events and transactional email; built a market-based recommendation service on BigQuery
                - Developed an internal BI portal (Next.js, Flask, BigQuery) for acquisition, retention, monetization and AI cost analytics, with a natural-language assistant and an MCP server for AI agents
                - Owned cloud billing and DevOps operations: detected an exposed SDK credential through billing alerts, rotated keys, enforced Firebase App Check and reduced storage and CDN costs
              - :grey[**Tech stack:**] Python, TypeScript, Firebase Cloud Functions, Firestore, BigQuery, PostgreSQL, Redis, Next.js, NestJS, Flask, gRPC, GCP, AWS, Kubernetes, Argo-CD, GitLab CI, Docker, RevenueCat, fal.ai, Gemini, OpenAI, MCP
              """,
            "https://skylink.vn/",
            "https://apps.apple.com/vn/app/magicswap-photo-editor-ai/id6504757719",
            "https://play.google.com/store/apps/details?id=com.skylinklabs.magicswap"],
            [":red[BaseBS] | CRM Platform", "Software Engineer",  "Base Business Solution",
              "Mar 2025 – Dec 2025", "HCMC, VN",
              """
              - :grey[**Description:**] The product has some feature: Call center, Knownledge base, Report, Loyalty, etc to support customers in optimizing management processes and developing features and features for customer care services
              - :grey[**Responsibilities:**]

                - Migrated 3 billion purchase-order and bill records and implemented the Loyalty service
                - Built MongoDB troubleshooting tools to add and remove indexes, monitor slow queries and manage configuration settings
                - Implemented and maintained call-center features that capture missed-call interactions and create agent tasks, plus action logs, daily user activity tracking and workflows
                - Optimized MongoDB aggregation pipelines and report APIs, reducing run time by 30%, and added user-activity tracking and time-series reports to the Report service
                - Added article update history to the Knowledge Base service
              - :grey[**Tech stack:**] Django, Celery, Docker, daphne, MongoDB, pandas, marshmallow, threading, podman, Redis, Postman, GitLab, SMTP, MSSQL, Monstache, Elasticsearch
              """,
            "https://www.basebs.com/", "", ""],
            [":green[Metadoc] | Healthcare Platform", "Software Engineer",  "FPT Corporation",
              "Mar 2023 – Feb 2025", "HCMC, VN",  
              """  
              - :grey[**Description:**] The application has a duty to bring healthcare to every home including urban and remote areas and that is a Family Doctor Program
              - :grey[**Responsibilities:**]

                - Developed a workflow system for patient treatment booking, health profile management and visualization of health and activity data to support diagnosis, reducing medical examination time by 30% and increasing participants by 1.2 times
                - Designed and implemented database schemas, backend services and APIs with tests, serving about 2,000 requests per day
                - Integrated third-party services (Garmin, Zalo, Facebook, Agora, Foxpay) and optimized workflows, reducing bugs and improving efficiency by 20%
              - :grey[**Tech stack:**] Python, Flask, MQTT, Redis, nginx, Consul, uWSGI, NodeJS, MongoDB, Webhook, SSO, PostgreSQL, GitLab, Firebase, Docker, Docker Compose, Crontab, Postman, SMTP, minIO
              """,  
            "https://metadoc.vn/",
            "https://apps.apple.com/vn/app/metadoc/id6446609399",
            "https://play.google.com/store/apps/details?id=com.fpt.metadoc"],
            [":orange[Medipathy] | Healthcare Management", "Backend Developer", "Executionlab.asia",
              "Jun 2022 – Mar 2023", "HCMC, VN", 
              """
              - :grey[**Description:**] The service assistance in assignment tasks management and employee work, widely notified and easy communication, optimize the management process of clinics and hospitals more effectively
              - :grey[**Responsibilities:**]

                - Integrated in-app messaging, email and push notification services for clinic operations, enabling broadcast announcements and faster task assignment and improving performance by 25%
                - Mentored new team members, conducted code reviews and refactored code, cutting code lines and file storage by 10%
                - Collaborated with teammates and clients to clarify business use cases and recommended cost-effective solutions
              - :grey[**Tech stack:**] Go, Echo, Sentry, Firebase, Redis, AWS SES, Swagger, MySQL, GitHub, Docker, Docker Compose, bash, S3, Crontab
              """,
             "https://medipathy.doctorsfile.jp/",
            "https://apps.apple.com/jp/app/%E3%83%89%E3%82%AF%E3%82%BF%E3%83%BC%E3%82%BA-%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB-%E3%83%A1%E3%83%87%E3%82%A3%E3%83%91%E3%82%B7%E3%83%BC-medipathy/id1668323663",
            "https://play.google.com/store/apps/details?id=jp.doctorsfile.medipathy"],
              [":blue[Paynetvn] | E-wallet Startup", "Database Administrator Intern", "Paynetvn",
              "Oct 2021 – Jan 2022", "HCMC, VN", 
              """
              - :grey[**Description:**] The pay-wallet is a startup that provides a secure and convenient way to pay for goods and services online
              - :grey[**Responsibilities:**]

                - Migrated application data from MSSQL to Oracle and wrote stored procedures and triggers to match workflow requirements
                - Wrote scripts and generated test data with Mockaroo; Postman testing uncovered 24% of the service's bugs
              - :grey[**Tech stack:**] Mockaroo, Postman, C#, Winform, MSSQL, Oracle
              """,
             "https://business.paynetvn.com/",
            "http://paynetvn.com/",
            "http://paynetvn.com/"]
              ]      

# Projects --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#     {'project1':[HEADER, CONTENT]
#      'project2':[HEADER, CONTENT]
#      ...}

Projects = {  1: [":orange[Tam Phong] | Industrial Piping Corporate Website",
                  """
             :grey[**Tech stack:**] HTML5, CSS3, Vanilla JavaScript, Leaflet, OpenStreetMap, Web3Forms, hCaptcha, JSON-LD, PWA, SEO, Python, Pillow, Vercel
              """],
              2: [":violet[Thư Viện Môi Trường] | Environmental Information Portal",
                  """
             :grey[**Tech stack:**] WordPress, PHP, DNS, cpanel, design UI/content
              """],
              3: [":red[Quan Ly Chi Tieu] | Group Expense App with AI Receipt Scanning",
                  """
             Turns receipt photos into structured data and flags doubtful values for user review; evaluated on 40 receipt photos

             :grey[**Tech stack:**] Next.js, React, TypeScript, Tailwind CSS, Supabase, Upstash Redis, Gemini, Recharts, Zod, Nodemailer, Playwright, Zalo Bot
              """],
              4: [":green[F&B Multi-channel] | Multi-channel Food & Beverage Order Management",
                  """
             :grey[**Tech stack:**] JavaScript, HTML, CSS, TypeScript, PLpgSQL, Supabase, Vercel Cron, Playwright, Service Workers
              """],
              5: [":blue[Bomb IT 3D] | Interactive 3D Game Demo with Three.js",
                  """
             :grey[**Tech stack:**] JavaScript, CSS, HTML, Three.js, WebGL
              """],
              6: [":red[Cap cuu cuu ho] | Simulation SOS Emergency Vietnam map system",
                  """
             :grey[**Tech stack:**] Python, Flask, OSM, Google S2, HTML, Shell, batchfile
              """],
              7: [':green[English Flashcard] | Application learn vocabulary English',
            """
            :grey[**Tech stack:**] Python, Flask, HTML, css, javascript, batchfile
            """],
              8:[":blue[Phi's] | Chatbot Assistant Website",
              """
             :grey[**Tech stack:**] Python, Streamlit, Hugging Face, SpeechRecognition, TOML
              """],
              9:[":orange[Review University] | Website rating of universities in Vietnam",
                """
                :grey[**Tech stack:**] Python, flask, Machine Learning, beautiful soup, Jupyter Notebook
                """],
              10:[":green[Swiftlet's Nest Anh Xuan] | Advertising website",
            """
            :grey[**Tech stack:**] wordpress, cpanel, DNS, LAMP server, design UI/content
            """],
              11:[":red[Jitsi's] | Video Conference meeting",
            """
            :grey[**Tech stack:**] Jitsi open source, EC2, certbot, crontab, bash, duckdns, https
            """],
              12:[':blue[Meotism] | My portfolio',
            """
            :grey[**Tech stack:**] Python, Streamlit, html, css
            """],
              13:[":violet[Meotism Studio] | AI Short-Video Production Pipeline",
            """
             Scripting, clip checks, rendering, scheduling and reporting across 4 platforms. 100+ videos published; top reel 144K views

             :grey[**Tech stack:**] Python, Playwright, FFmpeg
            """]
            }
              
# Certifications --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# [[name, issuer, date, verify_link, extra], ...]  -- extra is optional detail line, "" if none
Certifications = [
    ["IBM Artificial Intelligence Fundamentals", "IBM SkillsBuild", "Dec 2026",
     "https://www.credly.com/badges/3eb302a6-0853-4426-a9e7-aeeea4fb25ae", ""],
    ["AI Foundations", "OpenAI Academy", "Dec 2026",
     "https://oaiacademy.credential.net/6bb47ac3-e565-4df1-9356-382985603e74",
     ":grey[Skills: AI and LLM fundamentals · Prompt writing · Context setting · Output evaluation · Responsible AI use · Expires Jun 2027]"],
    ["Introduction to CIP", "OPSWAT Academy", "May 2026",
     "https://learn.opswatacademy.com/certificate/PmQotNbt5w",
     ":grey[Skills: Critical Infrastructure Protection · Credential ID PmQotNbt5w · Expires May 2027]"],
    ["MongoDB Schema Design Optimization Skill Badge", "MongoDB", "Apr 2025",
     "https://www.credly.com/badges/e0d5028c-052f-4233-a8f1-f07c75f2c4dd", ""],
    ["From Relational Model (SQL) to MongoDB's Document Model", "MongoDB", "Apr 2025",
     "https://www.credly.com/badges/d74de94a-1159-4fa0-ba3c-2f16f3760626", ""],
    ["Python Mega Course: Learn Python in 60 Days, Build 20 Apps", "Udemy", "Aug 2024",
     "https://www.udemy.com/certificate/UC-a6ebd616-77d3-4f7e-8235-92a8583ada31/", ""],
    ["SQL (Intermediate) Certificate", "HackerRank", "Mar 2023",
     "https://www.hackerrank.com/certificates/65fd556eb895", ""],
    ["VNU-EPT: B1.2", "VietNam National University", "May 2022",
     "https://www.etcvnu.edu.vn/en", ""],
]

# Contacts --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
phone = "935724391"
email = "tranngoctuan391@gmail.com"
linkedin_link = "www.linkedin.com/in/meotism"
github_link = "https://github.com/meotism"

