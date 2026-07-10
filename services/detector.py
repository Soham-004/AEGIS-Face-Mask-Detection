from ultralytics import YOLO

from config import Config


class Detector:


    def __init__(self):

        self.model = YOLO(
            Config.MODEL_PATH
        )

        print(self.model.names)



    def detect(self, frame):

        results = self.model(
            frame,
            conf=0.5,
            verbose=False
        )


        detections = []


        for result in results:


            boxes = result.boxes


            for box in boxes:


                # Confidence

                confidence = float(
                    box.conf[0]
                )



                # Class ID

                class_id = int(
                    box.cls[0]
                )



                # Class name

                label = self.model.names[
                    class_id
                ]



                # Bounding box coordinates

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )



                detections.append({

                    "label": label,

                    "confidence": confidence,

                    "box": (
                        x1,
                        y1,
                        x2,
                        y2
                    )

                })


        return detections




detector = Detector()