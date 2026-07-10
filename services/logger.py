import logging
import os



def setup_logger(app):

    log_file = app.config["LOG_PATH"]


    # Create logs folder if not available

    os.makedirs(
        os.path.dirname(log_file),
        exist_ok=True
    )


    file_handler = logging.FileHandler(
        log_file
    )


    file_handler.setLevel(
        logging.INFO
    )


    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )


    file_handler.setFormatter(
        formatter
    )


    app.logger.setLevel(
        logging.INFO
    )


    app.logger.addHandler(
        file_handler
    )


    app.logger.info(
        "AEGIS Logger Started"
    )