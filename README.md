

\# 🛡️ PhishGuard – Phishing URL Detection System



PhishGuard is a web-based cybersecurity application designed to analyze website URLs and identify potential phishing indicators using rule-based detection techniques.



It evaluates suspicious URL patterns and assigns a risk score to help users understand potential website threats.



\## 🚀 Features



\- URL Validation

\- Phishing URL Detection

\- Risk Score Calculation (0–100)

\- Low Risk, Suspicious and High Risk Classification

\- HTTPS Verification

\- IP Address Detection

\- Suspicious Keyword Detection

\- URL Shortener Detection

\- Punycode Detection

\- Suspicious TLD Detection

\- URL Length and Special Character Analysis

\- Scan History using SQLite

\- Security Dashboard

\- Search and Risk Filtering

\- CSV Scan History Export

\- PDF Scan Report Generation

\- Responsive Dark Cybersecurity UI



\## 🛠️ Technologies Used



| Technology | Purpose |

|---|---|

| Python | Core detection logic |

| Flask | Backend framework |

| HTML5 | Website structure |

| CSS3 | Website styling |

| JavaScript | Frontend interactions |

| SQLite | Scan history storage |

| Regex | Suspicious pattern detection |

| Validators | URL validation |

| ReportLab | PDF report generation |



\## 📂 Project Structure



```text

Phishing-URL-Detection/

│

├── app.py

├── detector.py

├── database.py

├── requirements.txt

├── README.md

├── phishguard.db

│

├── templates/

│   └── index.html

│

├── static/

│   ├── style.css

│   └── script.js

│

└── venv/

```



\## ⚙️ Installation and Setup



\### 1. Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Navigate to Project Folder



```bash

cd Phishing-URL-Detection

```



\### 3. Create a Virtual Environment



```bash

python -m venv venv

```



\### 4. Activate Virtual Environment



Windows PowerShell:



```powershell

venv\\Scripts\\activate

```



\### 5. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 6. Run the Application



```bash

python app.py

```



\### 7. Open in Browser



```text

http://127.0.0.1:5000

```



\## 🔍 How It Works



1\. User enters a website URL.

2\. The application validates the URL.

3\. Python analyzes different URL characteristics.

4\. Suspicious indicators contribute to a risk score.

5\. The system classifies the URL into a risk category.

6\. Scan results are stored in the SQLite database.

7\. Users can view scan history and generate reports.



\## 📊 Risk Classification



| Risk Score | Classification |

|---|---|

| 0–29 | Low Risk |

| 30–59 | Suspicious |

| 60–100 | High Risk |



\## 📄 Reports and History



\- Export previous scan records as CSV.

\- Generate individual PDF scan reports.

\- View previously scanned URLs.

\- Monitor scanning activity through the dashboard.



\## 🔮 Future Enhancements



\- Machine Learning-based phishing detection.

\- Integration with threat intelligence APIs.

\- Real-time domain reputation analysis.

\- Browser extension integration.

\- Advanced phishing URL classification.



\## ⚠️ Disclaimer



PhishGuard uses rule-based URL analysis to identify potentially suspicious indicators. It does not guarantee that a website is safe or malicious. A low-risk score should not be considered proof of website legitimacy.



\## 👩‍💻 Developer



\*\*Christy Grace V\*\*



Cybersecurity Student



Phishing URL Detection System – Cybersecurity Internship Project



\---



\*\*PhishGuard – Detect Suspicious URLs. Browse Smarter. Stay Safer.\*\*



