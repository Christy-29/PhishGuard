
import re
import ipaddress
from urllib.parse import urlparse
import validators


SUSPICIOUS_KEYWORDS = [
    "login", "verify", "account", "password",
    "banking", "signin", "update", "secure",
    "confirm", "wallet", "payment", "authenticate",
    "recover", "suspend", "unlock"
]

URL_SHORTENERS = [
    "bit.ly", "tinyurl.com", "t.co",
    "is.gd", "shorturl.at", "cutt.ly",
    "rb.gy", "tiny.cc"
]

SUSPICIOUS_TLDS = [
    ".xyz", ".top", ".click", ".work",
    ".zip", ".country", ".gq", ".tk"
]


def analyze_url(url):

    url = url.strip()

    if not url:
        return {
            "valid": False,
            "error": "Please enter a URL."
        }

    if not validators.url(url):
        return {
            "valid": False,
            "error": "Invalid URL. Enter a complete URL including http:// or https://."
        }

    parsed = urlparse(url)
    hostname = parsed.hostname.lower() if parsed.hostname else ""

    if not hostname:
        return {
            "valid": False,
            "error": "Unable to identify the website hostname."
        }

    risk_score = 0
    reasons = []
    checks = {}

    # 1. HTTPS verification
    checks["HTTPS"] = parsed.scheme.lower() == "https"

    if not checks["HTTPS"]:
        risk_score += 10
        reasons.append("HTTPS is not enabled.")

    # 2. IP address detection
    try:
        ipaddress.ip_address(hostname)
        checks["IP Address"] = True
        risk_score += 25
        reasons.append("URL uses an IP address instead of a domain name.")

    except ValueError:
        checks["IP Address"] = False

    # 3. Suspicious keyword detection
    found_keywords = [
        word for word in SUSPICIOUS_KEYWORDS
        if word in url.lower()
    ]

    checks["Suspicious Keywords"] = found_keywords

    if found_keywords:
        risk_score += min(len(found_keywords) * 5, 20)
        reasons.append(
            "Suspicious keywords detected: " + ", ".join(found_keywords)
        )

    # 4. URL shortener detection
    checks["URL Shortener"] = hostname in URL_SHORTENERS

    if checks["URL Shortener"]:
        risk_score += 15
        reasons.append("URL uses a known URL shortening service.")

    # 5. At symbol detection
    checks["At Symbol"] = "@" in url

    if checks["At Symbol"]:
        risk_score += 15
        reasons.append("URL contains an @ symbol.")

    # 6. Subdomain detection
    domain_parts = hostname.split(".")
    checks["Subdomains"] = (
        not checks["IP Address"] and len(domain_parts) > 3
    )

    if checks["Subdomains"]:
        risk_score += 10
        reasons.append("URL contains an unusually large number of domain labels.")

    # 7. URL length
    checks["URL Length"] = len(url)

    if len(url) > 100:
        risk_score += 10
        reasons.append("URL is unusually long.")

    # 8. Hyphen detection
    checks["Hyphen"] = "-" in hostname

    if checks["Hyphen"]:
        risk_score += 5
        reasons.append("Domain contains hyphens.")

    # 9. Punycode detection
    checks["Punycode"] = "xn--" in hostname

    if checks["Punycode"]:
        risk_score += 15
        reasons.append("Domain contains a Punycode label.")

    # 10. Suspicious TLD detection
    checks["Suspicious TLD"] = any(
        hostname.endswith(tld) for tld in SUSPICIOUS_TLDS
    )

    if checks["Suspicious TLD"]:
        risk_score += 10
        reasons.append("Domain uses a TLD that deserves additional scrutiny.")

    # 11. Multiple special characters
    special_count = len(re.findall(r"[%_!$]", url))
    checks["Special Characters"] = special_count

    if special_count >= 3:
        risk_score += 10
        reasons.append("URL contains multiple unusual special characters.")

    # 12. Multiple @ symbols
    checks["Multiple At Symbols"] = url.count("@") > 1

    if checks["Multiple At Symbols"]:
        risk_score += 10
        reasons.append("URL contains multiple @ symbols.")

    # Final risk score
    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        risk_level = "High Risk"
    elif risk_score >= 30:
        risk_level = "Suspicious"
    else:
        risk_level = "Low Risk"

    if not reasons:
        reasons.append(
            "No suspicious indicators were detected by the current checks."
        )

    return {
        "valid": True,
        "url": url,
        "hostname": hostname,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons,
        "checks": checks
    }
