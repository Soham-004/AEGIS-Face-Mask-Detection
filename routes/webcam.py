from flask import Blueprint, render_template, Response, jsonify

import cv2
import time

from services.detector import detector
from services.statistics_manager import statistics_manager


webcam = Blueprint(
    "webcam",
    __name__
)


camera = None

detection_active = False



def generate_frames():

    global camera


    previous_time = time.time()


    while camera is not None:


        success, frame = camera.read()


        if not success:

            break



        # FPS calculation

        current_time = time.time()


        fps = 1 / (
            current_time - previous_time
        )


        statistics_manager.fps = round(
            fps,
            2
        )


        previous_time = current_time



        # Detection

        if detection_active:


            detections = detector.detect(
                frame
            )



            for detection in detections:


                label = detection["label"]

                confidence = detection["confidence"]


                x1, y1, x2, y2 = detection["box"]



                # Default green

                color = (0, 255, 0)


                display_label = label.upper()



                # No mask = Red

                if label.lower() == "no_mask":


                    color = (0, 0, 255)

                    display_label = "NO MASK"



                elif label.lower() == "mask":


                    color = (0, 255, 0)

                    display_label = "MASK"



                else:


                    color = (0, 0, 255)



                # Draw bounding box

                cv2.rectangle(

                    frame,

                    (x1, y1),

                    (x2, y2),

                    color,

                    2

                )



                # Draw label

                text = (

                    f"{display_label} "

                    f"{confidence * 100:.1f}%"

                )



                cv2.putText(

                    frame,

                    text,

                    (x1, y1 - 10),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.7,

                    color,

                    2

                )



                # Update statistics

                statistics_manager.update_detection(

                    label,

                    confidence,

                    "Webcam"

                )





        # Convert frame to JPEG

        ret, buffer = cv2.imencode(

            ".jpg",

            frame

        )


        frame = buffer.tobytes()



        yield (

            b"--frame\r\n"

            b"Content-Type: image/jpeg\r\n\r\n"

            + frame

            + b"\r\n"

        )







@webcam.route("/webcam")
def webcam_page():

    return render_template(
        "webcam.html"
    )







@webcam.route("/start-camera")
def start_camera():

    global camera


    if camera is None:


        camera = cv2.VideoCapture(0)


        statistics_manager.start_camera()



    return jsonify({

        "status":
        "camera_started"

    })







@webcam.route("/stop-camera")
def stop_camera():

    global camera, detection_active


    detection_active = False



    if camera is not None:


        camera.release()

        camera = None



    statistics_manager.stop_camera()



    return jsonify({

        "status":
        "camera_stopped"

    })







@webcam.route("/video-feed")
def video_feed():


    return Response(

        generate_frames(),

        mimetype=
        "multipart/x-mixed-replace; boundary=frame"

    )







@webcam.route("/start-detection")
def start_detection():

    global detection_active


    detection_active = True



    statistics_manager.detection_status = "ACTIVE"



    return jsonify({

        "status":
        "detection_started"

    })







@webcam.route("/stop-detection")
def stop_detection():

    global detection_active


    detection_active = False



    statistics_manager.detection_status = "STOPPED"



    return jsonify({

        "status":
        "detection_stopped"

    })