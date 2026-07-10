from flask import Blueprint, render_template, jsonify

from services.statistics_manager import statistics_manager


analytics = Blueprint(
    "analytics",
    __name__
)



@analytics.route("/analytics")
def analytics_page():

    return render_template(
        "analytics.html"
    )




@analytics.route("/api/analytics")
def analytics_data():


    logs = statistics_manager.detection_logs



    daily = {
        "mask":0,
        "no_mask":0
    }


    weekly = {
        "mask":0,
        "no_mask":0
    }


    monthly = {
        "mask":0,
        "no_mask":0
    }



    violation_trend = []



    for item in logs:


        status = item["status"].lower()



        if status == "mask":

            daily["mask"] += 1
            weekly["mask"] += 1
            monthly["mask"] += 1



        elif status == "no_mask":

            daily["no_mask"] += 1
            weekly["no_mask"] += 1
            monthly["no_mask"] += 1



        violation_trend.append(
            item["confidence"]
        )




    total = len(logs)



    violations = daily["no_mask"]



    compliance = 0


    if total > 0:

        compliance = round(

            ((total - violations)
            / total) * 100,

            2

        )




    return jsonify({

        "daily":daily,

        "weekly":weekly,

        "monthly":monthly,


        "compliance":
        compliance,


        "violation_trend":
        violation_trend,


        "fps":
        statistics_manager.fps

    })