from flask import Blueprint, render_template, request

import os

from werkzeug.utils import secure_filename

from config import Config

from services.image_processor import process_image



upload = Blueprint(
    "upload",
    __name__
)



@upload.route("/upload", methods=["GET","POST"])

def upload_page():


    output = None


    if request.method=="POST":


        file = request.files["file"]


        filename = secure_filename(
            file.filename
        )


        input_path=os.path.join(

            Config.UPLOAD_FOLDER,

            filename

        )


        output_path=os.path.join(

            Config.OUTPUT_FOLDER,

            "output_"+filename

        )



        file.save(
            input_path
        )



        process_image(

            input_path,

            output_path

        )



        output = (

            "outputs/output_"+filename

        )



    return render_template(

        "upload.html",

        output=output

    )