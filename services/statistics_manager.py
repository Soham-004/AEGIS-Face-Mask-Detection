import time


class StatisticsManager:


    def __init__(self):

        self.total_detections = 0

        self.mask_count = 0

        self.no_mask_count = 0

        self.active_cameras = 0

        self.camera_status = "OFFLINE"

        self.detection_status = "Waiting"

        self.current_prediction = "--"

        self.current_confidence = 0

        self.fps = 0

        self.frames_processed = 0

        self.detection_logs = []




    def start_camera(self):

        self.active_cameras = 1

        self.camera_status = "ONLINE"





    def stop_camera(self):

        self.active_cameras = 0

        self.camera_status = "OFFLINE"

        self.detection_status = "Waiting"





    def update_detection(
            self,
            label,
            confidence,
            source="Webcam"
    ):


        self.total_detections += 1


        self.frames_processed += 1



        label = label.lower()



        self.current_prediction = label.upper()


        self.current_confidence = round(

            confidence * 100,

            2

        )


        self.detection_status = "ACTIVE"




        if label == "mask":

            self.mask_count += 1



        elif label == "no_mask":

            self.no_mask_count += 1





        # Store detection log

        self.detection_logs.insert(

            0,

            {

                "time":

                time.strftime(
                    "%H:%M:%S"
                ),


                "source":

                source,


                "status":

                label.upper(),



                "confidence":

                self.current_confidence

            }

        )



        # Keep latest 20 logs

        self.detection_logs = (

            self.detection_logs[:20]

        )






    def get_stats(self):

        return {


            "status":

            self.camera_status,



            "total_detections":

            self.total_detections,



            "active_cameras":

            self.active_cameras,



            "no_mask_count":

            self.no_mask_count,



            "mask_count":

            self.mask_count,



            "prediction":

            self.current_prediction,



            "confidence":

            self.current_confidence,



            "fps":

            self.fps,



            "frames_processed":

            self.frames_processed,



            "detection_status":

            self.detection_status

        }





    def get_logs(self):

        return self.detection_logs






statistics_manager = StatisticsManager()