♿ AccessAble AI – Website Accessibility Checker and Improvement System

"Python" (https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
"Streamlit" (https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
"Gemini AI" (https://img.shields.io/badge/Gemini_AI-4285F4?style=for-the-badge&logo=google&logoColor=white)
"Version" (https://img.shields.io/badge/Version-3.0-blue?style=for-the-badge)
"Status" (https://img.shields.io/badge/Status-In_Development-orange?style=for-the-badge)

Building a web for everyone.

Detect • Understand • Improve • Verify

---

📌 Project Overview

AccessAble AI is an intelligent website accessibility auditing and improvement platform designed to help developers identify, understand and resolve digital accessibility barriers.

The platform combines automated browser-based accessibility testing with Google Gemini AI, interactive analytics, conversational assistance, code improvement recommendations and downloadable audit reports.

AccessAble aims to simplify accessibility testing while promoting inclusive digital experiences for users with diverse abilities.

---

🎯 Objectives

- Identify website accessibility violations.
- Promote digital accessibility and inclusivity.
- Provide intelligent AI-powered improvement recommendations.
- Enable interactive, website-specific AI conversations.
- Help developers understand WCAG guidelines.
- Compare accessibility results across website scans.
- Simplify accessibility auditing and reporting.
- Improve awareness of visual accessibility barriers.

---

✨ Key Features

1. Professional Dashboard

- Modern enterprise-style interface.
- Professional icon-based navigation sidebar.
- Interactive accessibility score gauge.
- Severity analytics and visual charts.
- Consistent branding and responsive styling.

2. Website Accessibility Audit

- URL-based website scanning.
- Automated accessibility violation detection.
- Estimated accessibility score from 0–100.
- Identification of affected HTML elements.
- WCAG-based accessibility checks.
- Detailed issue descriptions and reference links.

3. Interactive AI Assistant

Powered by Google Gemini AI.

- Website-specific accessibility conversations.
- Custom user questions.
- Suggested questions.
- Conversation history and follow-up questions.
- AI-generated HTML, CSS and JavaScript recommendations.
- Before-and-after code correction examples.
- Developer-friendly explanations.
- Clear conversation functionality.
- Conversation export.

4. Detected Issues Management

- Search accessibility issues.
- Filter issues by severity.
- View affected HTML elements.
- Understand the impact of detected barriers.

Severity levels:

- Critical
- Serious
- Moderate
- Minor
- Unknown

5. Before-and-After Scan Comparison

- Compare baseline and follow-up audit scores.
- Compare detected accessibility issues.
- Visualize changes using interactive charts.
- Track improvements after implementing corrections and rescanning.

6. Scan History

- Maintain previous website audit records during the current application session.
- Review accessibility scores and issue counts.
- Compare previous scan results.
- Export scan history.

7. Vision Accessibility Simulator — Under Development

An experimental feature designed to demonstrate approximate visual accessibility barriers using website screenshots.

Supported simulation modes in the simulator module:

- Normal Vision
- Protanopia
- Deuteranopia
- Tritanopia
- Achromatopsia
- Blurred Vision

The module is designed to provide side-by-side image comparisons, adjustable blur intensity and simulated image downloads.

Dashboard integration is currently being tested.

8. Professional Audit Reports

- CSV audit report generation.
- PDF audit report generation.
- Accessibility score summaries.
- Severity classifications.
- Detected issue descriptions.
- AI-powered recommendations.
- Manual testing guidance.

---

🖥️ Application Navigation

Section| Description
Dashboard| Accessibility overview and visual analytics
Website Audit| Automated website accessibility scanning
AI Assistant| Interactive Gemini-powered conversations
Detected Issues| Search, filter and investigate violations
Compare Scans| Baseline and follow-up audit comparison
Vision Simulator| Experimental visual accessibility simulations
Scan History| Previous session audit records
Reports| Download accessibility reports
About| Project overview, workflow and technology stack

---

🛠️ Technology Stack

Technology| Purpose
Python| Core application development
Streamlit| Interactive application dashboard
Streamlit Option Menu| Professional sidebar navigation
Playwright| Browser automation
axe-core| Automated accessibility testing
Google Gemini AI| AI analysis and conversational assistance
Pandas| Data processing and analysis
Plotly| Interactive charts and score gauges
ReportLab| PDF report generation
NumPy| Image transformation calculations
Pillow| Image processing and vision simulation
Python-dotenv| Environment variable management
Git and GitHub| Version control and collaboration

---

🏗️ System Architecture

flowchart TD
    A[User] --> B[Streamlit Dashboard]
    B --> C[Website URL Input]
    C --> D[Playwright Browser]
    D --> E[axe-core Accessibility Scanner]
    E --> F[Detected Accessibility Issues]
    F --> G[Severity Classification]
    G --> H[Accessibility Score]
    F --> I[Gemini AI Assistant]
    I --> J[Recommendations and Code Corrections]
    H --> K[Interactive Analytics]
    H --> L[Scan History]
    L --> M[Scan Comparison]
    K --> N[CSV and PDF Reports]
    J --> N
    B --> O[Vision Simulator - Experimental]
    O --> P[Image Processing]
    P --> Q[Visual Comparison]

---

📂 Project Structure

Accessable--AI/
│
├── app.py
├── ai_agent.py
├── scanner.py
├── vision_simulator.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── .env
    Local configuration - not uploaded

File| Description
app.py| Dashboard, navigation, analytics and reporting
scanner.py| Automated website accessibility scanning
ai_agent.py| Gemini AI integration
vision_simulator.py| Experimental vision simulation module
requirements.txt| Python dependencies
.gitignore| Excludes sensitive and unnecessary files
README.md| Project documentation
.env| Secure local API configuration

---

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/sagilivarshini7-2008/Accessable--AI.git
cd Accessable--AI

2. Create a Virtual Environment

python -m venv venv

3. Activate the Virtual Environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Linux or macOS:

source venv/bin/activate

4. Install Dependencies

pip install -r requirements.txt

Additional dependencies for the upgraded dashboard:

pip install streamlit-option-menu google-genai python-dotenv pillow numpy

5. Browser Setup

Ensure Microsoft Edge is installed if the scanner uses the Edge browser channel.

6. Configure Gemini API

Generate an API key from Google AI Studio:

https://aistudio.google.com/api-keys

Create a ".env" file in the project directory:

GEMINI_API_KEY=your_api_key_here

Never expose or upload your actual API key.

7. Run the Application

streamlit run app.py

Open the application in your browser:

http://localhost:8501

---

🔄 Application Workflow

1. The user enters a website URL.
2. Playwright loads the website.
3. axe-core performs automated accessibility checks.
4. Detected issues are classified by severity.
5. The system calculates an estimated accessibility score.
6. Interactive charts display audit results.
7. Gemini AI analyses the detected issues.
8. Users ask questions through the interactive AI Assistant.
9. AI provides explanations and suggested corrections.
10. Developers implement and manually verify suitable fixes.
11. The website is rescanned to compare results.
12. Users download CSV and PDF audit reports.

---

📊 Accessibility Scoring Method

AccessAble AI uses a custom weighted severity-based scoring mechanism.

Severity| Score Deduction per Issue
Critical| 15
Serious| 10
Moderate| 5
Minor| 2
Unknown| 5

Total Penalty = Sum of weighted issue counts

Accessibility Score = max(0, 100 - Total Penalty)

The accessibility score is an estimated indicator based on automated findings. It is not an official WCAG compliance score or certification.

---

🤖 Interactive AI Assistant

The AI Assistant enables developers to explore accessibility findings through natural-language conversations.

Example Questions

- How can I improve my accessibility score?
- What are the critical issues on my website?
- How do I fix missing alternative text?
- Generate accessible HTML and CSS code.
- Explain my WCAG violations.
- How can I improve keyboard accessibility?
- Which accessibility issues should I fix first?

AI-Powered Code Correction Example

Detected Issue: Missing alternative text for an image.

Before correction:

<img src="logo.png">

Suggested correction:

<img src="logo.png" alt="Company logo">

Benefit: Meaningful alternative text can help screen reader users understand the purpose of an image.

AI-generated corrections must be reviewed and tested before implementation.

---

👁️ Vision Accessibility Simulation

The experimental Vision Simulator uses image processing techniques to demonstrate approximate visual accessibility barriers.

Simulation| Purpose
Normal Vision| Original screenshot
Protanopia| Red colour vision deficiency approximation
Deuteranopia| Green colour vision deficiency approximation
Tritanopia| Blue-yellow colour vision deficiency approximation
Achromatopsia| Grayscale approximation
Blurred Vision| Reduced visual sharpness approximation

These simulations are educational approximations and do not reproduce every individual's visual experience.

---

🧪 Testing Strategy

Test Scenario| Expected Result
Valid website URL| Accessibility audit generated
Invalid website URL| Appropriate error message
Empty URL| Input validation message
Accessibility violations| Issues detected and classified
Score calculation| Correct weighted score
AI analysis| Relevant recommendations
Custom AI questions| Context-aware responses
Navigation menu| Correct page displayed
Search and filtering| Relevant issues displayed
Scan history| Session audit records displayed
Scan comparison| Correct comparison of selected scans
Vision simulation| Original and transformed images displayed
CSV export| Downloadable audit data
PDF export| Downloadable formatted report

The table represents planned validation scenarios, not a completed test report.

Accessibility Testing Resource

https://www.w3.org/WAI/demos/bad/before/home.html

---

🔐 Security and Privacy

- API keys are managed using environment variables.
- Sensitive configuration files are excluded using ".gitignore".
- Virtual environments and cache files are excluded.
- AI-generated code requires developer review.
- Website scans should be performed on authorized or publicly accessible resources.
- Sensitive website content should not be submitted to external AI services without authorization.

---

⚠️ Limitations

- Automated testing cannot identify every accessibility barrier.
- Accessibility scores are custom estimates.
- AI recommendations require human verification.
- Internet access is required for scanning and AI analysis.
- Scan history is currently session-based.
- Website access restrictions may affect scanning.
- Vision simulations are simplified approximations.
- Manual accessibility testing remains essential.

---

🚀 Future Enhancements

- Persistent scan history using SQLite.
- Automatic website screenshot capture.
- Complete Vision Simulator integration.
- Multi-page website accessibility auditing.
- Real-time accessibility monitoring.
- Keyboard navigation testing.
- Screen reader compatibility assessment.
- Multilingual AI assistance.
- Browser extension integration.
- User authentication.
- Cloud deployment.
- Accessibility improvement tracking.

---

🌍 Social Impact

AccessAble AI contributes to digital inclusion by helping developers understand and address accessibility barriers affecting users with diverse abilities.

The project promotes:

- Equal access to digital information.
- Inclusive website development.
- Accessibility awareness.
- Responsible use of artificial intelligence.
- Improved digital experiences.

Sustainable Development Goals

- SDG 10 – Reduced Inequalities.
- SDG 9 – Industry, Innovation and Infrastructure.

---

👥 Developed By

Team AccessAble

Developed with a commitment to innovation, accessibility and inclusive technology.

---

🔗 GitHub Repository

https://github.com/sagilivarshini7-2008/Accessable--AI

---

♿ AccessAble AI v3.0

Detect • Understand • Improve • Verify

Building a more inclusive digital world, one website at a time.

⭐ Support this project by starring the repository.
