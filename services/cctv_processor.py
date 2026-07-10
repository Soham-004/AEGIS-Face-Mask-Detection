import cv2

from services.detector import detector
from services.statistics_manager import statistics_manager



def generate_cctv_frames(details):


    if not details.get("rtsp"):

        return



    camera_url = details["rtsp"]



    cap = cv2.VideoCapture(
        camera_url
    )



    statistics_manager.start_camera()



    while True:


        success, frame = cap.read()


        if not success:

            break



        detections = detector.detect(
            frame
        )



        for detection in detections:


            x1, y1, x2, y2 = detection["box"]

            label = detection["label"]

            confidence = detection["confidence"]



            # Default Green

            color = (0, 255, 0)

            display_label = label.upper()



            if label.lower() == "no_mask":

                color = (0, 0, 255)

                display_label = "NO MASK"



            elif label.lower() == "mask":

                color = (0, 255, 0)

                display_label = "MASK"



            else:

                color = (0, 0, 255)



            # Draw Bounding Box

            cv2.rectangle(

                frame,

                (x1, y1),

                (x2, y2),

                color,

                2

            )



            # Draw Label

            cv2.putText(

                frame,

                f"{display_label} {confidence * 100:.1f}%",

                (x1, y1 - 10),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.6,

                color,

                2

            )



            # Update Dashboard Statistics

            statistics_manager.update_detection(

                label,

                confidence,

                details.get(
                    "name",
                    "CCTV Camera"
                )

            )



        ret, buffer = cv2.imencode(

            ".jpg",

            frame

        )


        frame = buffer.tobytes()



        yield (

            b"--frame\r\n"

            b"Content-Type: image/jpeg\r\n\r\n"

            + frame +

            b"\r\n"

        )



    cap.release()



    statistics_manager.stop_camera()