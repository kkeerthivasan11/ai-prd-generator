# 🚀 AI PRD Generator for PMs

[![Framework: Flask](https://img.shields.io/badge/Framework-Flask-black?style=flat-square&logo=flask)](https://flask.palletsprojects.com/)
[![AI: Gemini](https://img.shields.io/badge/AI-Gemini_1.5-blue?style=flat-square&logo=google-gemini)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)

**Transform messy stakeholder notes into professional, structured Product Requirements Documents (PRDs) in seconds.**

Designed for modern Product Managers, this tool uses Gemini AI to synthesize scattered ideas into production-ready specifications.

---

## ✨ Features

- **🧠 Intelligent Synthesis**: Converts bullet points, emails, or draft notes into 11 structured PRD sections.
- **💎 Premium UI**: Modern dark-mode dashboard with glassmorphism and smooth animations.
- **📄 PDF Export**: Download formatted PDFs for stakeholders and engineering teams.
- **📋 Copy-to-Clipboard**: Quickly move content into Jira, Notion, or Slack.
- **⚡ Fast & Responsive**: Built with Flask and Gemini 1.5 Flash for near-instant generation.

## 🛠️ Tech Stack

- **Backend**: Python / Flask
- **AI Engine**: Google Gemini API (models/gemini-3.1-flash-lite)
- **Frontend**: HTML5, CSS3 (Modern Glassmorphism Design), Vanilla JS
- **PDF Generation**: FPDF2

## 🚀 Quick Start

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Environment Setup
Create a `.env` file and add your Gemini API Key:
```env
GEMINI_API_KEY=your_key_here
FLASK_SECRET_KEY=your_secret_here
```

### 3. Run Locally
```bash
python app.py
```
Open `http://127.0.0.1:5000`

---

## 🏗️ Project Structure

```text
├── app.py              # Main Flask Application
├── utils/              
│   ├── gemini_client.py # AI Integration & Logic
│   └── pdf_generator.py # PDF Formatting Engine
├── templates/          # HTML Interface
├── static/             
│   ├── css/            # Glassmorphism Design System
│   └── js/             # Frontend Logic
└── exports/            # Generated PDF Storage
```

## ☁️ Deployment

This project is pre-configured for **Render.com**.
1. Push this repo to GitHub.
2. Connect to Render as a "Web Service".
3. Use Build Command: `pip install -r requirements.txt`.
4. Use Start Command: `gunicorn app:app`.
