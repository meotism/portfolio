      Tran Ngoc Tuan | **Software Engineer**  
Ho Chi Minh city, Viet Nam • [tranngoctuan391@gmail.com](mailto:tranngoctuan391@gmail.com) • [LinkedIn](https://www.linkedin.com/in/meotism/) • [GitHub](https://github.com/meotism) • [Blogs](https://dev.to/meotism) • [Portfolio](https://meotism.streamlit.app/)  
**SUMMARY**  
Software Engineer with 5+ years of experience building scalable backend systems across Generative AI, Healthcare, CRM, and Payment domains. Currently at Skylink Group, building the backend for MagicSwap, an AI photo and video editing app: multi-provider image and video generation pipelines (fal.ai, Google Gemini, OpenAI), subscription billing with RevenueCat, BigQuery analytics, and CI/CD on Kubernetes and Google Cloud Platform (GCP). Proficient in Python, TypeScript, Go, and SQL/NoSQL databases (PostgreSQL, MongoDB, Firestore), with a track record of migrating 3 billion records, reducing report run time by 30%, and integrating 10+ third-party services. Experienced in microservices design, REST APIs, code review, and technical documentation.

**SKILLS**	  
Programming Languages: Python, Go, C\#, TypeScript	Industries: Healthcare, Payment, CRM, Games, Generative AI, Technology Solutions  
Frameworks & Libraries: Flask, Django, NestJS, Next.js, React, Pandas, Scikit-learn, NumPy, SQLAlchemy, Requests, Streamlit, Echo, Middleware, Gorm, Goose, Lint, GoValidator, Sentry, Console, Winform, TensorFlow, PyTorch, Polar  
Database Management Systems: MongoDB, PostgreSQL, MySQL, Oracle, Supabase, Firestore, BigQuery  
Source control: Git, GitHub, GitLab, GitCLI  
Code structure & architecture: Clean architecture, Monolithic, Microservices  
Additional Skills: GCP, Cloud Run, Cloud Functions, Cloud Tasks, Kubernetes, Argo-CD, GitLab CI, gRPC, SMTP, Firebase, App Check, Redis, Crontab, Docker, EC2, EKS, S3, SES, REST APIs, bash, Swagger, Unix, SSO, Webhook, Sentry, ORM, MQTT, WSGI, nginx, Consul, Figma, WordPress, Celery, Monstache, Elasticsearch, Telemetry, fal.ai, Vertex AI (Gemini), OpenAI API, RevenueCat, Adjust, MCP, Playwright  
Soft Skills: Time management, teamwork, business communication, technical documentation

**PROFESSIONAL EXPERIENCE**  
**Skylink Group / Software Engineer	[MagicSwap AI](https://magicswapai.com/) / Dec 2025 \- Now**

* Architected and deployed cloud-native services on GCP (Cloud Run, Firebase Cloud Functions) and Kubernetes (on-premise, AWS EKS) with Argo-CD GitOps and GitLab CI; built backend services in Python, TypeScript and NestJS on PostgreSQL, Redis, Firestore and BigQuery, with gRPC-based inter-service communication  
* Built the multi-provider AI generation pipeline behind the MagicSwap mobile and web apps: multi-step image/video templates across fal.ai, Gemini, OpenAI Images, Kling, Seedance and Higgsfield, governed by a versioned model-catalog contract shared by Cloud Functions, the CMS and an internal Media Tools studio; onboarded 40+ models  
* Led model migrations ahead of provider shutdowns (Gemini 2.5 Flash Image to 3.1 / 3.1 Lite, gpt-image-1 to GPT Image 2) and compared candidates on cost, runtime, safety-filter fail rate and aspect-ratio support for content-team review  
* Hardened pipeline reliability and spend: idempotent provider submits to prevent double charging, no-retry rules for invalid-input errors, request tracing, emulator-based CI tests, a multi-provider AI cost ledger and per-user AI quota enforcement  
* Integrated RevenueCat for mobile and web billing (one webhook per environment, product sync, anonymous-to-registered user merge via Cloud Tasks, trial and credit rules), Adjust attribution events and transactional email on AWS SES; built a market-based Home recommendation service on BigQuery and GA4 data  
* Developed MagicSwap Hub, an internal BI portal (Next.js, Flask, BigQuery) covering user acquisition, funnel, cohort retention, monetization, ASO and AI cost, with a natural-language "Ask" assistant and an MCP server exposing governed metrics to AI agents  
* Owned billing and DevOps operations: detected through billing alerts that an SDK credential was exposed via the app, rotated provider keys, rolled out Firebase App Check, renewed certificates, and reduced object storage and CDN cost with dedicated buckets  
* Self-hosted Wan 2.2 Animate on an on-premise RTX 4090 Kubernetes cluster; presented internal AI tooling to creative and content teams and supported web and mobile teams on sync/async generation flows  
* Stack: TypeScript, Python, Firebase Cloud Functions, Firestore, BigQuery, Next.js, NestJS, Flask, Django, PostgreSQL, Redis, gRPC, fal.ai, Gemini (Vertex AI), OpenAI Images, RevenueCat, Adjust, GCP, Cloud Run, Cloud Tasks, AWS (EKS, SES), Kubernetes, Argo-CD, GitLab CI, Docker, MCP, Playwright

**Base Business Solutions / Software Engineer	CRM / Mar 2025 \- Dec 2025**

* Migrated three billion records purchase order and bill data, implement Loyalty service  
* Wrote tools troubleshooting MongoDB systems to support add/remove various types of indexes, monitor slow query and config setting tools  
* Implement and maintain features: call-center to catch missed call interaction and create tasks for agency, action log, daily user activities, workflow, etc  
* Maintain and optimize the pipeline mongodb and API reports help reduce running time by 30%, tracking user activities in Report service, enhance support generating time series reports  
* Integration feature history update article KnowledgeBase  
* Stack: Django, Celery, Docker, daphne, MongoDB, pandas, marshmallow, threading, podman, Redis, Postman, GitLab, SMTP, MSSQL, Monstache, Elasticsearch

**FPT Corporation / Software Engineer	[Metadoc](http://METADOC.VN) / Mar 2023 \- Feb 2025**

* Developed a workflow system for patient booking treatment, health profile management health data and activity data and visualize supports doctors to make appropriate diagnosis, reduce the duration of the medical examination process by 30% and enhance the number of participants by 1.2 times  
* Designed and implemented database schema, back-end services, API features, and testing to ensure system reliability, supporting approximately 2000 requests daily access  
* Integrated third-party services (Garmin, Zalo, Facebook, Agora, Foxpay) and optimized workflows to reduce bugs and improve efficiency by 20%  
* Stack: Python, Flask, MQTT, Redis, nginx, Consul, uWSGI, NodeJS, MongoDB, Webhook, SSO, PostgreSQL, GitLab, Firebase, Docker, Docker Compose, Crontab, Postman, SMTP, minIO

**Executionlab.asia / Backend Developer	[Medipathy](https://medipathy.doctorsfile.jp/) / Jun 2022 \- Mar 2023**

* Integrated service and feature send message in app, mail, notification making medical operations more efficient to easily communicate, large-area announcement, time-saving assignment tasks  and increase performance by 25%  
* Provide support and mentorship to new team members, conduct code reviews for peers, and refactor existing code to improve clarity, reduce complexity, and achieve a 10% reduction in code lines and file storage  
* Collaborate with teammates and communicate with clients to clarify business use case, and suggest services that provide the most cost-effective solutions to meet their needs  
* Stack: Go, Echo, Sentry, Firebase, Redis, AWS SES, Swagger, MySQL, GitHub, Docker, Docker Compose, bash, S3, Crontab

**Paynetvn / Database Administrator Intern	[Paynetvn](https://business.paynetvn.com/) / Oct 2021 \- Jan 2022**

* Migrated data application from MSSQL to Oracle database and wrote procedures and triggers following requirements workflow  
* Wrote scripts and generated test data using Mockaroo, identifying that 24% of the bugs in the service were discovered through testing by Postman  
* Stack: Mockaroo, Postman, C\#, Winform, MSSQL, Oracle

**EDUCATION**

[**University of Science**](https://en.hcmus.edu.vn/) **/ Bachelor of Engineering, Major in Information System**	2018 \- 2022

**CERTIFICATIONS & AWARDS**  
[Introduction to CIP](https://learn.opswatacademy.com/certificate/PmQotNbt5w)	OPSWAT Academy | May 2026  
[MongoDB Schema Design Optimization Skill Badge](https://www.credly.com/badges/e0d5028c-052f-4233-a8f1-f07c75f2c4dd)	MongoDB | Apr 2025  
[From Relational Model (SQL) to MongoDB's Document Model](https://www.credly.com/badges/d74de94a-1159-4fa0-ba3c-2f16f3760626)	MongoDB | Apr 2025  
[Python Mega Course: Learn Python in 60 Days, Build 20 Apps](https://www.udemy.com/certificate/UC-a6ebd616-77d3-4f7e-8235-92a8583ada31/)	Udemy | Aug 2024  
[SQL (Intermediate) Certificate](https://www.hackerrank.com/certificates/65fd556eb895)	HackerRank | Mar 2023  
[VNU-EPT](https://www.etcvnu.edu.vn/en): B1.2	VietNam National University | May 2022  
**PROJECT**

Quan Ly Chi Tieu | Smart Group Expense Management (Next.js, React, TypeScript, Tailwind CSS, Supabase, Upstash Redis, Recharts, Zod, Nodemailer, Playwright, Zalo Bot)	[Website](https://quan-ly-chi-tieu-xi.vercel.app/)  
F&B Multi-channel | Multi-channel Food & Beverage Order Management (JavaScript, TypeScript, PLpgSQL, Supabase, Vercel Cron, Playwright, Service Workers)	[Website](https://meotism.github.io/F-B-multi-channel/) | [GitHub](https://github.com/meotism/F-B-multi-channel)  
Thư Viện Môi Trường | Environmental Information Portal (WordPress, PHP, DNS, cPanel)	[Website](https://thuvienmoitruong.vn/)  
Bomb IT 3D | Interactive 3D Game Demo (JavaScript, Three.js, WebGL)	[Website](https://meotism.github.io/Three.js/) | [GitHub](https://github.com/meotism/Three.js)  
Cap cuu cuu ho | Simulation SOS Emergency Vietnam map system (Python, Flask, OSM, Google S2) 	[Website](https://meotism.github.io/Cap-cuu-cuu-ho/) | [GitHub](https://github.com/meotism/Cap-cuu-cuu-ho)  
English Flashcard | Application learn vocabulary English (Python, Flask, HTML, CSS, JavaScript, Bash)	[Website](https://flashcard.pythonanywhere.com/) | [GitHub](https://github.com/meotism/flashcard)  
Chatbot’s Phi | Chatbot assistant website (Python, Streamlit, Hugging Face, SpeechRecognition)	[Website](https://phi-chatbot.streamlit.app/) | [GitHub](https://github.com/meotism/chatbot/blob/main/streamlit_app.py)  
Review University (Python, Flask, Machine Learning, Beautiful Soup, Jupyter Notebook)	[GitHub](https://github.com/meotism/Quality_Assessment_Review/tree/master)  
Swiftlet’s Nest Anh Xuan | Advertising website (WordPress, cPanel, DNS, LAMP server)	[Website](http://nhayenanhxuan.com) | [Demo](https://www.youtube.com/watch?v=UMMOqetDDLg)  
Video Conference meeting ([Jitsi](https://jitsi.org/), EC2, certbot, crontab, bash, [duckdns](https://www.duckdns.org/), https)	[Website](http://videocall.duckdns.org/) | [GitHub](https://github.com/meotism/jitsi-meet)  
My portfolio	(Python, Streamlit, html, css)	[Website](https://meotism.streamlit.app/) | [GitHub](https://github.com/meotism/portfolio/tree/main)  
**PASTIMES AND ACTIVITIES**  
In my free time, I keep myself busy with a variety of activities. I enjoy reading news, books, and IT blogs to stay updated on current trends. Additionally, I write [blogs](https://dev.to/meotism) on dev communities, sharing my knowledge and experiences. I am interested in cooking and also participate in team sports like badminton, soccer and ping pong, which helps me stay active and connected with others. These activities provide a perfect balance of learning, creativity, and physical exercise in my routine.  
