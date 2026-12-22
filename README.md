# ♿ AccessAble – AI-Powered Website Accessibility Checker and Improvement System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Gemini-AI-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

> Good design is for everybody.

## 📌 Project Overview

AccessAble is an AI-powered website accessibility auditing and improvement system designed to help developers identify, understand and resolve accessibility barriers in websites.

The system combines automated accessibility scanning with Google Gemini AI to provide actionable recommendations, code corrections, visual analytics and downloadable audit reports.

## 🎯 Objectives

- Identify website accessibility violations.
- Improve digital accessibility and inclusivity.
- Provide AI-powered improvement recommendations.
- Help developers understand accessibility guidelines.
- Simplify accessibility auditing and reporting.

## ✨ Key Features

- Website URL-based accessibility scanning
- Automated accessibility issue detection
- Estimated accessibility score (0–100)
- Severity classification
  - Critical
  - Serious
  - Moderate
  - Minor
- Interactive dashboard and visual analytics
- Affected HTML elements identification
- Gemini AI-powered recommendations
- Before-and-after code corrections
- WCAG guideline recommendations
- Manual accessibility testing guidance
- CSV audit report download
- PDF audit report download
- Secure environment variable configuration

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive dashboard |
| Playwright | Browser automation |
| axe-core | Accessibility testing |
| Google Gemini AI | Intelligent recommendations |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| ReportLab | PDF report generation |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User enters website URL] --> B[Streamlit Dashboard]
    B --> C[Accessibility Scanner]
    C --> D[Playwright Browser]
    D --> E[axe-core Accessibility Engine]
    E --> F[Detected Accessibility Issues]
    F --> G[Score and Severity Analysis]
    F --> H[Gemini AI Assistant]
    H --> I[Recommendations and Code Corrections]
    G --> J[Audit Dashboard]
    I --> J
    J --> K[CSV Report]
    J --> L[PDF Report]
```

## 📂 Project Structure

```text
Accessable--AI/
│
├── app.py
├── ai_agent.py
├── scanner.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── .env (Local configuration - not uploaded)
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sagilivarshini7-2008/Accessable--AI.git
cd Accessable--AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Browser Setup

Ensure Microsoft Edge is installed if the scanner uses the Edge browser channel.

### 6. Configure Gemini API

Generate an API key from Google AI Studio:

https://aistudio.google.com/api-keys

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Never expose or upload your actual API key.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## 🔄 How It Works

1. The user enters a website URL.
2. The scanner loads the website using Playwright.
3. axe-core checks for accessibility violations.
4. Detected issues are classified by severity.
5. The dashboard calculates an estimated accessibility score.
6. Gemini AI analyses the detected issues.
7. AI provides explanations and suggested code corrections.
8. Users can download CSV and PDF audit reports.

## 📊 Accessibility Score

The application uses a custom severity-based scoring method.

| Severity | Score Deduction per Issue |
|---|---:|
| Critical | 15 |
| Serious | 10 |
| Moderate | 5 |
| Minor | 2 |

```text
Accessibility Score = max(0, 100 - Total Penalty)
```

This score is an estimated indicator based on automated findings and is not an official WCAG compliance score.

## 🤖 AI-Powered Improvement Example

### Detected Issue

Missing alternative text for an image.

### Before Correction

```html
<img src="logo.png">
```

### Suggested Correction

```html
<img src="logo.png" alt="Company logo">
```

### Benefits

Meaningful alternative text helps screen reader users understand the purpose of an image.

AI-generated corrections must be reviewed before implementation.

## 🧪 Testing

The project can be tested using the following scenarios:

- Valid website URL
- Invalid website URL
- Empty URL
- Websites containing accessibility violations
- AI recommendation generation
- Accessibility score calculation
- CSV and PDF report generation

Accessibility testing resource:

https://www.w3.org/WAI/demos/bad/before/home.html

## 🔐 Security

- API keys are managed using environment variables.
- Sensitive configuration files are excluded using `.gitignore`.
- Virtual environments and cache files are excluded.
- Suggested code corrections require developer review.

## ⚠️ Limitations

- Automated testing cannot detect every accessibility barrier.
- The accessibility score is a custom estimate.
- AI recommendations may require human verification.
- Internet access is required for website scanning and AI analysis.
- Manual accessibility testing remains necessary.

## 🚀 Future Enhancements

- Multi-page website accessibility auditing
- Scan history and comparison
- Accessibility improvement tracking
- Browser extension integration
- Multilingual AI recommendations
- Continuous accessibility monitoring

## 🌍 Social Impact

AccessAble promotes an inclusive digital environment by helping developers create websites that are more accessible to users with diverse abilities.

## 👥 Developed By

Team AccessAble

## 🔗 GitHub Repository

https://github.com/sagilivarshini7-2008/Accessable--AI

---

### Detect • Understand • Improve

**Building a more inclusive digital world, one website at a time.**