from flask import Blueprint, render_template, request, Response

from services.cctv_processor import generate_cctv_frames


cctv = Blueprint(
    "cctv",
    __name__
)



camera_details = {}



@cctv.route(
    "/cctv",
    methods=["GET","POST"]
)

def cctv_page():


    if request.method == "POST":


        camera_details["name"] = request.form["camera_name"]

        camera_details["location"] = request.form["location"]

        camera_details["ip"] = request.form["ip"]

        camera_details["port"] = request.form["port"]

        camera_details["username"] = request.form["username"]

        camera_details["password"] = request.form["password"]

        camera_details["rtsp"] = request.form["rtsp"]



    return render_template(
        "cctv.html",
        connected=len(camera_details)
    )





@cctv.route("/cctv-feed")

def cctv_feed():


    if not camera_details:

        return "No CCTV configured"


    return Response(

    generate_cctv_frames(camera_details),

    mimetype=
    "multipart/x-mixed-replace; boundary=frame"

)