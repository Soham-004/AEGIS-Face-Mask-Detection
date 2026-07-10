import cv2
import os

from services.detector import detector
from services.statistics_manager import statistics_manager


def process_video(input_path, output_path):

    # Create output folder if it does not exist
    output_dir = os.path.dirname(output_path)

    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)


    cap = cv2.VideoCapture(input_path)


    if not cap.isOpened():

        print("ERROR: Cannot open video")
        return None



    fps = cap.get(cv2.CAP_PROP_FPS)

    width = int(
        cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    )

    height = int(
        cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    )


    print(
        "VIDEO DETAILS:",
        width,
        height,
        fps
    )


    if fps <= 0:

        fps = 25



    if width == 0 or height == 0:

        print("ERROR: Invalid video dimensions")
        cap.release()
        return None



    # Try H264 codec first
    fourcc = cv2.VideoWriter_fourcc(*"avc1")

    writer = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (width, height)
    )


    # Fallback codec
    if not writer.isOpened():

        print("avc1 failed, trying mp4v codec")

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            output_path,
            fourcc,
            fps,
            (width, height)
        )



    print(
        "Writer opened:",
        writer.isOpened()
    )


    if not writer.isOpened():

        print("ERROR: Cannot create output video")

        cap.release()
        return None



    frame_count = 0



    try:

        while True:


            success, frame = cap.read()


            if not success:

                break



            frame_count += 1



            detections = detector.detect(frame)


            print(
                "Frame:",
                frame_count,
                "Detections:",
                len(detections)
            )



            for detection in detections:


                label = detection["label"]

                confidence = detection["confidence"]

                x1, y1, x2, y2 = detection["box"]



                statistics_manager.update_detection(

                    label,

                    confidence,

                    "Video Upload"

                )



                if (
                    "mask" in label.lower()
                    and
                    "no" not in label.lower()
                ):

                    color = (0,255,0)

                    text = "MASK"


                else:

                    color = (0,0,255)

                    text = "NO MASK"




                cv2.rectangle(

                    frame,

                    (x1,y1),

                    (x2,y2),

                    color,

                    3

                )



                cv2.putText(

                    frame,

                    f"{text} {confidence*100:.1f}%",

                    (x1, max(y1-10,20)),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.8,

                    color,

                    2

                )



            # Write processed frame
            writer.write(frame)



    finally:

        cap.release()

        writer.release()



    print(
        "TOTAL FRAMES PROCESSED:",
        frame_count
    )


    if os.path.exists(output_path):

        print(
            "OUTPUT VIDEO SIZE:",
            os.path.getsize(output_path),
            "bytes"
        )

    else:

        print(
            "OUTPUT VIDEO NOT CREATED"
        )



    print(
        "VIDEO PROCESSING COMPLETE"
    )


    return output_path