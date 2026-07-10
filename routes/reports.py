from flask import Blueprint, render_template, jsonify, Response, request

import csv
import io
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

from services.statistics_manager import statistics_manager



reports = Blueprint(
    "reports",
    __name__
)



@reports.route("/reports")
def reports_page():

    return render_template(
        "reports.html"
    )




@reports.route("/api/reports")
def get_reports():


    logs = statistics_manager.detection_logs


    date_filter = request.args.get(
        "date"
    )



    if date_filter:


        logs = [

            log for log in logs

            if log["time"].startswith(
                date_filter
            )

        ]



    return jsonify(
        logs
    )





@reports.route("/export-csv")
def export_csv():


    logs = statistics_manager.detection_logs



    output = io.StringIO()



    writer = csv.writer(
        output
    )



    writer.writerow([

        "Time",
        "Source",
        "Status",
        "Confidence"

    ])



    for log in logs:


        writer.writerow([

            log["time"],

            log["source"],

            log["status"],

            log["confidence"]

        ])




    response = Response(

        output.getvalue(),

        mimetype="text/csv"

    )



    response.headers["Content-Disposition"] = (

        "attachment; filename=aegis_report.csv"

    )



    return response







@reports.route("/export-pdf")
def export_pdf():


    logs = statistics_manager.detection_logs



    buffer = io.BytesIO()



    pdf = SimpleDocTemplate(
        buffer
    )



    elements = []



    styles = getSampleStyleSheet()



    elements.append(

        Paragraph(

            "AEGIS Detection Report",

            styles["Title"]

        )

    )



    data = [

        [

            "Time",

            "Source",

            "Status",

            "Confidence"

        ]

    ]



    for log in logs:


        data.append([

            log["time"],

            log["source"],

            log["status"],

            str(
                log["confidence"]
            )+"%"

        ])




    table = Table(
        data
    )



    table.setStyle(

        TableStyle([

            (
                "GRID",
                (0,0),
                (-1,-1),
                1,
                None
            )

        ])

    )



    elements.append(
        table
    )



    pdf.build(
        elements
    )



    buffer.seek(0)



    return Response(

        buffer,

        mimetype="application/pdf",

        headers={

        "Content-Disposition":

        "attachment; filename=aegis_report.pdf"

        }

    )