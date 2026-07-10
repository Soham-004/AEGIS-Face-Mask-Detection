from flask import Blueprint, render_template, request

import os

from werkzeug.utils import secure_filename

from config import Config

from services.image_processor import process_image



image_upload = Blueprint(
    "image_upload",
    __name__
)



@image_upload.route(
    "/image-upload",
    methods=["GET", "POST"]
)

def image_upload_page():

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



        process_image(

            input_path,

            output_path

        )



        output = output_filename



    return render_template(

        "image_upload.html",

        output=output

    )