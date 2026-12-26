
from flask import Flask, request, jsonify, render_template, Response, send_file
from detector import analyze_url
from database import save_scan, get_history, get_dashboard_stats

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.units import inch
from io import BytesIO
from datetime import datetime
import csv
import io


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/scan", methods=["POST"])
def scan_url():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request format."}), 400

    url = data.get("url", "")

    if not isinstance(url, str):
        return jsonify({"error": "URL must be text."}), 400

    if len(url) > 2048:
        return jsonify({"error": "URL is too long."}), 400

    result = analyze_url(url)

    if not result["valid"]:
        return jsonify(result), 400

    save_scan(result)

    return jsonify(result)


@app.route("/api/history", methods=["GET"])
def scan_history():
    return jsonify(get_history())


@app.route("/api/dashboard", methods=["GET"])
def dashboard():
    return jsonify(get_dashboard_stats())


@app.route("/api/export", methods=["GET"])
def export_history():

    history = get_history()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Scan ID",
        "URL",
        "Hostname",
        "Risk Score",
        "Risk Level",
        "Reasons",
        "Scan Time"
    ])

    for record in history:
        writer.writerow([
            record["id"],
            record["url"],
            record["hostname"],
            record["risk_score"],
            record["risk_level"],
            "; ".join(record["reasons"]),
            record["scan_time"]
        ])

    csv_data = "\ufeff" + output.getvalue()

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=phishguard_scan_history.csv"
        }
    )


# PDF Scan Report
@app.route("/api/report", methods=["POST"])
def generate_report():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request format."}), 400

    url = data.get("url", "")

    if not isinstance(url, str):
        return jsonify({"error": "URL must be text."}), 400

    if len(url) > 2048:
        return jsonify({"error": "URL is too long."}), 400

    result = analyze_url(url)

    if not result["valid"]:
        return jsonify(result), 400

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=24,
        textColor=colors.HexColor("#12345A"),
        alignment=TA_CENTER,
        spaceAfter=10
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#12345A"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    story.append(Paragraph("PHISHGUARD", title_style))
    story.append(
        Paragraph("Phishing URL Security Analysis Report",
                  ParagraphStyle(
                      "Subtitle",
                      parent=normal_style,
                      alignment=TA_CENTER,
                      fontSize=11
                  ))
    )

    story.append(Spacer(1, 20))

    report_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    details = [
        ["Report Date", report_time],
        ["Scanned URL", result["url"]],
        ["Hostname", result["hostname"]],
        ["Risk Score", str(result["risk_score"]) + "/100"],
        ["Risk Level", result["risk_level"]]
    ]

    details_table = Table(details, colWidths=[120, 350])

    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E8EEF7")),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#12345A")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D0D7E2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(details_table)

    story.append(Paragraph("Security Checks", heading_style))

    check_data = [["Security Check", "Result"]]

    for check, value in result["checks"].items():

        if isinstance(value, bool):
            display_value = "Yes" if value else "No"

        elif isinstance(value, list):
            display_value = ", ".join(value) if value else "None"

        else:
            display_value = str(value)

        check_data.append([check, display_value])

    check_table = Table(check_data, colWidths=[200, 270])

    check_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12345A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D0D7E2")),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F3F6FA")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
    ]))

    story.append(check_table)

    story.append(Paragraph("Detected Indicators", heading_style))

    for reason in result["reasons"]:
        story.append(Paragraph(
            "• " + reason,
            normal_style
        ))
        story.append(Spacer(1, 5))

    story.append(Paragraph("Security Recommendation", heading_style))

    if result["risk_level"] == "High Risk":
        recommendation = (
            "This URL has multiple suspicious indicators. "
            "Avoid visiting the website or sharing personal information."
        )

    elif result["risk_level"] == "Suspicious":
        recommendation = (
            "This URL has some suspicious characteristics. "
            "Verify the website independently before interacting with it."
        )

    else:
        recommendation = (
            "No suspicious indicators were detected by the current checks. "
            "However, this does not guarantee that the website is safe."
        )

    story.append(Paragraph(recommendation, normal_style))

    story.append(Spacer(1, 20))

    disclaimer = (
        "Disclaimer: This report is generated using rule-based URL analysis. "
        "It is an educational security assessment and does not guarantee "
        "that a URL is safe or malicious."
    )

    story.append(Paragraph(disclaimer, styles["Italic"]))

    story.append(Spacer(1, 15))

    story.append(Paragraph(
        "Generated by PhishGuard | Cybersecurity URL Detection System",
        ParagraphStyle(
            "Footer",
            parent=normal_style,
            alignment=TA_CENTER,
            fontSize=8,
            textColor=colors.grey
        )
    ))

    document.build(story)

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="PhishGuard_Scan_Report.pdf"
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
