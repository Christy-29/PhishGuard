# 🛡️ PhishGuard – Phishing URL Detection System

PhishGuard is a web-based cybersecurity application designed to analyze URLs and identify potential phishing threats using rule-based detection techniques. It evaluates suspicious URL characteristics and generates a risk score to help users understand potential online threats.

## 🚀 Features

- **URL Scanning:** Analyze URLs for suspicious characteristics.
- **Risk Assessment:** Classifies URLs into Low Risk, Suspicious, and High Risk.
- **Risk Score:** Provides a score based on detected indicators.
- **Security Checks:** Detects HTTPS usage, IP addresses, suspicious keywords, URL shorteners, unusual characters, punycode, and more.
- **Dashboard:** Displays total scans, low-risk scans, and flagged URLs.
- **Scan History:** Stores and displays previously scanned URLs.
- **Search & Filter:** Find scan records using URL search and risk-level filters.
- **CSV Export:** Export scan history as a CSV file.
- **PDF Reports:** Generate and view downloadable PDF scan reports.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core detection logic |
| Flask | Backend framework |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| JavaScript | Frontend functionality |
| SQLite | Scan history storage |
| Regex | Suspicious URL pattern detection |
| Validators | URL validation |
| ReportLab | PDF report generation |

## 📂 Project Structure

```text
Phishing-URL-Detection/
│
├── app.py
├── detector.py
├── database.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── phishguard.db
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Christy-29/PhishGuard.git
```

### 2. Navigate to the Project Folder

```bash
cd PhishGuard
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## 🔍 Risk Classification

| Risk Score | Classification |
|---|---|
| 0–29 | Low Risk |
| 30–59 | Suspicious |
| 60–100 | High Risk |

## 🔄 How It Works

1. User enters a URL into the scanner.
2. Flask receives the URL through the backend API.
3. The detection engine validates and analyzes the URL.
4. Suspicious indicators are checked using predefined rules.
5. A risk score and classification are generated.
6. The scan result is displayed on the dashboard.
7. Scan details are stored in the SQLite database.
8. Users can view scan history and generate PDF reports.

## 🔮 Future Enhancements

- Machine Learning-based phishing detection.
- Integration with threat intelligence APIs.
- Real-time malicious URL database checking.
- Browser extension for instant URL analysis.
- Advanced domain reputation analysis.

## ⚠️ Disclaimer

PhishGuard uses rule-based URL analysis to identify potential phishing indicators. Its results are intended for educational and awareness purposes. A Low Risk result does not guarantee that a website is safe, and a flagged URL is not necessarily confirmed to be malicious.

## 👩‍💻 Developed By

**Christy Grace V**  
B.E. Cybersecurity  
Rajalakshmi Engineering College

---

⭐ If you find this project useful, consider giving it a star!
