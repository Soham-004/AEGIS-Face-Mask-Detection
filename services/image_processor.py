import cv2

from services.detector import detector

from services.statistics_manager import statistics_manager



def process_image(
        input_path,
        output_path
):


    image = cv2.imread(
        input_path
    )



    detections = detector.detect(
        image
    )



    for detection in detections:



        label = detection["label"]


        confidence = detection["confidence"]


        x1,y1,x2,y2 = detection["box"]




        # Store detection log

        statistics_manager.update_detection(

            label,

            confidence,

            "Image Upload"

        )





        if label.lower() == "mask":


            color = (0,255,0)

            text = "MASK"



        else:


            color = (0,0,255)

            text = "NO MASK"






        cv2.rectangle(

            image,

            (x1,y1),

            (x2,y2),

            color,

            2

        )





        cv2.putText(

            image,

            f"{text} {confidence*100:.1f}%",

            (x1,y1-10),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            color,

            2

        )





    cv2.imwrite(

        output_path,

        image

    )



    return output_path