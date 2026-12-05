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
                Hi, my name's Tuan, aka Meotism. I'm a Software Engineer focused on building scalable and reliable backend systems across Healthcare, Payment, CRM, and Generative AI.\
                    I have been consistently evaluated by those around me as a responsible person who is always committed to self-improvement. \
                      My interests include reading news, IT blogs, and listening to podcasts to stay updated on the latest technologies\
                        and trends happening worldwide, which allows me to quickly adapt to new advancements. \
                          Additionally, I have written blogs at [Dev Community](https://dev.to/meotism)
              """,
        "title":"Software Developer",
        'fullname':'Tran Ngoc Tuan', 
        'study':'Ho Chi Minh City University of Science',
        'location':'HCMC, VietNam',
        'interest':'Reading news, books, and IT blogs along with cooking and playing sports such as badminton, football, ping pong, etc',
        'skills':['Python','Go','C#','Docker','bash','Echo', 'Django',
                  'Microservices','Monolithic','Console','WSGI','nginx','MongoDB',
                  'PostgreSQL','MySQL','mqtt','Crontab','Git','SSO','flask',
                  'Webhook', 'Sentry','Redis','Swagger','REST APIs',
                  'EC2', 'S3', 'Smtp', 'Firebase', 'Celery',
                  'GCP', 'Cloud Run', 'Argo-CD', 'NestJS', 'Firestore',
                  'BigQuery', 'Supabase', 'RevenueCat', 'WebSocket', 'WebRTC',
                  'TypeScript', 'Next.js', 'Kubernetes', 'GitLab CI', 'Cloud Functions',
                  'fal.ai', 'Gemini', 'OpenAI API', 'MCP', 'Playwright']
        }
# Experience --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#[[header, subheader, date, location, content, link, link_url], [...], etc.]

Experience = [[":violet[Skylink Group] | MagicSwap AI", "Software Engineer",  "Skylink Group",
              "Dec 2025 – Now", "HCMC, VN",
              """
              - :grey[**Description:**] MagicSwap is an AI photo and video editor on iOS, Android and web, built by Skylink Group
              - :grey[**Responsibilities:**] I am responsible for the AI generation backend, billing integrations, BI tooling and DevOps

                - Architected and deployed cloud-native services on GCP (Cloud Run, Firebase Cloud Functions) and Kubernetes (on-premise, AWS EKS) with Argo-CD GitOps and GitLab CI; built backend services in Python, TypeScript and NestJS on PostgreSQL, Redis, Firestore and BigQuery, with gRPC-based inter-service communication
                - Built the multi-provider AI generation pipeline behind the MagicSwap mobile and web apps: multi-step image/video templates across fal.ai, Gemini, OpenAI Images, Kling, Seedance and Higgsfield, governed by a versioned model-catalog contract shared by Cloud Functions, the CMS and an internal Media Tools studio; onboarded 40+ models
                - Led model migrations ahead of provider shutdowns (Gemini 2.5 Flash Image to 3.1 / 3.1 Lite, gpt-image-1 to GPT Image 2) and compared candidates on cost, runtime, safety-filter fail rate and aspect-ratio support for content-team review
                - Hardened pipeline reliability and spend: idempotent provider submits to prevent double charging, no-retry rules for invalid-input errors, request tracing, emulator-based CI tests, a multi-provider AI cost ledger and per-user AI quota enforcement
                - Integrated RevenueCat for mobile and web billing (one webhook per environment, product sync, anonymous-to-registered user merge via Cloud Tasks, trial and credit rules), Adjust attribution events and transactional email on AWS SES; built a market-based Home recommendation service on BigQuery and GA4 data
                - Developed MagicSwap Hub, an internal BI portal (Next.js, Flask, BigQuery) covering user acquisition, funnel, cohort retention, monetization, ASO and AI cost, with a natural-language "Ask" assistant and an MCP server exposing governed metrics to AI agents
                - Owned billing and DevOps operations: detected through billing alerts that an SDK credential was exposed via the app, rotated provider keys, rolled out Firebase App Check, renewed certificates, and reduced object storage and CDN cost with dedicated buckets
                - Self-hosted Wan 2.2 Animate on an on-premise RTX 4090 Kubernetes cluster; presented internal AI tooling to creative and content teams and supported web and mobile teams on sync/async generation flows
              - :grey[**Tech stack:**] TypeScript, Python, Firebase Cloud Functions, Firestore, BigQuery, Next.js, NestJS, Flask, Django, PostgreSQL, Redis, gRPC, fal.ai, Gemini (Vertex AI), OpenAI Images, RevenueCat, Adjust, GCP, Cloud Run, Cloud Tasks, AWS (EKS, SES), Kubernetes, Argo-CD, GitLab CI, Docker, MCP, Playwright
              """,
            "https://skylink.vn/",
            "https://apps.apple.com/vn/app/magicswap-photo-editor-ai/id6504757719",
            "https://play.google.com/store/apps/details?id=com.skylinklabs.magicswap"],
            [":red[BaseBS] | CRM Platform", "Software Engineer",  "Base Business Solution",
              "Mar 2025 – Dec 2025", "HCMC, VN",
              """
              - :grey[**Description:**] The product has some feature: Call center, Knownledge base, Report, Loyalty, etc to support customers in optimizing management processes and developing features and features for customer care services
              - :grey[**Responsibilities:**] I was responsible for handle Migrated three billion records purchase order and bill data, implement Loyalty service

                - Wrote tools troubleshooting MongoDB systems to support add/remove various types of indexes, monitor slow query and config setting tools
                - Implement and maintain features: call-center to catch missed call interaction and create tasks for agency, action log, daily user activities, workflow,,...
                - Maintain and optimize the pipeline mongodb and API reports help reduce running time by 30%, tracking user activities in Report service, enhance supports generating time series reports
                - Integration feature history update article KnowledgeBase
              - :grey[**Tech stack:**] Django, Celery, Docker, daphne, MongoDB, pandas, marshmallow, threading, podman, Redis, Postman, Gitlab, SMTP, MSSQL, Monstache, Elasticsearch
              """,
            "https://www.basebs.com/", "", ""],
            [":green[Metadoc] | Healthcare Platform", "Software Engineer",  "FPT Corporation",
              "Mar 2023 – Feb 2025", "HCMC, VN",  
              """  
              - :grey[**Description:**] The application has a duty to bring healthcare to every home including urban and remote areas and that is a Family Doctor Program
              - :grey[**Responsibilities:**] I was responsible for handling some services such as: live chat service, telehealth service, third-party service, chatbot service, newsfeed service, notification service, internal request service,...Moreover, I used JavaScript to support Frontend configuration and run push notification, process the task of recording the appointment. Specifically, I mention technical tasks, such as coding, debugging, designing architecture, optimizing performance, writing technical documents, researching new technology, etc
              - :grey[**Tech stack:**] Python, Flask, mqtt, Redis, nginx, consult, uWSGI, NodeJS, MongoDB, Webhook, SSO, PostgreSQL, Gitlab, Firebase, Docker, Docker Compose, S3, Crontab
              """,  
            "https://metadoc.vn/",
            "https://apps.apple.com/vn/app/metadoc/id6446609399",
            "https://play.google.com/store/apps/details?id=com.fpt.metadoc"],
            [":orange[Medipathy] | Healthcare Management", "Backend Developer", "Executionlab.asia",
              "Jun 2022 – Mar 2023", "HCMC, VN", 
              """
              - :grey[**Description:**] The service assistance in assignment tasks management and employee work, widely notified and easy communication, optimize the management process of clinics and hospitals more effectively
              - :grey[**Responsibilities:**] Collaborate with teammates and communicate with clients to clarify business use case, develop the frameworks and modules of the system. Prepare documents and technical guide for new developers joining the team
              - :grey[**Tech stack:**] Go, Echo, Sentry, Firebase, Redis, SMTP, Swagger, MySQL, Github, Docker, Docker Compose, bash, S3, Crontab
              """,
             "https://medipathy.doctorsfile.jp/",
            "https://apps.apple.com/jp/app/%E3%83%89%E3%82%AF%E3%82%BF%E3%83%BC%E3%82%BA-%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB-%E3%83%A1%E3%83%87%E3%82%A3%E3%83%91%E3%82%B7%E3%83%BC-medipathy/id1668323663",
            "https://play.google.com/store/apps/details?id=jp.doctorsfile.medipathy"],
              [":blue[Paynetvn] | E-wallet Startup", "Database Administrator Intern", "Paynetvn",
              "Oct 2021 – Jan 2022", "HCMC, VN", 
              """
              - :grey[**Description:**] The pay-wallet is a startup that provides a secure and convenient way to pay for goods and services online
              - :grey[**Responsibilities:**] Migrated data application from MSSQL to Oracle database and wrote procedures and triggers following requirements workflow. Wrote scripts and generated test data using Mockaroo. Beside do task manual test and stress test by Postman
              - :grey[**Tech stack:**] Oracle, Mockaroo, Postman, MSSQL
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
              3: [":red[Quan Ly Chi Tieu] | Smart Group Expense Management Web App",
                  """
             :grey[**Tech stack:**] Next.js, React, TypeScript, Tailwind CSS, Supabase, Upstash Redis, Recharts, Zod, Nodemailer, Playwright, Zalo Bot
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
            """]
            }
              
# Certifications --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# [[name, issuer, date, verify_link, extra], ...]  -- extra is optional detail line, "" if none
Certifications = [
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

