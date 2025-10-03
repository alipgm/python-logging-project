import logging

def log_exception():
    """
    Assignment 5: Logging Exceptions
    Log exception stack trace to a log file
    """
    logger = logging.getLogger('exception_logger')
    logger.setLevel(logging.ERROR)
    
    file_handler = logging.FileHandler('logs/exception_app.log')
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    
    def risky_operation():
        return 1 / 0
    
    try:
        risky_operation()
    except Exception as e:
        # Log the exception with stack trace
        logger.exception("An exception occurred during risky operation")
        
        # Alternative way to log exception
        logger.error("Exception occurred: %s", str(e), exc_info=True)

if __name__ == "__main__":
    log_exception()