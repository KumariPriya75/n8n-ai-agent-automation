# 🤖 AI-Powered LinkedIn Post Automation

An automated content pipeline that generates and publishes LinkedIn posts using the **Google Gemini API**, built as part of a hands-on course on agentic AI and workflow automation.

## ✨ What it does

Instead of manually writing and posting LinkedIn content, this script:

1. **Generates** a fresh, trend-relevant post (tech, AI, or career growth topics) using the Gemini API
2. **Formats** the response into structured, ready-to-publish content
3. **Publishes** it directly to LinkedIn via the LinkedIn REST API
4. **Logs** every post — topic, status, and content — to `post_log.txt` for tracking

All without manual copy-pasting or switching between apps.

## 🧠 How it works

- `automation.py` — core pipeline: fetches AI-generated content, optionally attaches a banner image, and publishes to LinkedIn
- `fetch_id.py` — retrieves the authenticated LinkedIn user's profile ID (required for posting)

## 🛠️ Tech Stack

| Layer | Tool |
|---|---|
| Content generation | Google Gemini API (gemini-2.5-flash) |
| Publishing | LinkedIn REST API |
| Language | Python |
| Secrets management | python-dotenv |

## ⚙️ Setup

    git clone https://github.com/KumariPriya75/n8n-ai-agent-automation.git
    cd n8n-ai-agent-automation
    pip install -r requirements.txt

Create a `.env` file in the project root:

    LINKEDIN_TOKEN=your_linkedin_access_token
    GEMINI_KEY=your_gemini_api_key
    PERSON_ID=your_linkedin_person_id

Run it:

    python automation.py

## 📌 Note

This repo covers the **LinkedIn content-generation and publishing script**. It was built alongside broader n8n workflow experiments (Telegram bot integration, WhatsApp automation) developed during the same course — those run as visual workflows inside n8n rather than as standalone scripts.

## 🔒 Security

API keys are loaded from a `.env` file (excluded via `.gitignore`) — never hardcoded.

---

Built while learning agentic AI concepts: LLM APIs, prompt design, and workflow automation.
