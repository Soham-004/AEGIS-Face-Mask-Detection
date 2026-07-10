from flask import Blueprint, render_template, request

import os

from werkzeug.utils import secure_filename

from config import Config

from services.video_processor import process_video



video_upload = Blueprint(
    "video_upload",
    __name__
)




@video_upload.route(
    "/video-upload",
    methods=["GET", "POST"]
)

def video_upload_page():


    output = None



    if request.method == "POST":


        file = request.files["file"]



        filename = secure_filename(
            file.filename
        )



        input_path = os.path.join(

            Config.UPLOAD_FOLDER,

            filename

        )



        output_filename = (

            "output_" + filename

        )



        output_path = os.path.join(

            Config.OUTPUT_FOLDER,

            output_filename

        )



        file.save(
            input_path
        )



        process_video(

            input_path,

            output_path

        )



        output = output_filename




    return render_template(

        "video_upload.html",

        output=output

    )