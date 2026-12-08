
# TechStore AI Customer Support Agent

An AI-powered customer support system built with Python, FastAPI, Google Gemini, SQLite, and HTML/CSS/JavaScript.

## Project Overview

TechStore AI Customer Support Agent helps customers get instant answers to common questions about deliveries, payments, returns, and business hours.

If the AI cannot find an answer in the company knowledge base, it directs the customer to human support.

## Features

- AI-powered customer support using Google Gemini
- Company FAQ knowledge base
- Automatic human-support escalation
- FastAPI REST API
- SQLite conversation database
- Customer chat interface
- Admin dashboard
- Conversation search and status filters
- Conversation statistics
- Export conversations to CSV
- Basic API rate limiting
- Prompt-level protection against instruction manipulation
## Application Screenshots

### Customer Chat Interface

![Customer Chat](screenshots/customer-chat.png)

### Admin Dashboard

![Admin Dashboard](screenshots/admin-dashboard.png)

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- SQLite
- HTML
- CSS
- JavaScript
- SlowAPI

## Project Structure

```text
AI-Automation/
├── frontend/
│   ├── index.html
│   └── chat.html
├── knowledge_base/
│   └── faq.txt
├── python/
│   ├── api.py
│   ├── ai_engine.py
│   ├── chatbot.py
│   ├── config.py
│   ├── database.py
│   └── knowledge_base.py
├── screenshots/
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/waqas-aiautomation/techstore-ai-customer-support.git
```

### 2. Open the project folder

```bash
cd AI-Automation
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never share your actual API key publicly.

### 5. Start the API server

Run this command from the project root:

```bash
python -m uvicorn api:app --app-dir python --reload
```

### 6. Open the application

API documentation:

http://127.0.0.1:8000/docs

Customer chat:

Open `frontend/chat.html` in your browser.

Admin dashboard:

Open `frontend/index.html` in your browser.

## Future Improvements

- Admin authentication
- Improved API security
- WhatsApp integration
- More advanced conversation analytics
- Cloud deployment

## Developer

Built as a practical AI automation portfolio project.
