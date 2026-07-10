from flask import Flask
from flask_socketio import SocketIO

from config import Config

from routes.dashboard import dashboard
from routes.upload import upload
from routes.webcam import webcam
from routes.analytics import analytics

from database.database import initialize_database
from services.logger import setup_logger
from routes.api import api
from routes.video_upload import video_upload
from routes.image_upload import image_upload
from routes.cctv import cctv
from routes.reports import reports

# -----------------------------------
# Create SocketIO Instance
# -----------------------------------

socketio = SocketIO(
    cors_allowed_origins="*",
    async_mode="threading"
)



def create_app():

    app = Flask(__name__)


    # -----------------------------------
    # Load Configuration
    # -----------------------------------

    app.config.from_object(Config)



    # -----------------------------------
    # Initialize Logger
    # -----------------------------------

    setup_logger(app)



    # -----------------------------------
    # Initialize Database
    # -----------------------------------

    initialize_database(app)



    # -----------------------------------
    # Register Blueprints
    # -----------------------------------

    app.register_blueprint(
        dashboard
    )
    app.register_blueprint(image_upload)
    app.register_blueprint(reports)
    

    app.register_blueprint(
        upload
    )
    app.register_blueprint(cctv)

    app.register_blueprint(
        webcam
    )

    app.register_blueprint(
        analytics
    )

    app.register_blueprint(api)

    # -----------------------------------
    # Initialize SocketIO
    # -----------------------------------

    socketio.init_app(
        app
    )


    app.register_blueprint(
    video_upload
)


    return app





# -----------------------------------
# Create Application
# -----------------------------------

app = create_app()





# -----------------------------------
# Run Application
# -----------------------------------

if __name__ == "__main__":

    socketio.run(

        app,

        host="127.0.0.1",

        port=5000,

        debug=True

    )