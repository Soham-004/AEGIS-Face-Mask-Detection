from flask import Blueprint, jsonify

from services.statistics_manager import statistics_manager


api = Blueprint(
    "api",
    __name__
)



@api.route("/api/stats")
def stats():

    return jsonify(

        statistics_manager.get_stats()

    )





@api.route("/api/incidents")
def incidents():

    return jsonify(

        statistics_manager.get_logs()

    )

@api.route("/api/webcam-stats")
def webcam_stats():

    return jsonify(

        statistics_manager.get_stats()

    )